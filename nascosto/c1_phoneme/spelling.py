"""Phones alone -> SottoTTS spelling: word spaces, stress and length marks put back by likelihood.

A phone recognizer hears no word spaces or stress, but the voices were trained with both, and the
packer's predictor expects them: a bare phone string costs it half as much again. So this finds
the likeliest full spelling of a phone string under that same predictor. It may add marks and swap
spellings of one phone (SAME), never change a phone. SPDX-License-Identifier: MIT
"""
from __future__ import annotations

from typing import Sequence

import numpy as np

from . import symbols as S
from .model import tables

_I = S.ID
SAME = {_I["t"]: (_I["ɾ"],), _I["ɾ"]: (_I["t"],), _I["ɪ"]: (_I["ᵻ"],), _I["ə"]: (_I["ɐ"],)}
_TAKES_LONG = frozenset(_I[c] for c in "iuɑɔɜ")
BEAM = 24


class _LogP:
    def __init__(self):
        self._memo: dict[tuple, np.ndarray] = {}

    def __call__(self, h: tuple) -> np.ndarray:
        h = h[-4:]
        if h not in self._memo:
            if len(self._memo) > 100000:
                self._memo.clear()
            self._memo[h] = np.log2(tables().symbol_table(h)[1] / 65536.0)
        return self._memo[h]


_logp = _LogP()


def spell(history: Sequence[int], phones: Sequence[tuple[int, ...]], pause: Sequence[bool],
          count: int | None = None) -> list[tuple[tuple[int, ...], tuple[int, ...]]]:
    """[(marks before, symbols)] for the first `count` phones; the rest only help to decide.

    history: the symbols already sent. pause[k]: a silence comes before phone k; it gets a comma.
    """
    count = len(phones) if count is None else count
    start = tuple(history[-4:]) or (S.BOS,)
    paths: list[tuple[float, tuple, tuple]] = [(0.0, start, ())]       # (bits, last symbols, choices)
    for k, ph in enumerate(phones):
        ph = tuple(i for i in ph if i != S.LONG)
        forms = [ph] + [(v,) for v in SAME.get(ph[0], ()) if len(ph) == 1]
        if len(ph) == 1 and ph[0] in _TAKES_LONG:
            forms.append(ph + (S.LONG,))
        vowel = ph[0] in S.VOWELS
        opened = k == 0 and not history
        if opened:
            breaks: list[tuple[int, ...]] = [()]
        elif pause[k]:
            breaks = [(_I[","], S.SPACE), (_I["."], S.SPACE)]
        else:
            breaks = [(), (S.SPACE,)]
        new: dict[tuple, tuple] = {}
        for v, h, done in paths:
            for br in breaks:
                if not br and not opened and len(ph) and S.PHONEME_SYMBOLS[h[-1]] + S.PHONEME_SYMBOLS[ph[0]] in S.DIGRAPHS:
                    continue                    # would read as one phone: these need a space
                for st in ((), (S.STRESS1,), (S.STRESS2,)) if vowel else ((),):
                    for f in forms:
                        u, g = v, h
                        for i in (*br, *st, *f):
                            u, g = u + _logp(g)[i], (*g, i)[-4:]
                        if g not in new or new[g][0] < u:
                            new[g] = u, g, (*done, ((*br, *st), f)) if k < count else done
        paths = sorted(new.values(), key=lambda p: -p[0])[:BEAM]
    return list(paths[0][2])
