"""The hiss: a second way to carry bits, under and between the words (layout: HISS.md).

75 faint tones, each holding a new known-or-data symbol every 32 ms, sound like breath and band noise. The
receiver needs no pitch for it, so it holds up where Mode H runs out. Its loudness follows the voice: soft in
pauses, well down under quiet speech, up with loud speech. Jeff chose these levels by ear on 2026-12-29.
SPDX-License-Identifier: MIT
"""
from __future__ import annotations

from typing import Callable

import numpy as np

from nascosto.contracts import HISS_SLOT_BITS as BITS, HissSlotTx, SAMPLE_RATE_HZ as SR, WM_SLOT_SAMPLES_16K as SLOT

# ---- the layout: what a receiver may rely on ----

HISS_VERSION = 1
TONES = np.arange(11, 86)                    # times 31.25 Hz: 343.75 to 2656.25 Hz
N_TONES = len(TONES)
RAMP = 256
SYMBOL = SLOT + RAMP                         # samples a symbol lasts, ramps included; the next overlaps it
START = 316 * np.arange(N_TONES) % SLOT      # tone i starts its symbols this long after the slot does
PERIOD = 64                                  # slots before the known pattern repeats (2.048 s)
assert BITS == 2 * (N_TONES - N_TONES // 5)

_r = np.sin(np.pi / 2 * (np.arange(RAMP) + 0.5) / RAMP)
WINDOW = np.concatenate([_r, np.ones(SLOT - RAMP), _r[::-1]])


def _turns() -> np.ndarray:
    """[PERIOD, N_TONES] quarter turns 0..3, from xorshift32 seeded with 0x4E415343, two top bits a time."""
    v, out = 0x4E415343, []
    for _ in range(PERIOD * N_TONES):
        v ^= v << 13 & 0xFFFFFFFF
        v ^= v >> 17
        v ^= v << 5 & 0xFFFFFFFF
        out.append(v >> 30)
    return np.array(out).reshape(PERIOD, N_TONES)


TURNS = _turns()
KNOWN = (np.arange(N_TONES)[None, :] + 2 * np.arange(PERIOD)[:, None]) % 5 == 0     # cells without data


def symbols(j: int, bits: np.ndarray) -> np.ndarray:
    """The 75 complex symbols of slot j. bits: BITS of them, two to a data tone, lowest tone first."""
    p = j % PERIOD
    s = np.ones(N_TONES, complex)
    b = 2.0 * np.asarray(bits, float).reshape(-1, 2) - 1
    s[~KNOWN[p]] = (b[:, 0] + 1j * b[:, 1]) / np.sqrt(2)
    return s * 1j ** TURNS[p]


# ---- how loud: the sender's own business ----

PAUSE_DB = 16.0                   # in pauses: this far under the talker's mean level
LOUD_DB = 8.0                     # loud speech: this far under the voice at that moment
QUIET_DB = 26.0                   # quiet speech: this far under it
LOUD_AT, KNEE = 2.0, 10.0         # full strength from here (dB over the mean), QUIET_DB this far below
PAUSE_AT, PAUSE_FADE = -26.0, 8.0     # a pause is below this (dB from the mean), and none is this far above
HOLD_MS = 80                      # and stays clear of words by this much on either side
LOW_HZ, FULL_HZ, LOW_DB = 1000.0, 1300.0, 30.0      # under speech: nothing by a low voice's harmonics

_f = TONES * SR / SLOT
UNDER_SPEECH = 10 ** (-LOW_DB / 20 * np.clip((FULL_HZ - _f) / (FULL_HZ - LOW_HZ), 0, 1))
MS = SR // 1000


def speech_gain(level_db: np.ndarray) -> np.ndarray:
    """Hiss amplitude under speech, in units of the mean voice, for a voice level in dB from that mean."""
    under = LOUD_DB + (QUIET_DB - LOUD_DB) * np.clip((LOUD_AT - level_db) / KNEE, 0, 1)
    return 10 ** ((level_db - under) / 20)


def pause_gain(level_db: np.ndarray) -> np.ndarray:
    """The same in pauses; level_db is the loudest the voice gets within HOLD_MS."""
    return 10 ** (-PAUSE_DB / 20) * np.clip(1 - (level_db - PAUSE_AT) / PAUSE_FADE, 0, 1)


def _hann(ms: int) -> np.ndarray:
    w = np.hanning(ms + 2)[1:-1]
    return w / w.sum()


class Loudness:
    """Turns the voice, as it arrives, into the two hiss amplitudes at 1 kHz: under speech and in pauses.
    Value i belongs to sample MS * i and is ready LEAD samples later."""

    BAND = (np.sinc(2 * 2700 / SR * (np.arange(321) - 160)) * 2 * 2700 / SR
            - np.sinc(2 * 300 / SR * (np.arange(321) - 160)) * 2 * 300 / SR) * np.hamming(321)
    A, B, C = _hann(39), _hann(39), _hann(19)     # level; fade in pauses; fade under speech (ms)
    LEAD = 160 + MS * (19 + HOLD_MS + 19 + 1)
    MEAN_MS, CATCH_MS = 4000, 300                 # how slowly the mean level moves, and when far too low

    def __init__(self) -> None:
        self.x = np.zeros(320)
        self.part = np.zeros(0)
        self.p = np.zeros(19)                     # band power per ms, before smoothing
        self.mean, self.heard, self.silent = 0.0, 0, 0
        self.db: list[float] = [-99.0] * (HOLD_MS + 19)    # level per ms, dB from the running mean
        self.ref: list[float] = [0.0] * (HOLD_MS + 19)
        self.speech: list[float] = []
        self.pause: list[float] = []
        self.early = 160 // MS                    # values before sample 0, from the band filter's delay

    def _mean(self, p: float) -> float:
        """The talker's mean power, from what is loud enough to be speech."""
        if p > self.mean * 10 ** (PAUSE_AT / 10) and p > 1e-9:
            if p > 10 * self.mean:
                self.heard = min(self.heard, self.CATCH_MS)
            self.heard = min(self.heard + 1, self.MEAN_MS)
            self.mean += (p - self.mean) / self.heard
            self.silent = 0
        else:
            self.silent += 1
            if self.silent > 2000:                # a long silence, or a much quieter talker: let go
                self.mean *= 10 ** (-0.3 / 1000)
        return self.mean

    def push(self, pcm: np.ndarray) -> None:
        self.x = np.concatenate([self.x, pcm])
        if len(self.x) > 320:
            y = np.convolve(self.x, self.BAND, "valid")
            self.x = self.x[-320:]
            y = np.concatenate([self.part, y * y])
            n = len(y) // MS
            self.part = y[n * MS:]
            self.p = np.concatenate([self.p, y[:n * MS].reshape(n, MS).mean(1)])
        if len(self.p) < len(self.A):
            return
        for p in np.convolve(self.p, self.A, "valid"):
            m = self._mean(float(p))
            self.db.append(10 * np.log10(p / m + 1e-10) if m else -99.0)
            self.ref.append(np.sqrt(m))
        self.p = self.p[len(self.p) - len(self.A) + 1:]
        h, w = HOLD_MS, 19
        n = len(self.db) - 2 * (h + w)
        if n <= 0:
            return
        db, ref = np.array(self.db), np.array(self.ref)
        top = np.lib.stride_tricks.sliding_window_view(db, 2 * h + 1).max(1)
        a = np.convolve(pause_gain(top), self.B, "valid") * ref[h + w:len(ref) - h - w]
        v = speech_gain(db) * ref
        s = np.convolve(v, self.C, "valid")[h + w - 9:len(db) - h - w - 9]
        k = min(self.early, len(a))
        self.early -= k
        self.pause += a[k:].tolist()
        self.speech += s[k:].tolist()
        del self.db[:n], self.ref[:n]


class Hiss:
    """push(voice) as it arrives, then add(marked) to the output samples, in order and at least LEAD behind.

    source(slot) gives the slot's HissSlotTx, or None for a slot to leave without hiss."""

    LEAD = Loudness.LEAD

    def __init__(self, source: Callable[[int], "HissSlotTx | None"]) -> None:
        self.source = source
        self.loud = Loudness()
        self.gains = np.zeros((2, 0))             # speech and pause gain per ms, from ms self.g0
        self.g0 = 0
        self.sum = np.zeros((2, 0))               # all tones added up: weighted for speech, and flat
        self.done = 0                             # samples given out
        self.j = 0                                # next slot to lay down
        self.turn = np.exp(2j * np.pi * np.arange(SLOT) / SLOT)
        self.at = START[:, None] + np.arange(SYMBOL)[None, :]
        self.tone = self.turn[TONES[:, None] * self.at % SLOT] * WINDOW

    def push(self, pcm: np.ndarray) -> None:
        self.loud.push(np.asarray(pcm, float))

    def _lay(self) -> None:
        """Put slot j's symbols into the running sums."""
        base = self.j * SLOT - self.done
        need = base + SLOT + SYMBOL
        if need > self.sum.shape[1]:
            self.sum = np.concatenate([self.sum, np.zeros((2, need - self.sum.shape[1]))], 1)
        s = self.source(self.j)
        if s is not None:
            w = np.real(symbols(self.j, s.bits)[:, None] * self.tone) * np.sqrt(2 / N_TONES)
            for r, g in enumerate((UNDER_SPEECH, np.ones(N_TONES))):
                np.add.at(self.sum[r], base + self.at, w * g[:, None])
        self.j += 1

    def add(self, y: np.ndarray) -> np.ndarray:
        n = len(y)
        if not n:
            return y
        while self.j * SLOT < self.done + n:
            self._lay()
        new = min(len(self.loud.speech), len(self.loud.pause))
        self.gains = np.concatenate([self.gains, [self.loud.speech[:new], self.loud.pause[:new]]], 1)
        del self.loud.speech[:new], self.loud.pause[:new]
        t = np.arange(self.done, self.done + n) / MS - self.g0
        i, u = t.astype(int), t % 1
        if i[-1] + 1 >= self.gains.shape[1]:
            raise ValueError(f"the hiss needs {self.LEAD} samples more voice than it is asked to mark")
        g = self.gains[:, i] * (1 - u) + self.gains[:, i + 1] * u
        out = y + np.sum(g * self.sum[:, :n], 0)
        self.sum = self.sum[:, n:]
        self.done += n
        k = self.done // MS - self.g0
        self.gains, self.g0 = self.gains[:, k:], self.g0 + k
        return out
