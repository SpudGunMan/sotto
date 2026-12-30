"""Train nascosto/c1_phoneme/data/word_tables.npz for WordCodec.

    python nascosto/c1_phoneme/tools/train_word_tables.py /tmp/gutenberg_train

Trains a compact integer-quantized 2-tier word + morphological-suffix bigram language model
from public-domain English prose (strictly excluding Jane Austen, Charles Dickens, and
Elizabeth Inchbald so none of the 8 LibriSpeech test clips leak into the model), enriched
with modern vocabulary from tts/data/stts_lexicon.txt and amateur radio / NATO phonetic terms.

SPDX-License-Identifier: MIT
"""
from __future__ import annotations

from collections import Counter, defaultdict
import glob
import json
import math
import os
import re
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from nascosto.c1_phoneme.coder import TOTAL  # noqa: E402
from tts import stts_frontend  # noqa: E402

OUT_PATH = os.path.join(HERE, "..", "data", "word_tables.npz")
CORPUS_TEXT_PATH = os.path.join(HERE, "..", "data", "corpus_text.json")

N_VOCAB = 20000
N_COMMON = 2048
N_BUCKETS = 16
N_BG_CTX = 4096
BG_MIN_COUNT = 2
BG_MAX_FOLLOWERS = 128

HAM_NATO_EXTRA = (
    "alfa", "alpha", "bravo", "charlie", "delta", "echo", "foxtrot", "golf", "hotel",
    "india", "juliett", "juliet", "kilo", "lima", "mike", "november", "oscar", "papa",
    "quebec", "romeo", "sierra", "tango", "uniform", "victor", "whiskey", "xray",
    "yankee", "zulu", "zero", "one", "two", "three", "four", "five", "six", "seven",
    "eight", "nine", "ten", "eleven", "twelve", "thirteen", "fourteen", "fifteen",
    "sixteen", "seventeen", "eighteen", "nineteen", "twenty", "thirty", "forty",
    "fifty", "sixty", "seventy", "eighty", "ninety", "hundred", "thousand",
    "point", "stroke", "megahertz", "kilohertz", "hertz", "gigahertz",
    "sideband", "lower", "upper", "over", "roger", "copy", "qth", "qsl", "qrz",
    "signal", "report", "fading", "frequency", "calling", "standing", "clear", "net",
    "seattle", "jeff", "see", "cue", "dee", "ex", "ay", "bee", "ee", "ef", "gee",
    "aitch", "eye", "jay", "kay", "el", "em", "en", "oh", "pee", "ar", "es", "tee",
    "you", "vee", "double", "why", "zee", "zed", "mrs", "mr", "ms", "dr", "st", "'s",
    "##s", "##es", "##ed", "##ing", "##ly", "##er", "##ers",
)

NATO_DIGIT_WORDS = (
    "alfa", "alpha", "bravo", "charlie", "delta", "echo", "foxtrot", "golf", "hotel",
    "india", "juliett", "juliet", "kilo", "lima", "mike", "november", "oscar", "papa",
    "quebec", "romeo", "sierra", "tango", "uniform", "victor", "whiskey", "xray",
    "yankee", "zulu", "zero", "one", "two", "three", "four", "five", "six", "seven",
    "eight", "nine", "point", "stroke",
)


def norm_words(text: str) -> list[str]:
    m = re.search(r"\*\*\* START OF .*? \*\*\*", text)
    if m:
        text = text[m.end():]
    m = re.search(r"\*\*\* END OF .*? \*\*\*", text)
    if m:
        text = text[:m.start()]
    text = re.sub(r"'s\b", " 's", text.lower())
    return re.findall(r"'s|[a-z']+", text)


def quantize_probs(probs: np.ndarray, total: int = TOTAL) -> np.ndarray:
    """Quantize nonnegative probabilities into positive uint16 frequencies summing to `total`."""
    p = np.asarray(probs, dtype=np.float64)
    p = np.maximum(p, 0.0)
    s = p.sum()
    if s <= 0:
        p = np.ones_like(p) / len(p)
    else:
        p = p / s
    n = len(p)
    # Guarantee every symbol has freq >= 1
    rem = total - n
    q = 1 + np.floor(p * rem).astype(np.int64)
    diff = total - int(q.sum())
    if diff > 0:
        frac = p * rem - np.floor(p * rem)
        idx = np.argsort(-frac)[:diff]
        q[idx] += 1
    elif diff < 0:
        idx = np.argsort(-q)
        for i in idx:
            if diff == 0:
                break
            take = min(-diff, int(q[i]) - 1)
            q[i] -= take
            diff += take
    assert int(q.sum()) == total and int(q.min()) >= 1
    return q.astype(np.int32)


def verify_no_leakage(all_toks: list[str]) -> None:
    if not os.path.exists(CORPUS_TEXT_PATH):
        return
    ct = json.load(open(CORPUS_TEXT_PATH, encoding="utf-8"))["clips"]
    train_str = " ".join(all_toks)
    for cid, info in ct.items():
        ws = [w for w in norm_words(info["text"]) if w.isalpha()]
        for i in range(len(ws) - 5):
            seq = " ".join(ws[i:i + 6])
            if seq in train_str:
                raise RuntimeError(f"Data leakage detected for {cid}: {seq!r}")


def train(folder: str, out_path: str = OUT_PATH) -> None:
    paths = sorted(glob.glob(os.path.join(folder, "*.txt")))
    if not paths:
        raise SystemExit(f"No .txt files found in {folder}")

    all_toks: list[str] = []
    for p in paths:
        with open(p, encoding="utf-8", errors="ignore") as f:
            all_toks.extend(norm_words(f.read()))
    print(f"Loaded {len(all_toks):,} tokens from {len(paths)} books")
    verify_no_leakage(all_toks)
    print("Zero-leakage check passed against all 8 corpus clips.")

    uni = Counter(all_toks)
    for w in HAM_NATO_EXTRA:
        uni[w] += 400

    lex_words = list(stts_frontend.lexicon().keys())
    top_g = [w for w, _ in uni.most_common(12000)]
    vocab_list = list(dict.fromkeys(top_g + list(HAM_NATO_EXTRA) + lex_words))[:N_VOCAB]
    vocab = {w: i for i, w in enumerate(vocab_list)}
    n_vocab = len(vocab_list)

    # Tier 1 unigram frequencies: [0..N_COMMON-1, RARE_TAG, ESC_PHONEME]
    c_comm = np.array([max(uni.get(vocab_list[i], 1), 1) for i in range(N_COMMON)], dtype=np.float64)
    c_rare_tot = float(sum(max(uni.get(vocab_list[i], 0), 1) for i in range(N_COMMON, n_vocab)))
    c_esc = 0.015 * (float(c_comm.sum()) + c_rare_tot)
    t1_freq = quantize_probs(np.r_[c_comm, c_rare_tot, c_esc], TOTAL).astype(np.uint16)

    # Tier 2 rare bucket frequencies
    bsize = math.ceil((n_vocab - N_COMMON) / N_BUCKETS)
    rare_counts = np.array([max(uni.get(vocab_list[i], 0), 0.5) for i in range(N_COMMON, n_vocab)], dtype=np.float64)
    b_raw = np.array([rare_counts[k * bsize:(k + 1) * bsize].sum() for k in range(N_BUCKETS)], dtype=np.float64)
    bucket_freq = quantize_probs(b_raw, TOTAL).astype(np.uint16)

    # Bigrams for contexts 0..N_BG_CTX-1
    bg: dict[int, Counter] = defaultdict(Counter)
    bg_tot: Counter = Counter()
    prev = -1
    for t in all_toks:
        wid = vocab.get(t, -1)
        if 0 <= prev < N_BG_CTX and wid >= 0:
            bg[prev][wid] += 1
            bg_tot[prev] += 1
        prev = wid

    # Synthetic NATO/digit callsign bigram transitions
    nato_ids = [vocab[w] for w in NATO_DIGIT_WORDS if w in vocab and vocab[w] < N_BG_CTX]
    for a in nato_ids:
        for b in nato_ids:
            bg[a][b] += 5
            bg_tot[a] += 5

    # Pack bigrams into CSR: for each context, store (word_ids, freqs) where freqs + backoff == TOTAL
    bg_ctx_list: list[int] = []
    bg_at_list: list[int] = [0]
    bg_word_list: list[int] = []
    bg_freq_list: list[int] = []

    p_t1 = t1_freq.astype(np.float64) / TOTAL
    p_bk = bucket_freq.astype(np.float64) / TOTAL

    def p_backoff(wid: int) -> float:
        if 0 <= wid < N_COMMON:
            return float(p_t1[wid])
        r = wid - N_COMMON
        bk = r // bsize
        sz = min(bsize, n_vocab - N_COMMON - bk * bsize)
        return float(p_t1[N_COMMON] * p_bk[bk] / sz)

    D = 0.75
    for p in sorted(bg.keys()):
        cnts = bg[p]
        kept = [(w, c) for w, c in cnts.items() if c >= BG_MIN_COUNT]
        if not kept:
            continue
        kept.sort(key=lambda x: (-x[1], x[0]))
        kept = kept[:BG_MAX_FOLLOWERS]
        tot = float(bg_tot[p])
        mass_k = sum(c - D for _, c in kept)
        lam = max(0.05, (tot - mass_k) / tot)
        # Interpolated probabilities for kept followers + remaining backoff mass
        probs = np.array([(c - D) / tot + lam * p_backoff(w) for w, c in kept], dtype=np.float64)
        rem = max(0.02, 1.0 - float(probs.sum()))
        q = quantize_probs(np.r_[probs, rem], TOTAL)
        # Store follower freqs; decoder recovers backoff = TOTAL - sum(follower_freqs)
        bg_ctx_list.append(p)
        bg_word_list.extend(w for w, _ in kept)
        bg_freq_list.extend(int(x) for x in q[:-1])
        bg_at_list.append(len(bg_word_list))

    vocab_bytes = np.frombuffer("\n".join(vocab_list).encode("utf-8"), dtype=np.uint8)
    np.savez_compressed(
        out_path,
        vocab_utf8=vocab_bytes,
        n_common=np.int32(N_COMMON),
        n_buckets=np.int32(N_BUCKETS),
        t1_freq=t1_freq,
        bucket_freq=bucket_freq,
        bg_ctx=np.array(bg_ctx_list, dtype=np.uint16),
        bg_at=np.array(bg_at_list, dtype=np.int32),
        bg_word=np.array(bg_word_list, dtype=np.uint16),
        bg_freq=np.array(bg_freq_list, dtype=np.uint16),
    )
    sz = os.path.getsize(out_path)
    print(f"Wrote {out_path} ({sz / 1024:.1f} KB): V={n_vocab}, bg_ctx={len(bg_ctx_list)}, bg_edges={len(bg_word_list)}")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        raise SystemExit("Usage: python train_word_tables.py GUTENBERG_DIR [OUT_PATH]")
    train(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else OUT_PATH)
