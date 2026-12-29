"""The packer's fixed statistics: which symbol comes next, and how long a phone lasts.

Integers throughout, so that both ends of the link (and a later C port) compute the same tables.
tools/train_tables.py writes data/tables.npz: from public-domain books for the symbols, and from
six speech clips outside the test corpus for the durations.

  * Symbols: a Kneser-Ney n-gram over the 64 symbols, up to `order` symbols long. Stress marks and
    word spaces are symbols like any other; after a few phones they are nearly free.
  * Durations: a log-linear mean from the phone and its surroundings, then a log-logistic spread.
SPDX-License-Identifier: MIT
"""
from __future__ import annotations

import os
from functools import lru_cache
from typing import Sequence

import numpy as np

from nascosto.contracts import PHONEME_SYMBOLS

from . import symbols as S
from .coder import TOTAL
from .timeline import Elem

PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data", "tables.npz")
MAX_ORDER = 5
N_SYM = 64
N_LEN = 41                      # duration steps 0..39, then "longer"
MU_STEP, MU_LO, N_MU = 0.08, 2.6, 60      # mean log(ms) = MU_LO + MU_STEP * index
W_ONE = 256                     # duration weights are in 1/256 of ln

_VOICELESS = set("ptkcfθsʃhxʔ")
_LIQUID = set("lɹrwj")


def next_class(i: int | None) -> str:
    """The kind of phone a token starts, as far as it changes the length of its neighbours."""
    if i is None:
        return "#"
    s = PHONEME_SYMBOLS[i]
    return ("V" if i in S.VOWELS else "N" if s in "mnŋ" else "L" if s in _LIQUID
            else "U" if s in _VOICELESS else "D")


def features(ids: Sequence[int], prev: Elem | None, e: Elem, nxt: Elem | None) -> list[str]:
    """What the length of element e depends on. prev and nxt are the elements beside it."""
    if e.is_break:
        return ["break", "b:" + ("^" if ids[e.a] == S.BOS else "space" if ids[e.a] == S.SPACE else ",")]
    v = "v" if ids[e.a] in S.VOWELS else "c"
    f = ["phone", "n:" + S.to_phones(ids[e.a:e.b])[0]]
    if ids[e.b - 1] == S.LONG:
        f.append("long")
    marks = ids[prev.b if prev else 0:e.a]
    if v == "v":
        f.append("st1" if S.STRESS1 in marks else "st2" if S.STRESS2 in marks else "st0")
    if prev is None or prev.is_break:
        f.append("first" + v)
    if nxt is not None and nxt.is_break:
        f.append("last" + v)
        if ids[nxt.a] != S.SPACE:
            f.append("final" + v)
    elif nxt is not None:
        f.append("to" + v + next_class(ids[nxt.a]))
    if prev is not None and not prev.is_break:
        f.append("from" + v + next_class(ids[prev.a]))
    return f


class Tables:
    def __init__(self, path: str = PATH):
        with np.load(path) as z:
            self._ctx = [z[f"ctx{n}"].tolist() for n in range(1, MAX_ORDER + 1)]
            self._at = [z[f"at{n}"].tolist() for n in range(1, MAX_ORDER + 1)]
            self._sym = [z[f"sym{n}"].astype(np.int64) for n in range(1, MAX_ORDER + 1)]
            self._cnt = [z[f"cnt{n}"].astype(np.int64) for n in range(1, MAX_ORDER + 1)]
            self._plain = {n: z[f"plain{n}"].astype(np.int64) for n in range(2, MAX_ORDER)}
            self.weights = dict(zip(z["feat"].tolist(), z["weight"].tolist()))
            self.held = {int(i): int(f) for i, f in z["held"]}
            self._len = {int(g): z[f"len{g}"].astype(np.int64) for g in z["grids"]}
        self._index = [{c: k for k, c in enumerate(ctx)} for ctx in self._ctx]

    def symbol_table(self, history: Sequence[int], order: int = MAX_ORDER) -> tuple[np.ndarray, np.ndarray]:
        """(cumulative, frequency) of the 64 symbols after `history`."""
        return self._symbols(tuple(history[-(order - 1):]), order)

    @lru_cache(maxsize=200000)
    def _symbols(self, h: tuple, order: int) -> tuple[np.ndarray, np.ndarray]:
        q = np.full(N_SYM, TOTAL // N_SYM, np.int64)
        for n in range(len(h) + 1):             # contexts of 0, 1, ... symbols, each correcting the last
            key = 0
            for s in h[len(h) - n:]:
                key = key << 6 | s
            k = self._index[n].get(key)
            if k is None:
                break
            a, b = self._at[n][k], self._at[n][k + 1]
            top = n == order - 1 and n + 1 < MAX_ORDER      # a shorter model than the table's own
            sym, c = self._sym[n][a:b], (self._plain[n + 1] if top else self._cnt[n])[a:b]
            total = int(c.sum())
            q = q * (3 * (b - a)) // (4 * total)            # 3/4 off every count, shared out below
            q[sym] += np.maximum(4 * c - 3, 0) * TOTAL // (4 * total)
        q = 1 + q * (TOTAL - 2 * N_SYM) // TOTAL            # nothing is impossible
        q[int(np.argmax(q))] += TOTAL - int(q.sum())
        return np.concatenate([[0], np.cumsum(q)[:-1]]), q

    def mean_index(self, feats: Sequence[str]) -> int:
        w = sum(self.weights.get(f, 0) for f in feats)
        lo, step = round(MU_LO * W_ONE), round(MU_STEP * W_ONE)
        return max(0, min(N_MU - 1, (w - lo + step // 2) // step))

    def mean_ms(self, feats: Sequence[str]) -> int:
        """Expected length, for timing that is not sent."""
        return round(float(np.exp(sum(self.weights.get(f, 0) for f in feats) / W_ONE)))

    def length_table(self, grid: int, feats: Sequence[str], is_break: bool) -> np.ndarray:
        """Frequencies of 0..39 grid steps and of "longer"."""
        return self._len[grid][int(is_break), self.mean_index(feats)]


@lru_cache(maxsize=1)
def tables() -> Tables:
    return Tables()
