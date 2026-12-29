"""Write data/tables.npz, the packer's symbol and duration statistics (model.py reads it).

    python nascosto/c1_phoneme/tools/train_tables.py GUTENBERG_DIR

GUTENBERG_DIR is NLTK's "Project Gutenberg Selections" (public domain). The books used are listed
in BOOKS: prose by six authors, about 634,000 words. Jane Austen's are left out because a test clip
is hers. Durations come from data/duration_clips.json. Nothing here sees the eight test clips.
SPDX-License-Identifier: MIT
"""
import json
import math
import multiprocessing
import os
import re
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.abspath(os.path.join(HERE, "..", "..", "..")))
from nascosto.c1_phoneme import model as M, symbols as S, timeline  # noqa: E402
from nascosto.c1_phoneme.coder import TOTAL  # noqa: E402
from nascosto.contracts import PhonemeEvent  # noqa: E402
from tts.stts_frontend import text_to_ids  # noqa: E402

DATA = os.path.join(HERE, "..", "data")
BOOKS = ("chesterton-ball chesterton-brown chesterton-thursday edgeworth-parents melville-moby_dick "
         "carroll-alice bryant-stories burgess-busterbrown").split()
TOGETHER = 5                    # sentences per training utterance
SEP = 64
# grid in ms -> spread of the log-logistic for phones; silences vary more. Chosen on the duration
# clips alone, each scored with weights fitted to the other five.
SPREAD = {30: 0.28, 60: 0.17, 120: 0.12}
BREAK_SPREAD, FLOOR, RIDGE = 0.45, 0.02, 3.0


def sentences(path):
    t = open(path, encoding="latin1").read()
    t = re.sub(r"\[.*?\]", "", t, flags=re.S).replace("_", "").replace("--", ", ")
    t = re.sub(r"\bCHAPTER .*", "", t)
    t = re.sub(r"\s+", " ", re.sub(r'["()*]', " ", t))
    return [s for s in re.split(r"(?<=[.?!;:]) +", t)
            if 3 < len(s.split()) < 60 and not re.search(r"\d|[A-Z]{3}", s)]


def _ids(text):
    return text_to_ids(text)[0]


def corpus(folder):
    texts = []
    for b in BOOKS:
        s = sentences(os.path.join(folder, b + ".txt"))
        texts += [" ".join(s[k:k + TOGETHER]) for k in range(0, len(s), TOGETHER)]
    with multiprocessing.Pool() as pool:
        return pool.map(_ids, texts, 100)


def ngrams(utterances):
    """{n: contexts, first entry of each, symbols, Kneser-Ney counts, plain counts}. A plain count
    says how often a gram occurs; a Kneser-Ney one, after how many different symbols."""
    a = np.concatenate([np.array(u + [SEP], np.int64) for u in utterances])

    def grams(n):
        key, bad = np.zeros(len(a) - n + 1, np.int64), np.zeros(len(a) - n + 1, bool)
        for j in range(n):
            w = a[j:len(a) - n + 1 + j]
            key, bad = key << 7 | w, bad | (w == SEP)
        return key[~bad]

    out = {}
    for n in range(1, M.MAX_ORDER + 1):
        raw, c = np.unique(grams(n), return_counts=True)
        plain = c
        if 1 < n < M.MAX_ORDER:
            longer = np.unique(grams(n + 1)) & (1 << 7 * n) - 1
            seen, kinds = np.unique(longer, return_counts=True)
            at = np.searchsorted(raw, seen)
            plain, c = c, c.copy()              # grams that only ever open an utterance keep theirs
            c[at] = kinds
        ctx, first = np.unique(raw >> 7, return_index=True)
        packed = np.zeros(len(ctx), np.int64)
        for j in range(n - 1):
            packed |= (ctx >> 7 * j & 127) << 6 * j
        out[n] = packed.astype(np.uint32), np.append(first, len(raw)).astype(np.uint32), \
            (raw & 127).astype(np.uint8), *(np.minimum(x, 65535).astype(np.uint16) for x in (c, plain))
    return out


def duration_clips():
    with open(os.path.join(DATA, "duration_clips.json")) as f:
        return [[PhonemeEvent(*e) for e in c] for c in json.load(f)["clips"].values()]


def length_rows(clips):
    rows, held = [], {}
    for ev in clips:
        ids = [e.ph_id for e in ev]
        el = timeline.parse(ids)
        ends = timeline.bounds(ev, el)
        for k, e in enumerate(el):
            ms = ends[k] - ev[e.a].start_ms
            if e.is_break:
                kind = {S.BOS: "^", S.SPACE: "space"}.get(ids[e.a], ",")
                held.setdefault(kind, []).append(ms > 0)
            if ms > 0:
                rows.append((M.features(ids, el[k - 1] if k else None, e, el[k + 1] if k + 1 < len(el) else None), ms))
    return rows, held


def fit(rows):
    names = sorted({f for r, _ in rows for f in r})
    a = np.zeros((len(rows), len(names)))
    for i, (r, _) in enumerate(rows):
        a[i, [names.index(f) for f in r]] = 1
    y = np.array([math.log(max(ms, 10)) for _, ms in rows])
    w = np.linalg.solve(a.T @ a + RIDGE * np.eye(len(names)), a.T @ y)
    return names, np.round(w * M.W_ONE).astype(np.int32)


def length_tables(grid):
    out = np.zeros((2, M.N_MU, M.N_LEN), np.uint16)
    for b, spread in enumerate((SPREAD[grid], BREAK_SPREAD)):
        for m in range(M.N_MU):
            edge = (np.arange(M.N_LEN - 1) + 0.5) * grid
            cdf = 1 / (1 + np.exp(-(np.log(edge) - (M.MU_LO + M.MU_STEP * m)) / spread))
            p = np.diff(np.concatenate([[0], cdf, [1]]))
            f = np.floor((p * (1 - FLOOR) + FLOOR / M.N_LEN) * (TOTAL - M.N_LEN)).astype(np.int64) + 1
            f[np.argmax(f)] += TOTAL - f.sum()
            out[b, m] = f
    return out


def main():
    z = {}
    for n, (ctx, at, sym, cnt, plain) in ngrams(corpus(sys.argv[1])).items():
        z.update({f"ctx{n}": ctx, f"at{n}": at, f"sym{n}": sym, f"cnt{n}": cnt})
        if 1 < n < M.MAX_ORDER:
            z[f"plain{n}"] = plain
        print(f"order {n}: {len(ctx)} contexts, {len(sym)} entries")
    rows, held = length_rows(duration_clips())
    names, w = fit(rows)
    z["feat"], z["weight"] = np.array(names), w
    share = {k: (sum(v) + 1) / (len(v) + 2) for k, v in held.items()}
    print("breaks that hold silence:", {k: round(v, 3) for k, v in share.items()})
    z["held"] = np.array([[i, round(TOTAL * share[{S.BOS: "^", S.SPACE: "space"}.get(i, ",")])]
                          for i in sorted(S.BREAKS)], np.int64)
    z["grids"] = np.array(sorted(SPREAD))
    for g in SPREAD:
        z[f"len{g}"] = length_tables(g)
    np.savez_compressed(os.path.join(DATA, "tables.npz"), **z)
    print(os.path.getsize(os.path.join(DATA, "tables.npz")), "bytes")


if __name__ == "__main__":
    main()
