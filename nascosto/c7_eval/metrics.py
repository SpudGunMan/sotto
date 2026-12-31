"""Objective speech and link metrics for C7. SPDX-License-Identifier: MIT

Optional packages: pystoi (STOI/ESTOI) and pesq (ITU-T P.862). Each metric returns None when its
package is missing or the signal can't be scored, so a report never fails over one metric.
"""
from __future__ import annotations

from math import gcd
from typing import Sequence

import numpy as np
from scipy.signal import resample_poly

from nascosto.contracts import FRAME_SAMPLES_16K, PhonemeEvent, WmSlotRx, WmSlotTx

# ---------------------------------------------------------------- alignment

def best_lag(ref: np.ndarray, x: np.ndarray, max_lag: int) -> int:
    """Lag L (|L| <= max_lag) that best aligns x to ref: x[n + L] ~ ref[n]."""
    ref = np.asarray(ref, np.float64)
    x = np.asarray(x, np.float64)
    n = min(len(ref), len(x))
    if n == 0 or max_lag <= 0:
        return 0
    m = 1 << int(np.ceil(np.log2(2 * n + 2 * max_lag)))
    xc = np.fft.irfft(np.fft.rfft(x[:n], m) * np.conj(np.fft.rfft(ref[:n], m)), m)
    lags = np.concatenate([np.arange(0, max_lag + 1), np.arange(-max_lag, 0)])
    vals = np.concatenate([xc[:max_lag + 1], xc[m - max_lag:]])
    return int(lags[int(np.argmax(vals))])


def envelope(x: np.ndarray, sr: int, lo_hz: float = 300.0, hi_hz: float = 3400.0,
             smooth_hz: float = 60.0) -> np.ndarray:
    """Smoothed amplitude envelope of the speech band (insensitive to SSB carrier offset)."""
    from scipy.signal import butter, sosfiltfilt

    x = np.asarray(x, np.float64)
    if len(x) < 64:
        return np.abs(x)
    hi = min(hi_hz, 0.45 * sr)
    sos = butter(4, [lo_hz, hi], btype="bandpass", fs=sr, output="sos")
    e = np.abs(sosfiltfilt(sos, x))
    sos2 = butter(2, smooth_hz, fs=sr, output="sos")
    e = sosfiltfilt(sos2, e)
    return e - np.mean(e)


def align(ref: np.ndarray, x: np.ndarray, max_lag: int,
          sr: int = 16000) -> tuple[np.ndarray, np.ndarray, int]:
    """Shift x by its best lag and trim both to a common length.

    The lag comes from the speech-band envelopes, not the waveforms, so a carrier offset (which
    decorrelates waveforms but not envelopes) can't pull it to a wrong peak.
    """
    lag = best_lag(envelope(ref, sr), envelope(x, sr), max_lag)
    ref = np.asarray(ref, np.float64)
    x = np.asarray(x, np.float64)
    if lag > 0:
        x = x[lag:]
    elif lag < 0:
        ref = ref[-lag:]
    n = min(len(ref), len(x))
    return ref[:n], x[:n], lag


def resample(x: np.ndarray, sr_in: int, sr_out: int) -> np.ndarray:
    if sr_in == sr_out:
        return np.asarray(x, np.float64)
    g = gcd(sr_in, sr_out)
    return resample_poly(np.asarray(x, np.float64), sr_out // g, sr_in // g)


# ---------------------------------------------------------------- intelligibility / quality

def stoi(ref: np.ndarray, x: np.ndarray, sr: int, extended: bool = False) -> float | None:
    try:
        from pystoi import stoi as _stoi
    except ImportError:
        return None
    n = min(len(ref), len(x))
    if n < sr // 2:
        return None
    try:
        v = float(_stoi(np.asarray(ref[:n], np.float64), np.asarray(x[:n], np.float64), sr,
                        extended=extended))
    except Exception:  # pystoi raises on all-silent input
        return None
    return v if np.isfinite(v) else None


def pesq_score(ref: np.ndarray, x: np.ndarray, sr: int, mode: str = "nb") -> float | None:
    """PESQ MOS-LQO. mode "nb" scores at 8 kHz (P.862.1), "wb" at 16 kHz (P.862.2)."""
    try:
        from pesq import pesq as _pesq
    except ImportError:
        return None
    fs = 8000 if mode == "nb" else 16000
    r = resample(ref, sr, fs)
    y = resample(x, sr, fs)
    n = min(len(r), len(y))
    if n < fs // 4:
        return None
    try:
        return float(_pesq(fs, r[:n].astype(np.float32), y[:n].astype(np.float32), mode))
    except Exception:  # NoUtterancesError and friends
        return None


def papr_db(x: np.ndarray, envelope: bool = True) -> float | None:
    """Peak-to-average power ratio in dB.

    envelope=True uses the analytic-signal envelope: what an SSB transmitter's PEP sees.
    """
    x = np.asarray(x, np.float64)
    if len(x) == 0:
        return None
    if envelope:
        from nascosto.c4_channel import analytic
        p = np.abs(analytic(x)) ** 2
    else:
        p = x ** 2
    mean = float(np.mean(p))
    if mean <= 0:
        return None
    return float(10 * np.log10(np.max(p) / mean))


# ---------------------------------------------------------------- error rates

def edit_distance(a: Sequence, b: Sequence) -> int:
    """Levenshtein distance between two token sequences."""
    a = list(a)
    b = list(b)
    prev = list(range(len(b) + 1))
    for i, ta in enumerate(a, 1):
        cur = [i] + [0] * len(b)
        for j, tb in enumerate(b, 1):
            cur[j] = min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + (ta != tb))
        prev = cur
    return prev[-1]


def token_error_rate(ref: Sequence, hyp: Sequence) -> float | None:
    ref = list(ref)
    if not ref:
        return None if list(hyp) else 0.0
    return edit_distance(ref, hyp) / len(ref)


def normalize_text(s: str) -> list[str]:
    """Lower-case words with punctuation dropped (apostrophes kept), for WER."""
    out = []
    for ch in s.lower():
        out.append(ch if (ch.isalnum() or ch == "'" or ch.isspace()) else " ")
    return "".join(out).split()


def wer(ref_text: str, hyp_text: str) -> float | None:
    return token_error_rate(normalize_text(ref_text), normalize_text(hyp_text))


def per(ref_events: Sequence[PhonemeEvent], hyp_events: Sequence[PhonemeEvent],
        skip_ids: Sequence[int] = (0, 1)) -> float | None:
    """Phoneme error rate over ph_id sequences; skip_ids (default ^ and $) are dropped."""
    skip = set(skip_ids)
    r = [e.ph_id for e in ref_events if e.ph_id not in skip]
    h = [e.ph_id for e in hyp_events if e.ph_id not in skip]
    return token_error_rate(r, h)


def slot_ber(tx: Sequence[WmSlotTx], rx: Sequence[WmSlotRx]) -> dict:
    """Raw watermark bit errors before FEC.

    Matches slots by slot_idx. Only transmitted bits count (tx n_bits > 0). A bit is erased when
    the receiver gave no slot, fewer bits, or llr == 0. Returns ber (errors / decided bits),
    erasure_rate (erased / sent) and ber_erasure_half (erasures scored as half an error).
    """
    rx_by = {s.slot_idx: s for s in rx}
    sent = decided = errors = erased = 0
    for s in tx:
        if s.n_bits == 0:
            continue
        r = rx_by.get(s.slot_idx)
        for i, b in enumerate(s.bits):
            sent += 1
            llr = r.llr[i] if (r is not None and i < r.n_bits) else 0
            if llr == 0:
                erased += 1
                continue
            decided += 1
            errors += int((llr > 0) != bool(b))
    return {
        "bits_sent": sent,
        "bits_decided": decided,
        "bit_errors": errors,
        "ber": errors / decided if decided else None,
        "erasure_rate": erased / sent if sent else None,
        "ber_erasure_half": (errors + 0.5 * erased) / sent if sent else None,
    }


def block_error_rate(blocks: Sequence, n_blocks_sent: int,
                     tx_payloads: Sequence[bytes] | None = None) -> float | None:
    """Post-FEC BLER: 1 - (good blocks / blocks sent).

    A block is good when its CRC passed and, if tx_payloads is given, its payload equals the
    payload sent under the same block_idx (a CRC pass with the wrong payload counts as an error).
    """
    if n_blocks_sent <= 0:
        return None
    good = set()
    for b in blocks:
        if not b.crc_ok:
            continue
        if tx_payloads is not None:
            if not (0 <= b.block_idx < len(tx_payloads)) or bytes(b.payload) != tx_payloads[b.block_idx]:
                continue
        good.add(b.block_idx)
    return 1.0 - min(len(good), n_blocks_sent) / n_blocks_sent


# ---------------------------------------------------------------- pitch / CFO

def yin_f0(x: np.ndarray, sr: int, hop: int = FRAME_SAMPLES_16K, fmin: float = 60.0,
           fmax: float = 400.0, threshold: float = 0.15,
           silence_db: float = 40.0) -> tuple[np.ndarray, np.ndarray]:
    """YIN pitch track (de Cheveigne & Kawahara 2002) at `hop`; returns (f0_hz, voiced).

    Frame i is centred on sample i*hop + hop/2, so frame i lines up with AnalogCue.frame_idx i.
    f0 is 0 in unvoiced frames. Frames more than silence_db below the loudest are unvoiced.
    """
    x = np.asarray(x, np.float64)
    win = int(round(sr / fmin)) * 2
    tmax = int(round(sr / fmin))
    tmin = max(2, int(sr / fmax))
    nfr = len(x) // hop
    f0 = np.zeros(nfr)
    voiced = np.zeros(nfr, bool)
    if nfr == 0:
        return f0, voiced
    pad = np.concatenate([np.zeros(win // 2), x, np.zeros(win + hop)])
    idx = np.arange(nfr)[:, None] * hop + hop // 2 + np.arange(win)[None, :]
    fr = pad[idx]
    w = win // 2
    m = 1 << int(np.ceil(np.log2(2 * win)))
    spec = np.fft.rfft(fr, m, axis=1)
    head = np.fft.rfft(fr[:, :w], m, axis=1)
    r = np.fft.irfft(spec * np.conj(head), m, axis=1)[:, :tmax + 1]  # cross term
    sq = np.cumsum(fr ** 2, axis=1)
    sq = np.concatenate([np.zeros((nfr, 1)), sq], axis=1)
    e0 = sq[:, w]
    tau = np.arange(tmax + 1)
    et = sq[:, tau + w] - sq[:, tau]
    d = e0[:, None] + et - 2 * r
    d[:, 0] = 0
    cs = np.cumsum(d[:, 1:], axis=1)
    cmnd = np.ones_like(d)
    cmnd[:, 1:] = d[:, 1:] * tau[1:][None, :] / np.maximum(cs, 1e-12)
    energy = e0 / w
    loud = energy.max() if energy.size else 0.0
    for i in range(nfr):
        if loud <= 0 or energy[i] < loud * 10 ** (-silence_db / 10):
            continue
        c = cmnd[i]
        below = np.where(c[tmin:tmax] < threshold)[0]
        if below.size == 0:
            continue
        t = tmin + below[0]
        while t + 1 < tmax and c[t + 1] < c[t]:
            t += 1
        if 1 <= t < tmax:
            a, b, cc = c[t - 1], c[t], c[t + 1]
            den = a - 2 * b + cc
            t_f = t + (0.5 * (a - cc) / den if den != 0 else 0.0)
        else:
            t_f = float(t)
        f0[i] = sr / t_f
        voiced[i] = True
    return f0, voiced


def gross_pitch_error(ref_f0: np.ndarray, est_f0: np.ndarray, tol: float = 0.2) -> float | None:
    """Fraction of frames voiced in both tracks whose estimate is off by more than tol (20%)."""
    n = min(len(ref_f0), len(est_f0))
    r = np.asarray(ref_f0[:n], float)
    e = np.asarray(est_f0[:n], float)
    both = (r > 0) & (e > 0)
    if not both.any():
        return None
    return float(np.mean(np.abs(e[both] - r[both]) / r[both] > tol))


def slot_voicing(voiced_frames: np.ndarray, slot_samples: int = 512, hop: int = FRAME_SAMPLES_16K,
                 n_slots: int | None = None, min_fraction: float = 0.5) -> list[bool]:
    """Per-slot voicing from a 10 ms frame track: voiced when >= min_fraction of its frames are."""
    v = np.asarray(voiced_frames, bool)
    if n_slots is None:
        n_slots = len(v) * hop // slot_samples
    out = []
    for s in range(n_slots):
        a = s * slot_samples // hop
        b = max(a + 1, ((s + 1) * slot_samples) // hop)
        seg = v[a:b]
        out.append(bool(seg.size and seg.mean() >= min_fraction))
    return out


def snr_at_threshold(snrs: Sequence[float], values: Sequence[float | None], threshold: float,
                     higher_is_better: bool) -> dict:
    """Lowest SNR at which a metric curve reaches threshold, by linear interpolation.

    Scans from the highest SNR down and returns the crossing nearest the low end of the region
    that meets the threshold. "bound" is "exact" for an interpolated crossing, "below_grid" when
    even the lowest SNR meets it (the true crossing is lower), and "above_grid" when no SNR does.
    """
    pts = sorted((float(s), float(v)) for s, v in zip(snrs, values) if v is not None)
    if not pts:
        return {"snr_db": None, "bound": "no_data"}

    def ok(v):
        return v >= threshold if higher_is_better else v <= threshold

    if not ok(pts[-1][1]):
        return {"snr_db": None, "bound": "above_grid"}
    i = len(pts) - 1
    while i > 0 and ok(pts[i - 1][1]):
        i -= 1
    if i == 0:
        return {"snr_db": pts[0][0], "bound": "below_grid"}
    (s0, v0), (s1, v1) = pts[i - 1], pts[i]
    frac = (threshold - v0) / (v1 - v0) if v1 != v0 else 1.0
    return {"snr_db": s0 + frac * (s1 - s0), "bound": "exact"}
