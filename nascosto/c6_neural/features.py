"""What the two networks see of the received audio: a fine spectrum that shows the voice's harmonics, and a quick one
that shows when each sound starts. 93.75 frames a second, Vocos's own clock. SPDX-License-Identifier: MIT"""
from __future__ import annotations

import numpy as np
from scipy.signal import hilbert, resample_poly

SR = 12000
N_FFT = 512
HOP = 128
FPS = SR / HOP
LO, HI = 8, 129             # bins of the fine spectrum: 187 to 3000 Hz
QUICK = 24                  # bands of the quick one
QUICK_AT, QUICK_LEN = 168, 176      # its window, 15 ms in the middle of the 43 ms frame


def _bands() -> np.ndarray:
    e, f = np.linspace(LO, HI - 1, QUICK + 2), np.arange(N_FFT // 2 + 1)
    return np.array([np.clip(np.minimum((f - a) / (b - a), (c - f) / (c - b)), 0, None)
                     for a, b, c in zip(e, e[1:], e[2:])])


def _hann(n: int) -> np.ndarray:
    return 0.5 - 0.5 * np.cos(2 * np.pi * np.arange(n) / n)


FINE_WINDOW = _hann(N_FFT)
QUICK_WINDOW = np.zeros(N_FFT)
QUICK_WINDOW[QUICK_AT:QUICK_AT + QUICK_LEN] = _hann(QUICK_LEN)
BANDS = _bands()


def tuned(pcm: np.ndarray, df_hz: float) -> np.ndarray:
    """Received audio at 16 kHz -> 12 kHz, with the tuning error taken out."""
    y = np.asarray(pcm, float)
    if df_hz:
        y = np.real(hilbert(y) * np.exp(-2j * np.pi * df_hz * np.arange(len(y)) / 16000))
    y = resample_poly(y, 3, 4)
    return (y / (np.abs(y).max() + 1e-9)).astype(np.float32)


def features(x: np.ndarray) -> np.ndarray:
    """[N] at 12 kHz -> [1 + N // HOP, 145]"""
    x = np.pad(np.asarray(x, float), N_FFT // 2, mode="reflect")
    f = np.lib.stride_tricks.sliding_window_view(x, N_FFT)[::HOP]
    fine = np.abs(np.fft.rfft(f * FINE_WINDOW, axis=1))[:, LO:HI]
    quick = np.sqrt(np.abs(np.fft.rfft(f * QUICK_WINDOW, axis=1)) ** 2 @ BANDS.T)
    out = []
    for a in (fine, quick):
        a = np.log(a + 1e-3 * a.mean() + 1e-9)
        out.append((a - a.mean()) / a.std(ddof=1))
    return np.concatenate(out, 1).astype(np.float32)
