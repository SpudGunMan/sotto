"""Train data/word_tables.npz, WordCodec's word predictor: how likely each of 65,000 words is after the two before it.

    python train_word_tables.py text  DIR SHARD.jsonl.gz ...     # each shard -> DIR/SHARD.txt, one sentence a line
    python train_word_tables.py words DIR                        # -> DIR/vocab.txt, DIR/train.txt
    lmplz -o 3 --prune 0 30 100 --limit_vocab_file DIR/vocab.txt --discount_fallback --skip_symbols \\
          -S 4G -T DIR < DIR/train.txt > DIR/words.arpa
    python train_word_tables.py pack  DIR                        # -> data/word_tables.npz

lmplz is KenLM's (github.com/kpu/kenlm). The shipped table was made from two shards of the Common Pile on Hugging Face:
- common-pile/project_gutenberg, v0/documents/00000_pg.jsonl.gz: books in the public domain, 127 million words
- common-pile/youtube, 00000_youtube_commons.jsonl.gz: transcripts of talks and videos under CC BY, 99 million words
and made-up amateur radio exchanges (ham()). A book or transcript that holds two runs of five words from the test clips is
left out whole, so the clips are new to the table. About 15 minutes on 4 cores, 8 GB of memory.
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
OUT = os.path.join(HERE, "..", "data", "word_tables.npz")
N_WORDS = 65000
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


def words(folder: str) -> None:
    rng = random.Random(1)
    parts = sorted(p for p in glob.glob(os.path.join(folder, "*.txt")) if os.path.basename(p) not in ("vocab.txt", "train.txt"))
    share: Counter = Counter()
    with open(os.path.join(folder, "train.txt"), "w") as out:
        for p in parts:
            c: Counter = Counter()
            run: list[str] = []
            left = 1
            with open(p) as f:
                for line in f:
                    run.append(line.strip())
                    left -= 1
                    if left <= 0:               # a recognizer writes no full stops: join up to four sentences
                        one = " ".join(run)
                        c.update(one.split())
                        out.write(one + "\n")
                        run, left = [], rng.randint(1, 4)
            n = sum(c.values())
            for w, k in c.items():
                share[w] += k / n / len(parts)
        for _ in range(HAM_LINES):
            out.write(ham(rng) + "\n")
    keep = list(dict.fromkeys(NATO + DIGITS + MORE_WORDS))
    have = set(keep)
    keep += [w for w, _ in share.most_common(N_WORDS + len(keep)) if w not in have][:N_WORDS - len(keep)]
    with open(os.path.join(folder, "vocab.txt"), "w") as f:
        f.write(" ".join(keep))


def pack(folder: str) -> None:
    """ARPA -> npz. Chances and back-off weights are kept as whole eighths of a bit, and turned into integers by a table
    that is in the file too, so that both ends compute with the very same numbers."""
    grams: list[list[tuple]] = [[], [], [], []]
    order = 0
    with open(os.path.join(folder, "words.arpa")) as f:
        for line in f:
            if line[0] == "\\":
                order = int(line[1]) if line[1].isdigit() else 0
            elif order and line.strip():
                p, w, *bo = line.rstrip("\n").split("\t")
                grams[order].append((w, float(p), float(bo[0]) if bo else 0.0))
    skip = {"<unk>", "</s>"}
    uni = sorted((g for g in grams[1] if g[0] not in skip and g[0] != "<s>"), key=lambda g: (-g[1], g[0]))
    ids = {w: i for i, (w, _, _) in enumerate(uni)}
    start = ids["<s>"] = len(uni)               # only ever a word before
    uni += [(w, -99.0, b) for w, _, b in grams[1] if w == "<s>"]
    q = lambda lg: np.clip(np.round(-np.asarray(lg) * np.log2(10) * 8), 0, 255).astype(np.uint8)
    bq = lambda lg: np.clip(np.round(-np.asarray(lg) * np.log2(10) * 8) + 64, 0, 255).astype(np.uint8)

    def table(n):
        rows = []
        for g, p, b in grams[n]:
            w = g.split(" ")
            if not skip & set(w):
                rows.append(([ids[x] for x in w], p, b))
        rows.sort(key=lambda r: r[0])
        return np.array([r[0] for r in rows], np.int64), [r[1] for r in rows], [r[2] for r in rows]
    two, p2, b2 = table(2)
    three, p3, _ = table(3)
    key = two[:, 0] << 16 | two[:, 1]
    at = np.searchsorted(key, three[:, 0] << 16 | three[:, 1])
    ok = (at < len(key)) & (key[np.minimum(at, len(key) - 1)] == (three[:, 0] << 16 | three[:, 1]))
    np.savez_compressed(
        OUT,
        vocab_utf8=np.frombuffer("\n".join(w for w, _, _ in uni[:start]).encode(), np.uint8),
        chance=np.array([round(2.0 ** (30 - k / 8)) for k in range(256)], np.int64),
        backoff=np.array([round(2.0 ** (16 - (k - 64) / 8)) for k in range(256)], np.int64),
        uni_q=q([p for _, p, _ in uni[:start]]),
        uni_b=bq([b for _, _, b in uni]),
        bi_n=np.bincount(two[:, 0], minlength=start + 1).astype(np.uint16),
        bi_word=two[:, 1].astype(np.uint16),
        bi_q=q(p2),
        bi_b=bq(b2),
        tri_n=np.bincount(at[ok], minlength=len(two)).astype(np.uint16),
        tri_word=three[ok, 2].astype(np.uint16),
        tri_q=q(np.asarray(p3)[ok]),
    )
    print(start, "words,", len(two), "pairs,", int(ok.sum()), "triples,", os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    step, where, *rest = sys.argv[1:]
    text(where, rest) if step == "text" else {"words": words, "pack": pack}[step](where)
