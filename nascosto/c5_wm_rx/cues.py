"""10 ms AnalogCue frames on sotto's own scales, from noisy SSB audio.

Scales (agreed with C6):
- f0_hz: true pitch with the tuning error removed, 0.0 when unvoiced.
- df_hz: the global tuning error the tracker found.
- rk_db[20]: sotto's rate-K envelope, sampled at sim/vocoder_lab.KFREQ (20 mel points,
  200-3700 Hz), dB of harmonic amplitudes A on sotto's int16 scale (A = a / 2 for a sinusoid
  of amplitude a in x * 32767, as sim/sinusoid.amplitudes gives), floored at max - 50 dB like
  vocoder_lab.to_rate_k, mean removed across the 20 points. A is the harmonic-band energy
  (k f0 +- f0/2, shifted by df) of the 64 ms spectrum with the noise floor subtracted.
- rk_snr_db[20]: per point SNR of that estimate; points outside 300-2700 Hz read -20 dB (the
  SSB filter took them; their rk_db is held from the nearest point inside).
- energy_db: 10 log10(sum A^2) over the harmonics inside 300-2700 Hz after noise subtraction
  (what sotto's frame_energy_db would read on the band-limited speech).
- snr_db: broadband SNR in 300-2700 Hz.
Frame k is centred at sample k*160 + 80.

SPDX-License-Identifier: MIT
"""
from __future__ import annotations

import numpy as np

from nascosto.contracts import N_RK_BANDS, AnalogCue

from . import tracker as tr

K = N_RK_BANDS
# sim/vocoder_lab.KFREQ, reproduced so C5 needs no codec import
_MEL = lambda f: np.floor(2595 * np.log10(1 + f / 700) + 0.5)  # noqa: E731
KFREQ = 700 * (10 ** (np.linspace(_MEL(200), _MEL(3700), K) / 2595) - 1)
OUT_SNR_DB = -20.0
UNVOICED_F0 = 100.0


def _band_sums(row: np.ndarray, centres: np.ndarray, half: float, dbin: float) -> np.ndarray:
    c = np.concatenate([[0.0], np.cumsum(row)])
    lo = np.clip(np.round((centres - half) / dbin).astype(int), 0, len(row))
    hi = np.clip(np.round((centres + half) / dbin).astype(int), 0, len(row))
    return c[hi] - c[lo]


def extract_cues(x: np.ndarray, T, lift: bool = False) -> list[AnalogCue]:
    """lift=True (Mode H): the sender lifted the treble before marking (c3_wm_tx.lift); take
    it off rk_db so the envelope is the voice's own colour."""
    P, N, dbin = T.P, T.N, T.dbin
    wss = np.sum(np.hanning(tr.WIN) ** 2)
    scale = 32767.0 ** 2 / (tr.NFFT * wss)          # band power -> A^2 on sotto's scale
    lo, hi = tr.BAND
    inb_k = (KFREQ >= lo) & (KFREQ <= hi)
    first_in, last_in = np.argmax(inb_k), len(KFREQ) - 1 - np.argmax(inb_k[::-1])
    if lift:
        from nascosto.c3_wm_tx.lift import gain_db
    else:
        gain_db = None
    out = []
    for i in range(P.shape[0]):
        vp = float(np.clip(T.vprob[i], 0.0, 1.0))
        voiced = vp > 0.5
        f0 = float(T.f0[i]) if voiced else UNVOICED_F0
        L = int(4000.0 / f0)
        fk = np.arange(1, L + 1) * f0
        cen = fk + T.df
        ps = _band_sums(P[i], cen, f0 / 2, dbin)
        ns = _band_sums(N, cen, f0 / 2, dbin)
        a2 = np.maximum(ps - ns, 1e-3 * ns + 1e-30) * scale
        snr_h = 10 * np.log10(np.maximum(ps - ns, 1e-30) / (ns + 1e-30))
        inb = (fk >= lo) & (fk <= hi)
        if inb.sum() >= 2:
            adb = 10 * np.log10(a2[inb])
            if gain_db is not None:
                adb = adb - gain_db(fk[inb])
            adb = np.maximum(adb, adb.max() - 50.0)
            rk = np.interp(KFREQ, fk[inb], adb)
            rs = np.interp(KFREQ, fk[inb], snr_h[inb])
            rk[:first_in] = rk[first_in]
            rk[last_in + 1:] = rk[last_in]
            rs[~inb_k] = OUT_SNR_DB
            rs = np.clip(rs, -30.0, 60.0)
            en = 10 * np.log10(np.sum(a2[inb]) + 1e-9)
        else:
            rk = np.zeros(K)
            rs = np.full(K, OUT_SNR_DB)
            en = 0.0
        rk = rk - rk.mean()
        out.append(AnalogCue(
            frame_idx=i,
            f0_hz=float(T.f0[i]) if voiced else 0.0,
            df_hz=float(T.df),
            voiced_prob=vp,
            energy_db=float(en),
            snr_db=float(T.snr_fr[i]),
            rk_db=tuple(float(v) for v in rk),
            rk_snr_db=tuple(float(v) for v in rs),
        ))
    return out
