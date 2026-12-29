"""Sotto-scale speech analysis on a 10 ms grid: pitch, voicing, energy, rate-K envelope.

C6 uses it three ways: to make oracle cues from clean speech (the upper bound in the tests),
as the stand-in AnalogCue extractor on noisy SSB until C5's demodulator lands (cues.py), and for
the oracle aligner's features (align.py). Scales follow the AnalogCue reading agreed with C5:
rk_db at sim/vocoder_lab.KFREQ (20 mel points, 200..3700 Hz) from harmonic amplitudes on the
int16 scale (as sim/sinusoid.amplitudes), floor at max - 50 dB, mean removed over the 20 bands;
energy_db = 10 log10(sum A^2); frame k centred at 16 kHz sample k * 160 + 80.
SPDX-License-Identifier: MIT
"""
from __future__ import annotations

import numpy as np
from scipy.signal import resample_poly

FS8 = 8000
HOP8 = 80
K = 20


def _mel(f):
    return np.floor(2595 * np.log10(1 + f / 700) + 0.5)


# sim/vocoder_lab.py KFREQ (copied, so this module needs none of sim/'s audio dependencies)
KFREQ = 700 * (10 ** (np.linspace(_mel(200), _mel(3700), K) / 2595) - 1)
# sim/sinusoid.py's analysis frame: 320-sample buffer, 279-point Hann, 512-point FFT
N_BUF, NW, NFFT = 320, 279, 512


def _window():
    w = np.zeros(N_BUF)
    lo = N_BUF // 2 - NW // 2
    w[lo:lo + 2 * (NW // 2)] = 0.5 - 0.5 * np.cos(2 * np.pi * np.arange(2 * (NW // 2)) / (NW - 1))
    return w / np.sqrt(np.sum(w ** 2) * NFFT)


WIN = _window()


def n_harm(wo: float) -> int:
    """sim/sinusoid.n_harm: harmonics below 0.95 pi."""
    wo = np.float32(wo)
    L = int(np.floor(np.float32(np.pi) / wo))
    return L - 1 if wo * np.float32(L) >= np.float32(0.95 * np.pi) else L
F0_MIN, F0_MAX = 60.0, 400.0


def to8k(x16: np.ndarray) -> np.ndarray:
    return resample_poly(np.asarray(x16, float), 1, 2)


def to16k(x8: np.ndarray) -> np.ndarray:
    return resample_poly(np.asarray(x8, float), 2, 1)


def n_frames(n16: int) -> int:
    return -(-n16 // 160)


def spectra8(x8: np.ndarray, n: int) -> np.ndarray:
    """Complex 512-point spectra of int16-scaled 8 kHz speech, n frames on the cue grid."""
    x = np.asarray(x8, float) * 32767.0
    xp = np.concatenate([np.zeros(N_BUF), x, np.zeros(N_BUF)])
    out = np.zeros((n, NFFT), complex)
    h = N_BUF // 2
    for i in range(n):
        c = N_BUF + i * HOP8 + 40          # frame centre, 8 kHz sample i * 80 + 40
        s = xp[c - h:c + h] * WIN
        buf = np.zeros(NFFT)
        buf[:NW // 2] = s[h:h + NW // 2]
        buf[NFFT - NW // 2:] = s[h - NW // 2:h]
        out[i] = np.fft.fft(buf)
    return out


def yin_track(x8: np.ndarray, n: int, thr: float = 0.15) -> tuple[np.ndarray, np.ndarray]:
    """Cumulative-mean-normalised difference pitch (YIN) per cue frame: (f0 Hz, aperiodicity).

    40 ms windows centred on each frame; aperiodicity is the CMND minimum (0 periodic .. 1)."""
    W = 320
    tmin, tmax = int(FS8 / F0_MAX), int(FS8 / F0_MIN)
    xp = np.concatenate([np.zeros(W), np.asarray(x8, float), np.zeros(W + tmax)])
    f0 = np.zeros(n)
    ap = np.ones(n)
    for i in range(n):
        c = W + i * HOP8 + 40
        seg = xp[c - W // 2:c + W // 2 + tmax]
        if np.dot(seg[:W], seg[:W]) < 1e-9:
            continue
        a = seg[:W]
        d = np.array([np.sum((a - seg[t:t + W]) ** 2) for t in range(tmax + 1)])
        cm = np.ones_like(d)
        cs = np.cumsum(d[1:])
        cm[1:] = d[1:] * np.arange(1, tmax + 1) / np.maximum(cs, 1e-12)
        r = cm[tmin:tmax + 1]
        below = np.where(r < thr)[0]
        if len(below):
            j = below[0]
            while j + 1 < len(r) and r[j + 1] < r[j]:
                j += 1
        else:
            j = int(np.argmin(r))
        t = j + tmin
        # parabolic refinement
        if tmin < t < tmax:
            y0, y1, y2 = cm[t - 1], cm[t], cm[t + 1]
            den = y0 - 2 * y1 + y2
            dt = 0.5 * (y0 - y2) / den if abs(den) > 1e-12 else 0.0
        else:
            dt = 0.0
        f0[i] = FS8 / (t + dt)
        ap[i] = float(cm[t])
    return f0, ap


def smooth_f0(f0: np.ndarray, voiced: np.ndarray) -> np.ndarray:
    """Median-of-5 over voiced frames, octave jumps folded toward the running median."""
    out = f0.copy()
    idx = np.where(voiced)[0]
    if len(idx) == 0:
        return out
    med = np.median(f0[idx])
    for i in idx:
        r = f0[i] / med
        if r > 1.7:
            out[i] = f0[i] / 2
        elif r < 0.6:
            out[i] = f0[i] * 2
    tmp = out.copy()
    for i in idx:
        nb = [j for j in range(i - 2, i + 3) if 0 <= j < len(f0) and voiced[j]]
        tmp[i] = np.median(out[nb])
    return tmp


def harmonic_powers(P: np.ndarray, f0: float) -> tuple[np.ndarray, np.ndarray]:
    """Per-harmonic power sums (sinusoid.amplitudes' bands) and centre frequencies in Hz."""
    wo = 2 * np.pi * max(f0, 50.0) / FS8
    L = n_harm(wo)
    r = 2 * np.pi / NFFT
    m = np.arange(1, L + 1)
    a = ((m - 0.5) * wo / r + 0.5).astype(int)
    b = ((m + 0.5) * wo / r + 0.5).astype(int)
    cs = np.concatenate([[0.0], np.cumsum(P)])
    pw = cs[np.minimum(b, len(P))] - cs[np.minimum(a, len(P))]
    return pw, m * wo * FS8 / (2 * np.pi)


def rate_k(pw: np.ndarray, fh: np.ndarray) -> np.ndarray:
    a = 10 * np.log10(np.maximum(pw, 1e-16))
    a = np.maximum(a, a.max() - 50)
    return np.interp(KFREQ, fh, a)


def analyse_clean(x16: np.ndarray, voicing_thr: float = 0.25):
    """Clean speech -> dict of 10 ms tracks: f0, voiced_prob, energy_db, rk_db[n, 20], ap."""
    x8 = to8k(x16)
    n = n_frames(len(x16))
    f0, ap = yin_track(x8, n)
    Sw = spectra8(x8, n)
    P = np.abs(Sw) ** 2
    en = np.zeros(n)
    rk = np.zeros((n, K))
    frame_db = 10 * np.log10(P[:, :256].sum(1) + 1e-9)
    loud = frame_db > (np.max(frame_db) - 45)
    voiced = (ap < voicing_thr) & loud
    f0s = smooth_f0(f0, voiced)
    for i in range(n):
        pw, fh = harmonic_powers(P[i], f0s[i] if voiced[i] else 50.0)
        en[i] = 10 * np.log10(pw.sum() + 1e-9)
        r = rate_k(pw, fh)
        rk[i] = r - r.mean()
    vp = np.clip((0.45 - ap) / 0.3, 0.0, 1.0) * loud
    return {
        "f0": np.where(voiced, f0s, 0.0),
        "voiced_prob": vp,
        "energy_db": en,
        "rk_db": rk,
        "ap": ap,
        "voiced": voiced,
    }
