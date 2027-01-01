"""When each phoneme of a known sentence is said.

A network gives, for every frame, the odds that it belongs to each phoneme of this very sentence, or to none (silence),
and how long each phoneme should last. The best way to say them all in order is then found exactly.
SPDX-License-Identifier: MIT
"""
from __future__ import annotations

from typing import Iterable, NamedTuple, Sequence

import numpy as np

from nascosto.c1_phoneme import symbols as S
from nascosto.contracts import PhonemeEvent

from .features import FPS

LONGEST = 45                # frames a phoneme may last, 0.48 s
ODDS_WEIGHT = 0.35          # neighbouring frames hear much the same: their odds count for less
LENGTH_SPREAD = 0.35        # of a phoneme's length, natural log
PAUSE_COST = 2.0
NEAR_MS, FAR_COST = 300.0, 8.0      # how far from the events' own times, and the most that being further can cost
FLOOR = -12.0
_NEVER = -1e18


class Phone(NamedTuple):
    ph_id: int
    stress1: int
    stress2: int
    long: int
    new_word: int
    start_ms: float
    end_ms: float


def phones(events: Iterable[PhonemeEvent]) -> list[Phone]:
    """Events -> what is really said: marks go to the phoneme they belong to, breaks to the one after them."""
    out: list[Phone] = []
    stress1 = stress2 = new_word = 0
    for e in events:
        if e.ph_id in S.BREAKS:
            new_word = 1
        elif e.ph_id in S.STRESS:
            stress1, stress2 = int(e.ph_id == S.STRESS1), int(e.ph_id == S.STRESS2)
        elif e.ph_id == S.LONG:
            if out:
                out[-1] = out[-1]._replace(long=1, end_ms=e.start_ms + e.dur_ms)
        else:
            out.append(Phone(e.ph_id, stress1, stress2, 0, new_word, e.start_ms, e.start_ms + e.dur_ms))
            stress1 = stress2 = new_word = 0
    return out


def place(log_odds: np.ndarray, log_frames: np.ndarray, said: Sequence[Phone], near_ms: float | None = NEAR_MS) -> np.ndarray:
    """log_odds [frames, phonemes + 1], the last one silence; log_frames [phonemes] -> [phonemes, 2], first frame and end.

    near_ms: how much the times in `said` are to be trusted; None: not at all."""
    n_frames, n = len(log_odds), len(said)
    odds = ODDS_WEIGHT * np.maximum(log_odds, FLOOR)
    sums = np.concatenate([np.zeros((1, n + 1)), np.cumsum(odds, 0)])
    at, lengths = np.arange(n_frames + 1), np.log(np.arange(1, LONGEST + 1))
    best = np.full(n_frames + 1, _NEVER)        # of everything so far, ending at each frame
    best[0] = 0.0
    began = np.zeros((n, n_frames + 1), int)
    paused = np.zeros((n + 1, n_frames + 1), int)

    def pause(best, cost):
        a = best - sums[:, n] - cost
        top = np.maximum.accumulate(a)
        since = np.maximum.accumulate(np.where(a >= top, at, 0))
        silent = top + sums[:, n]
        return np.where(silent > best, silent, best), np.where(silent > best, since, at)

    for k, p in enumerate(said):
        paused[k] = at
        if k == 0 or p.new_word:
            best, paused[k] = pause(best, PAUSE_COST if k else 0.0)
        start = best - sums[:, k]
        if near_ms is not None:
            start = start - np.minimum((at * 1000 / FPS - p.start_ms) ** 2 / (2 * near_ms ** 2), FAR_COST)
        ways = np.full((n_frames + 1, LONGEST), _NEVER)
        for j in range(min(LONGEST, n_frames)):
            ways[j + 1:, j] = start[:n_frames - j] - (lengths[j] - log_frames[k]) ** 2 / (2 * LENGTH_SPREAD ** 2)
        j = ways.argmax(1)
        best = ways[at, j] + sums[:, k]
        began[k] = at - j - 1
    best, paused[n] = pause(best, 0.0)

    out = np.zeros((n, 2), int)
    end = paused[n][n_frames]
    for k in range(n - 1, -1, -1):
        start = max(began[k][end], 0)
        out[k] = start, end
        end = paused[k][start]
    return out


SILENCE, UNKNOWN = 2, 1     # ids of the mel network for a frame without a phoneme, and for one where none is known


def frames(said: Sequence[Phone], spans: np.ndarray, n_frames: int) -> tuple[np.ndarray, np.ndarray]:
    """Placed phonemes -> per frame: the id, and [stress1, stress2, long, new word, how far into it, how long it is]."""
    ids, flags = np.full(n_frames, SILENCE, np.int64), np.zeros((n_frames, 6), np.float32)
    for p, (a, b) in zip(said, spans):
        b = min(max(b, a + 1), n_frames)
        if b <= a:
            continue
        ids[a:b] = p.ph_id
        flags[a:b, :4] = p.stress1, p.stress2, p.long, p.new_word
        flags[a:b, 4] = (np.arange(b - a) + 0.5) / (b - a)
        flags[a:b, 5] = min((b - a) / 20, 2)
    return ids, flags
