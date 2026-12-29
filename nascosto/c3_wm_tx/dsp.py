"""Filters and harmonic analysis shared by the embedder and the loopback reader. numpy only.
SPDX-License-Identifier: MIT"""
from __future__ import annotations

import numpy as np

FS8 = 8000
SLOT8 = 256                        # one 32 ms slot at 8 kHz
DEC = 8                            # harmonics are kept at 1 kHz
SLOTZ = SLOT8 // DEC               # 32 values of each harmonic per slot
HALF = 160                         # half the harmonic filter: a 40 ms Hann window

_w = np.hanning(2 * HALF + 1)
WINDOW = _w / _w.sum()
CORE = np.r_[np.zeros(SLOTZ // 4), np.ones(SLOTZ // 2), np.zeros(SLOTZ // 4)]   # middle half


def lowpass(fc: float, fs: float, half: int) -> np.ndarray:
    """Linear-phase windowed-sinc low-pass, 2 half + 1 taps, unit gain at 0 Hz."""
    n = np.arange(-half, half + 1)
    h = 2 * fc / fs * np.sinc(2 * fc / fs * n) * np.blackman(2 * half + 1)
    return h / h.sum()


DECIMATE = lowpass(3700.0, 16000, 32)                             # 16 kHz -> 8 kHz
VOICE = lowpass(2700.0, FS8, 80) - lowpass(300.0, FS8, 80)        # what an SSB receiver passes


class Fir:
    """Streaming symmetric FIR. Output sample n is centred on input sample n * step, so it lags
    the input by half the filter, and the audio before the start counts as silence."""

    def __init__(self, h: np.ndarray, step: int = 1) -> None:
        self.h, self.step, self.half = h, step, len(h) // 2
        self.buf = np.zeros(self.half)

    def push(self, x: np.ndarray) -> np.ndarray:
        self.buf = np.concatenate([self.buf, x])
        n = (len(self.buf) - len(self.h)) // self.step + 1
        if n <= 0:
            return np.zeros(0)
        y = np.convolve(self.buf[:(n - 1) * self.step + len(self.h)], self.h, "valid")[::self.step]
        self.buf = self.buf[n * self.step:]
        return y


def harmonics(x: np.ndarray, phi: np.ndarray, ks: np.ndarray, n: int) -> np.ndarray:
    """z[i, m] = (a / 2) e^{j psi} of harmonic ks[i] at sample DEC * m, m = 0 .. n - 1. x and phi
    (the running phase of the pitch, radians) start HALF samples before sample 0."""
    need = (n - 1) * DEC + len(WINDOW)
    y = x[:need] * np.exp(-1j * ks[:, None] * phi[:need])
    seg = np.lib.stride_tricks.sliding_window_view(y, len(WINDOW), axis=1)[:, ::DEC]
    return seg @ WINDOW


def triplet(zm: np.ndarray, z0: np.ndarray, zp: np.ndarray) -> tuple[complex, float]:
    """The carrier's reading over the middle of a slot: (unit-scale phasor e^{j D} times how
    steady it was, the weakest of the three amplitudes)."""
    r = np.sum(CORE * zp * zm * np.conj(z0) ** 2)
    n = np.sum(CORE * np.abs(zp) * np.abs(zm) * np.abs(z0) ** 2) + 1e-30
    a = np.sum(CORE * np.minimum(np.minimum(np.abs(zp), np.abs(zm)), np.abs(z0))) / CORE.sum()
    return complex(r / n), float(a)
