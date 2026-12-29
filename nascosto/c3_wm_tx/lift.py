"""Treble lift ahead of the Mode H embedder: 6 dB per octave from 550 to 2600 Hz, the filter of pull
request 226 at a fixed level. SPDX-License-Identifier: MIT"""
from __future__ import annotations

import numpy as np

from nascosto.contracts import SAMPLE_RATE_HZ

LO, HI = 550.0, 2600.0
LEVEL = 10 ** (-5.9 / 20)          # keeps the corpus clips' mean power

_z, _p = (2 * SAMPLE_RATE_HZ / (2 * np.pi * f) for f in (LO, HI))      # bilinear transform
_POLE = (_p - 1) / (_p + 1)
_B0, _B1 = LEVEL * (1 + _z) / (1 + _p), LEVEL * (1 - _z) / (1 + _p)
TAPS = _B0 * _POLE ** np.arange(16)                      # the pole is at 0.32, so this is all of it
TAPS[1:] += _B1 * _POLE ** np.arange(15)


class TrebleLift:
    """push(pcm) returns as many samples as it was given, lifted."""

    def __init__(self) -> None:
        self.past = np.zeros(len(TAPS) - 1)

    def push(self, x: np.ndarray) -> np.ndarray:
        x = np.concatenate([self.past, np.asarray(x, float)])
        self.past = x[len(x) - len(TAPS) + 1:]
        return np.convolve(x, TAPS, "valid")


def gain_db(f_hz: float | np.ndarray) -> np.ndarray:
    """What the lift does at a frequency, for a receiver that wants the voice's own colour back."""
    w = np.exp(-2j * np.pi * np.multiply.outer(f_hz, np.arange(len(TAPS))) / SAMPLE_RATE_HZ)
    return 20 * np.log10(np.abs(w @ TAPS))
