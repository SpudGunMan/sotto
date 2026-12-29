"""Reference sender for C5's own tests: layout version 1 of nascosto/c3_wm_tx/MODULATION.md.

This is test scaffolding, not C3. It marks a clip the way MODULATION.md says the audio looks
(slot grid from sample 0, D_k = 0 / 180 degrees on odd k, bit index ((k-1)/2) mod n_bits,
rotation the short way round from the previous slot, 24 ms glide, marks only where the
full-band and 300-2700 Hz pitch tracks agree within 5%), with C5's own pitch tracker on the
clean audio standing in for C3's. When C3 lands, the tests can swap it in.

SPDX-License-Identifier: MIT
"""
from __future__ import annotations

import numpy as np
from scipy import signal

from nascosto.contracts import WmSlotTx

from . import tracker as tr
from .demod import BANDS, SLOT

GLIDE = 384      # samples (24 ms) Hann blend between slot angles
LPF = 30.0


def tx_track(x: np.ndarray):
    """Per-sample pitch to mark against (the 300-2700 Hz track) and per-slot markable flags."""
    n = len(x)
    full = tr.track(x, df_known=0.0)
    sos = signal.butter(6, [300, 2700], "bandpass", fs=tr.SR, output="sos")
    bp = tr.track(signal.sosfiltfilt(sos, x), df_known=0.0)
    vf = (full.vprob > 0.5) & (bp.vprob > 0.5)
    agree = vf & (np.abs(np.log(bp.f0 / full.f0)) < 0.05)
    tc = np.arange(len(agree)) * tr.HOP + tr.HOP // 2
    ok = agree
    f0_s = np.interp(np.arange(n), tc[ok], bp.f0[ok]) if ok.sum() >= 2 else np.full(n, 120.0)
    v_s = np.interp(np.arange(n), tc, agree.astype(float)) > 0.5
    ns = n // SLOT
    markable = np.array([v_s[j * SLOT:(j + 1) * SLOT].all() for j in range(ns)])
    return f0_s, markable, bp


def random_slots(markable: np.ndarray, n_bits: int, seed: int = 0) -> list[WmSlotTx]:
    rng = np.random.default_rng(seed)
    out = []
    for j, m in enumerate(markable):
        if m:
            out.append(WmSlotTx(j, True, n_bits, tuple(int(b) for b in rng.integers(0, 2, n_bits))))
        else:
            out.append(WmSlotTx(j, False, 0, ()))
    return out


def embed(x: np.ndarray, slots, f0_s: np.ndarray, markable: np.ndarray | None = None):
    """Mark x (16 kHz) with WmSlotTx slots against per-sample pitch f0_s.
    Returns (marked audio, per-slot flag: at least one carrier set)."""
    x = np.asarray(x, float)
    n = len(x)
    xa = signal.hilbert(x)
    phi = 2 * np.pi * np.cumsum(f0_s) / tr.SR
    kmax = int(BANDS[4][1] / 70.0) + 2
    sos = signal.butter(2, LPF, "low", fs=tr.SR, output="sos")
    Z = np.zeros((kmax + 2, n), complex)
    for k in range(1, kmax + 2):
        Z[k] = signal.sosfiltfilt(sos, xa * np.exp(-1j * k * phi))
    ns = n // SLOT
    delta = np.zeros((kmax + 2, ns))
    prev = np.zeros(kmax + 2)
    used = np.zeros(ns, bool)
    by_idx = {s.slot_idx: s for s in slots}
    for j in range(ns):
        s = by_idx.get(j)
        a, b = j * SLOT, (j + 1) * SLOT
        if (s is None or not s.voiced or s.n_bits == 0
                or (markable is not None and not markable[j])):
            prev[:] = 0.0
            continue
        lo, hi = BANDS[s.n_bits]
        f = float(np.median(f0_s[a:b]))
        c0, c1 = a + SLOT // 4, b - SLOT // 4
        k = 3
        cur = np.zeros(kmax + 2)
        while k * f <= hi and k <= kmax:
            if k * f >= lo:
                bit = s.bits[((k - 1) // 2) % s.n_bits]
                r = np.sum(Z[k + 1, c0:c1] * Z[k - 1, c0:c1] * np.conj(Z[k, c0:c1]) ** 2)
                d = np.angle(r) - np.pi * bit
                dl = np.angle(np.exp(1j * d)) / 2          # turning z_k by dl lowers D by 2 dl
                # short way round from the previous slot's angle (dl and dl + pi give the same D)
                cands = dl + np.pi * np.array([-2, -1, 0, 1, 2])
                cur[k] = cands[np.argmin(np.abs(cands - prev[k]))]
                used[j] = True
            k += 2
        delta[:, j] = cur
        prev = cur
    w = np.hanning(GLIDE + 2)[1:-1]
    w /= w.sum()
    y = x.copy()
    for k in range(3, kmax + 1, 2):
        if not delta[k].any():
            continue
        dk = np.repeat(delta[k], SLOT)
        dk = np.concatenate([dk, np.zeros(n - len(dk))])
        dk = np.convolve(dk, w, "same")
        y += np.real(Z[k] * (np.exp(1j * dk) - 1) * np.exp(1j * k * phi))
    return y, used
