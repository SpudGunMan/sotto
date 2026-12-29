"""Stand-in AnalogCue extractor for noisy SSB audio (until C5's PhaseDemodulator lands).

Same frozen AnalogCue format and scales as C5 (see analysis.py): per 10 ms frame the harmonic
powers of the received spectrum, minus a stationary noise estimate, give energy_db, rk_db and
rk_snr_db; bands outside the SSB passband read rk_snr_db = -20 with rk_db held from the nearest
in-band point, as C5 does.

Pitch and voicing are NOT estimated blindly here: C5 owns the blind (f0, df) tracker. The stand-in
takes a pitch track from the caller, normally the clean-speech analysis with C5's gate-level errors
added (degrade_pitch: 10% gross pitch errors, voicing flips), so C6 is tested at the cue quality
C5 is specified to deliver.
SPDX-License-Identifier: MIT
"""
from __future__ import annotations

import numpy as np

from nascosto.contracts import N_RK_BANDS, AnalogCue

from . import analysis as A

PASS_LO, PASS_HI = 300.0, 2700.0
OOB_SNR_DB = -20.0


def noise_psd(P: np.ndarray, pct: float = 10.0) -> np.ndarray:
    """Stationary noise power per bin from the pct-th percentile over frames (exponential stats)."""
    q = np.percentile(P, pct, axis=0)
    mean = q / -np.log(1 - pct / 100.0)
    k = np.ones(9) / 9
    return np.convolve(np.pad(mean, 4, mode="edge"), k, mode="valid")


def degrade_pitch(f0: np.ndarray, vp: np.ndarray, gpe: float = 0.10, flip: float = 0.05,
                  jitter: float = 0.01, seed: int = 0) -> tuple[np.ndarray, np.ndarray]:
    """Clean pitch track -> one with C5-gate errors: gpe of voiced frames off by an octave or a
    fifth (in runs of 2-6 frames), flip of frames' voicing inverted, 1% frequency jitter."""
    rng = np.random.default_rng(seed)
    f0 = f0.copy()
    vp = vp.copy()
    n = len(f0)
    voiced = np.where(f0 > 0)[0]
    target = int(gpe * len(voiced))
    hit = 0
    while hit < target and len(voiced):
        i = int(rng.choice(voiced))
        run = int(rng.integers(2, 7))
        fac = float(rng.choice([0.5, 2.0, 1.5, 2.0 / 3.0]))
        for j in range(i, min(n, i + run)):
            if f0[j] > 0:
                f0[j] *= fac
                hit += 1
    f0 = np.where(f0 > 0, f0 * (1 + jitter * rng.standard_normal(n)), 0.0)
    fl = rng.random(n) < flip
    med = np.median(f0[f0 > 0]) if np.any(f0 > 0) else 120.0
    for j in np.where(fl)[0]:
        if f0[j] > 0:
            f0[j], vp[j] = 0.0, 0.1
        else:
            f0[j], vp[j] = med, 0.6
    return f0, vp


def extract(pcm_rx: np.ndarray, f0: np.ndarray, voiced_prob: np.ndarray, df_hz: float = 0.0,
            smooth: int = 3) -> list[AnalogCue]:
    """Noisy 16 kHz SSB audio + a pitch track on the cue grid -> AnalogCue frames.

    smooth: frames of time smoothing (Hann) on the power spectra before noise subtraction."""
    n = A.n_frames(len(pcm_rx))
    f0 = np.resize(np.asarray(f0, float), n) if len(f0) != n else np.asarray(f0, float)
    voiced_prob = np.resize(np.asarray(voiced_prob, float), n) if len(voiced_prob) != n else np.asarray(voiced_prob, float)
    x8 = A.to8k(pcm_rx)
    P = np.abs(A.spectra8(x8, n)) ** 2
    N = noise_psd(P)
    if smooth > 1:
        k = np.hanning(smooth + 2)[1:-1]
        k /= k.sum()
        P = np.apply_along_axis(lambda c: np.convolve(np.pad(c, (smooth // 2, smooth - 1 - smooth // 2), mode='edge'), k, mode='valid'), 0, P)
    inband = (A.KFREQ >= PASS_LO) & (A.KFREQ <= PASS_HI)
    ib = np.where(inband)[0]
    cues = []
    for i in range(n):
        fq = f0[i] if f0[i] > 0 else 50.0
        ps, fh = A.harmonic_powers(P[i], fq)
        pn, _ = A.harmonic_powers(N, fq)
        hin = (fh >= PASS_LO) & (fh <= PASS_HI)
        s = np.maximum(ps - pn, 0.03 * pn)
        snr_h = 10 * np.log10(s / np.maximum(pn, 1e-12))
        s_in = s[hin].sum() if hin.any() else 1e-9
        n_in = pn[hin].sum() if hin.any() else 1e-9
        en = 10 * np.log10(s_in + 1e-9)
        if hin.sum() >= 2:
            r = A.rate_k(s[hin], fh[hin])
            rs = np.interp(A.KFREQ, fh[hin], snr_h[hin])
        else:
            r = np.zeros(N_RK_BANDS)
            rs = np.full(N_RK_BANDS, OOB_SNR_DB)
        r[: ib[0]] = r[ib[0]]
        r[ib[-1] + 1:] = r[ib[-1]]
        rs[~inband] = OOB_SNR_DB
        r = r - r.mean()
        cues.append(AnalogCue(
            frame_idx=i,
            f0_hz=float(f0[i]),
            df_hz=float(df_hz),
            voiced_prob=float(np.clip(voiced_prob[i], 0.0, 1.0)),
            energy_db=float(en),
            snr_db=float(10 * np.log10(s_in / n_in)),
            rk_db=tuple(float(v) for v in r),
            rk_snr_db=tuple(float(v) for v in rs),
        ))
    return cues


def oracle(x16: np.ndarray) -> list[AnalogCue]:
    """Clean-speech cues (upper bound): full-band rk, high SNR everywhere."""
    a = A.analyse_clean(x16)
    return [AnalogCue(frame_idx=i, f0_hz=float(a["f0"][i]), df_hz=0.0, voiced_prob=float(a["voiced_prob"][i]),
                      energy_db=float(a["energy_db"][i]), snr_db=60.0,
                      rk_db=tuple(float(v) for v in a["rk_db"][i]), rk_snr_db=tuple([60.0] * N_RK_BANDS))
            for i in range(len(a["f0"]))]
