"""Train data/word_tables.npz, WordCodec's word predictor: how likely each of 65,000 words is after the two before it, as
books have it and as talks do, and a list of 150,000 rarer words.

    python train_word_tables.py text  DIR/books SHARD.jsonl.gz ...      # each shard -> DIR/books/SHARD.txt, one sentence
    python train_word_tables.py text  DIR/talks SHARD.jsonl.gz ...      # a line
    python train_word_tables.py words DIR                               # -> DIR/vocab.txt (kept if there), DIR/rare.json
    for k in books talks; do
      python train_word_tables.py lines DIR/$k | lmplz -o 3 --prune 0 25 75 --limit_vocab_file DIR/vocab.txt \\
          --discount_fallback --skip_symbols -S 3G -T DIR > DIR/$k.arpa
    done
    python train_word_tables.py pack  DIR                               # -> data/word_tables.npz

lmplz is KenLM's (github.com/kpu/kenlm). The shipped tables were made from five shards each of the Common Pile on Hugging Face:
- common-pile/project_gutenberg, v0/documents/00000 to 00004_pg.jsonl.gz: books in the public domain, 610 million words
- common-pile/youtube, 00000 to 00004_youtube_commons.jsonl.gz: transcripts of talks and videos under CC BY, 495 million words
and made-up amateur radio exchanges (ham()) for both. Their vocab.txt is the one from the first shard of each. A book or
transcript that holds two runs of five words from the test clips is left out whole, so the clips are new to the tables.
About 40 minutes on 4 cores, 8 GB of memory and 15 GB of disk.
SPDX-License-Identifier: MIT
"""
from __future__ import annotations

from collections import Counter
import glob
import gzip
import json
from multiprocessing import Pool
import os
import random
import re
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, ROOT)
from nascosto.c1_phoneme.word_codec import sound_hash, sound_of  # noqa: E402

OUT = os.path.join(HERE, "..", "data", "word_tables.npz")
N_WORDS = 65000
N_RARE = 150_000
KINDS = (
    "books",
    "talks",
)
HAM_LINES = 400_000

NATO = (
    "alfa bravo charlie delta echo foxtrot golf hotel india juliett kilo lima mike november oscar papa quebec romeo "
    "sierra tango uniform victor whiskey xray yankee zulu"
).split()
DIGITS = "zero one two three four five six seven eight nine".split()
MORE_WORDS = (
    "alpha juliet niner stroke portable maritime megahertz kilohertz hertz gigahertz sideband roger copy qth qsl qrz qso "
    "cq cue dee ex ay bee ee ef gee aitch eye jay kay el em en oh pee ar es tee vee zee zed seventy eighty ninety "
    "seattle dipole vertical yagi handheld repeater simplex"
).split()

NOT_WORDS = re.compile(r"[^a-z' ]+")
SENTENCE = re.compile(r"[.!?;:]+[\"')\]]*\s+|\n\s*\n")
TITLES = (
    (re.compile(r"\bmr\."), "mister"),
    (re.compile(r"\bmrs\."), "missus"),
    (re.compile(r"\bdr\."), "doctor"),
    (re.compile(r"\bst\."), "saint"),
)
COMMON = (
    "the",
    "and",
    "of",
    "to",
    "a",
    "i",
)


def words_of(s: str) -> list[str]:
    return [w for w in (x.strip("'") for x in NOT_WORDS.sub(" ", s).split()) if w]


def fives(w: list[str]) -> set[str]:
    return {" ".join(w[i:i + 5]) for i in range(len(w) - 4)}


def test_fives() -> set[str]:
    out: set[str] = set()

    def walk(o):
        if isinstance(o, str):
            out.update(fives(words_of(o.lower())))
        elif isinstance(o, (dict, list)):
            for x in o.values() if isinstance(o, dict) else o:
                walk(x)
    for p in (os.path.join(ROOT, "nascosto", "data", "transcripts.json"), os.path.join(HERE, "..", "data", "corpus_text.json")):
        with open(p) as f:
            walk(json.load(f))
    return out


_TEST: set[str] = set()


def sentences(line: str) -> str | None:
    t = json.loads(line)["text"]
    m = re.search(r"\*\*\* ?START OF.*?\*\*\*", t, re.S)
    t = t[m.end():] if m else t
    m = re.search(r"\*\*\* ?END OF.*?\*\*\*", t)
    t = t[:m.start()] if m else t
    t = t.lower().replace("’", "'").replace("‘", "'").replace("--", " ").replace("—", " ").replace("-", " ").replace("_", "")
    for a, b in TITLES:
        t = a.sub(b, t)
    out, held = [], 0
    for s in SENTENCE.split(t):
        w = [] if re.search(r"\d", s) else words_of(s)
        if len(w) > 1:
            held += len(fives(w) & _TEST)
            out.append(" ".join(w))
    head = " ".join(out[:400]).split()
    english = sum(w in COMMON for w in head) >= 0.12 * len(head) > 0
    return "\n".join(out) if english and held < 2 else None


def text(folder: str, shards: list[str]) -> None:
    _TEST.update(test_fives())
    for p in shards:
        with Pool(4) as pool, gzip.open(p, "rt") as f, \
                open(os.path.join(folder, os.path.basename(p).split(".")[0] + ".txt"), "w") as out:
            for r in pool.imap(sentences, f, chunksize=8):
                if r:
                    out.write(r + "\n")


def ham(rng: random.Random) -> str:
    """One made-up line of the kind heard on the air."""
    call = lambda: " ".join([
        *rng.choices(NATO, k=rng.choice((1, 2))), rng.choice(DIGITS), *rng.choices(NATO, k=rng.choice((1, 2, 3)))])
    n = lambda k: " ".join(rng.choices(DIGITS, k=k))
    return rng.choice((
        lambda: f"cq cq cq this is {call()} calling cq and standing by",
        lambda: f"cq cq this is {call()} {call()} over",
        lambda: f"{call()} this is {call()} good {rng.choice(('morning', 'afternoon', 'evening'))}",
        lambda: f"you are {rng.choice(('five', 'four', 'three'))} {rng.choice(DIGITS[3:])} "
                f"{rng.choice(('here in', 'into', 'in'))}",
        lambda: f"this is {call()} {rng.choice(('clear', 'listening', 'monitoring', 'portable', 'mobile'))}",
        lambda: f"roger {rng.choice(('that', 'roger'))} thanks for the {rng.choice(('report', 'call', 'contact'))} seventy three",
        lambda: f"{call()} from {call()} seventy three and good dx",
        lambda: f"my name is {rng.choice(NATO)} {' '.join(rng.choices(NATO, k=4))}",
        lambda: f"the frequency is {n(3)} point {n(rng.choice((1, 3)))} megahertz",
        lambda: f"moving to {n(rng.choice((2, 3)))} point {n(3)}",
        lambda: call(),
        lambda: f"grid square {' '.join(rng.choices(NATO, k=2))} {n(2)}",
        lambda: f"please copy {n(rng.choice((3, 4, 5)))}",
        lambda: f"qrz this is {call()}",
        lambda: f"over to you {call()} this is {call()}",
    ))()


def shards(folder: str) -> list[str]:
    return sorted(glob.glob(os.path.join(folder, "*.txt")))


def count(path: str) -> Counter:
    c: Counter = Counter()
    with open(path) as f:
        for line in f:
            c.update(line.split())
    return Counter({w: n for w, n in c.items() if n > 1 and len(w) < 25})


def words(folder: str) -> None:
    share: Counter = Counter()
    with Pool(3) as pool:
        for k in KINDS:
            c: Counter = Counter()
            for one in pool.imap_unordered(count, shards(os.path.join(folder, k))):
                c.update(one)
            n = sum(c.values())
            for w, x in c.items():
                if x > 2:
                    share[w] += x / n / len(KINDS)
    ranked = sorted(share, key=lambda w: (-share[w], w))
    vocab = os.path.join(folder, "vocab.txt")
    if not os.path.isfile(vocab):
        keep = list(dict.fromkeys(NATO + DIGITS + MORE_WORDS))
        have = set(keep)
        keep += [w for w in ranked if w not in have][:N_WORDS - len(keep)]
        with open(vocab, "w") as f:
            f.write(" ".join(keep))
    with open(vocab) as f:
        have = set(f.read().split())
    with open(os.path.join(folder, "rare.json"), "w") as f:
        json.dump([(w, share[w]) for w in ranked if w not in have][:N_RARE], f)


def lines(folder: str) -> None:
    """All of a kind's text to stdout. A recognizer writes no full stops, so up to four sentences are joined."""
    rng = random.Random(1)
    for p in shards(folder):
        run: list[str] = []
        left = 1
        with open(p) as f:
            for line in f:
                run.append(line.strip())
                left -= 1
                if left <= 0:
                    print(" ".join(run))
                    run, left = [], rng.randint(1, 4)
    for _ in range(HAM_LINES):
        print(ham(rng))


def grams_of(path: str) -> list[dict]:
    grams: list[dict] = [{}, {}, {}, {}]
    order = 0
    with open(path) as f:
        for line in f:
            if line[0] == "\\":
                order = int(line[1]) if line[1].isdigit() else 0
            elif order and line.strip():
                p, w, *bo = line.rstrip("\n").split("\t")
                grams[order][w] = float(p), float(bo[0]) if bo else 0.0
    return grams


def pack(folder: str) -> None:
    """ARPA -> npz. Chances and back-off weights are kept as whole eighths of a bit, and turned into integers by a table
    that is in the file too, so that both ends compute with the very same numbers."""
    models = {k: grams_of(os.path.join(folder, k + ".arpa")) for k in KINDS}
    with open(os.path.join(folder, "vocab.txt")) as f:
        vocab = f.read().split()
    never = -9.0                                    # a word that one of the two never saw
    uni = {k: {w: m[1].get(w, (never, 0.0)) for w in vocab} for k, m in models.items()}
    vocab.sort(key=lambda w: (-sum(10 ** uni[k][w][0] for k in KINDS), w))
    ids = {w: i for i, w in enumerate(vocab)}
    start = ids["<s>"] = len(vocab)                 # only ever a word before
    q = lambda lg: np.clip(np.round(-np.asarray(lg) * np.log2(10) * 8), 0, 255).astype(np.uint8)
    bq = lambda lg: np.clip(np.round(-np.asarray(lg) * np.log2(10) * 8) + 64, 0, 255).astype(np.uint8)
    step = lambda x: np.diff(x, prepend=0).astype(np.uint16)        # packs better; np.cumsum in 16 bits undoes it
    out = {}
    for k, m in models.items():
        def table(n):
            rows = [([ids[x] for x in g.split(" ")], p, b) for g, (p, b) in m[n].items() if all(x in ids for x in g.split(" "))]
            rows.sort(key=lambda r: r[0])
            return np.array([r[0] for r in rows], np.int64), [r[1] for r in rows], np.array([r[2] for r in rows])
        two, p2, b2 = table(2)
        three, p3, _ = table(3)
        key, want = two[:, 0] << 16 | two[:, 1], three[:, 0] << 16 | three[:, 1]
        at = np.minimum(np.searchsorted(key, want), len(key) - 1)
        ok = key[at] == want
        tri_n = np.bincount(at[ok], minlength=len(two))
        out.update({
            f"{k}_uni_q": q([uni[k][w][0] for w in vocab]),
            f"{k}_uni_b": bq([uni[k][w][1] for w in vocab] + [m[1]["<s>"][1]]),
            f"{k}_bi_n": np.bincount(two[:, 0], minlength=start + 1).astype(np.uint16),
            f"{k}_bi_step": step(two[:, 1]),
            f"{k}_bi_q": q(p2),
            f"{k}_bi_b": bq(np.where(tri_n > 0, b2, 0.0)),          # read only where a triple begins with the pair
            f"{k}_tri_n": tri_n.astype(np.uint16),
            f"{k}_tri_step": step(three[ok, 2]),
            f"{k}_tri_q": q(np.asarray(p3)[ok]),
        })
        print(k, len(two), "pairs,", int(ok.sum()), "triples")
    with open(os.path.join(folder, "rare.json")) as f:
        rare = [(w, s) for w, s in json.load(f) if w not in ids and sound_of(w)]
    sounds = np.array([sound_hash(sound_of(w)) for w, _ in rare], np.uint32)
    np.savez_compressed(
        OUT,
        vocab_utf8=np.frombuffer("\n".join(vocab).encode(), np.uint8),
        chance=np.array([round(2.0 ** (30 - k / 8)) for k in range(256)], np.int64),
        backoff=np.array([round(2.0 ** (16 - (k - 64) / 8)) for k in range(256)], np.int64),
        rare_utf8=np.frombuffer("\n".join(w for w, _ in rare).encode(), np.uint8),
        rare_q=q(np.log10([s for _, s in rare])),
        rare_sound=np.stack([sounds & 255, sounds >> 8 & 255, sounds >> 16], 1).astype(np.uint8),
        **out,
    )
    print(start, "words,", len(rare), "rarer ones,", os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    step, where, *rest = sys.argv[1:]
    text(where, rest) if step == "text" else {"words": words, "lines": lines, "pack": pack}[step](where)
