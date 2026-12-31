"""Denoised analog SSB: a decision-directed Wiener filter on the received audio (the high-SNR end
of C6's blend). Stationary noise from low-percentile STFT power, as cues.noise_psd.
SPDX-License-Identifier: MIT
"""
from __future__ import annotations

import numpy as np
from scipy.signal import istft, stft

NPERSEG = 512
HOP = 128


def wiener(x16: np.ndarray, alpha: float = 0.98, gmin_db: float = -18.0):
    """(denoised audio, per-bin gains [F, T], noise PSD [F], STFT frequencies)."""
    f, t, X = stft(x16, fs=16000, nperseg=NPERSEG, noverlap=NPERSEG - HOP, boundary="even")
    P = np.abs(X) ** 2
    q = np.percentile(P, 10, axis=1)
    N = np.maximum(q / -np.log(0.9), 1e-14)
    gmin = 10 ** (gmin_db / 20)
    G = np.zeros_like(P)
    prev = np.zeros(P.shape[0])
    for i in range(P.shape[1]):
        post = P[:, i] / N
        prio = alpha * prev / N + (1 - alpha) * np.maximum(post - 1, 0)
        g = np.maximum(prio / (1 + prio), gmin)
        G[:, i] = g
        prev = (g ** 2) * P[:, i]
    _, y = istft(X * G, fs=16000, nperseg=NPERSEG, noverlap=NPERSEG - HOP, boundary=True)
    y = np.r_[y, np.zeros(max(0, len(x16) - len(y)))][:len(x16)]
    return y.astype(np.float32), G, N, f
