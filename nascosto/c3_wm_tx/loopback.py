"""A minimal reader for C3's own loopback test. It knows the slot grid and assumes no tuning error,
so it is not a receiver: C5 is. SPDX-License-Identifier: MIT"""
from __future__ import annotations

import numpy as np

from nascosto.contracts import WM_SLOT_SAMPLES_16K, WmSlotRx

from . import dsp
from .embedder import KMAX, PitchPath
from .layout import BITS_V2, bits_v2, carriers, harmonics_v2, soft_v2

_TH = 2 * np.pi * np.arange(1024) / 1024


def _read_v2(f0: float, z: np.ndarray) -> list[tuple[int, float, float]]:
    """(bit, soft value, weight) from one slot's harmonics. The pulse phase is the one that puts the
    references on 0 and the data on the 45 degree points."""
    refs, data = harmonics_v2(f0)
    ks = np.array(refs + data)
    r = np.exp(-1j * np.outer(_TH, ks)) * z[ks]
    q = r[:, 2:]
    fit = r[:, :2].real.sum(1) + (np.abs(q.real) + np.abs(q.imag)).sum(1) / np.sqrt(2)
    out = []
    for k, u in soft_v2(ks.tolist(), r[int(fit.argmax())], refs).items():
        a = np.sqrt(np.abs(u)) + 1e-12
        out += [(b, v / a, a / np.sqrt(2)) for b, v in zip(bits_v2(k), (u.real, u.imag))]
    return out


def read(pcm: np.ndarray, n_bits: int, path: PitchPath | None = None, raw: bool = False) -> list:
    """One WmSlotRx per whole slot of marked 16 kHz audio, from its own pitch track of what it
    hears (or the pitch path it is given). n_bits is 0, an erasure, where it hears no steady pitch.
    raw=True returns the soft values as they are, an array per slot, in place of WmSlotRx."""
    x = np.concatenate([np.asarray(pcm, float), np.zeros(16000)])
    x8 = dsp.Fir(dsp.DECIMATE, 2).push(x)
    if path is None:
        path = PitchPath(gate=False)
        path.push(x8, True)
    f = np.concatenate([np.full(dsp.HALF, path.f[0]), path.f])
    phi = np.concatenate([[0.0], np.cumsum(2 * np.pi * f / dsp.FS8)])
    x8 = np.concatenate([np.zeros(dsp.HALF), x8])
    ks = np.arange(1, KMAX + 1)
    out = []
    for j in range(len(pcm) // WM_SLOT_SAMPLES_16K):
        f0 = path.slot(j)
        if not f0:
            out.append(np.zeros(0) if raw else WmSlotRx(j, 0, 0, (), 0.0, 0.0, 0.0))
            continue
        i = j * dsp.SLOT8
        z = np.zeros((KMAX + 1, dsp.SLOTZ), complex)
        z[1:] = dsp.harmonics(x8[i:], phi[i:], ks, dsp.SLOTZ)
        s, w = np.zeros(n_bits), np.full(n_bits, 1e-12)
        for i, v, a in _read_v2(f0, z @ dsp.CORE / dsp.CORE.sum()) if n_bits == BITS_V2 else ():
            s[i] += v
            w[i] += a
        for k, b in carriers(f0, n_bits) if n_bits != BITS_V2 else ():
            r, a = dsp.triplet(z[k - 1], z[k], z[k + 1])
            s[b] -= a * r.real                    # positive favours bit 1
            w[b] += a
        if raw:
            out.append(s)
            continue
        llr = np.round(127 * np.clip(s / w, -1, 1)).astype(int)
        llr[(llr == 0) & (s > 0)], llr[(llr == 0) & (s < 0)] = 1, -1
        out.append(WmSlotRx(j, 255, n_bits, tuple(int(v) for v in llr), f0, 0.0, 100.0))
    return out
