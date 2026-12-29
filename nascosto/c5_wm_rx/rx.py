"""C5 PhaseDemodulator: blind (f0, df) track -> soft LLR per slot + 10 ms AnalogCue frames.

SPDX-License-Identifier: MIT
"""
from __future__ import annotations

import numpy as np

from nascosto.contracts import AnalogCue, WmSlotRx

from . import tracker as tr
from .cues import extract_cues
from .demod import DEC, SLOT, Demod, Params, to_llr_q


class WmReceiver:
    """Implements nascosto.contracts.PhaseDemodulator.

    demodulate() keeps what it estimated in self.last (df, timing offset, phase bend, the
    track) for tests and C7."""

    def __init__(self, params: Params | None = None, df_max: float = tr.DF_MAX,
                 alias_check: bool = True, alias_ratio: float = 0.6,
                 alias_margin: float = 0.02):
        self.p = params or Params()
        self.alias_margin = alias_margin
        self.alias_ratio = alias_ratio
        self.df_max = df_max
        self.alias_check = alias_check
        self.last: dict = {}

    def _read(self, T, bits_per_slot):
        d = Demod(T, bits_per_slot, self.p)
        soft, lay, info = d.read()
        return d, soft, lay, info

    def demodulate(self, pcm_rx: np.ndarray, sr: int = 16000,
                   bits_per_slot: int = 4) -> tuple[list[WmSlotRx], list[AnalogCue]]:
        if sr != tr.SR:
            raise ValueError("C5 runs at 16 kHz")
        if bits_per_slot not in (2, 4):
            raise ValueError("bits_per_slot must be 2 or 4")
        x = np.asarray(pcm_rx, float)
        T = tr.track(x, sr, df_max=self.df_max)
        d, soft, lay, info = self._read(T, bits_per_slot)
        if self.alias_check:
            T, d, soft, lay, info = self._resolve_alias(x, T, d, soft, lay, info, bits_per_slot)
        llr = to_llr_q(soft, self.p.gain, self.p.erase_nats)
        snr_fr = T.snr_fr
        slots = []
        for j, (c0, c1, f, v, vp) in enumerate(lay):
            a = j * SLOT
            fr = slice(a // tr.HOP, (a + SLOT) // tr.HOP)
            snr = float(np.mean(snr_fr[fr])) if len(snr_fr[fr]) else -30.0
            vq = int(np.clip(round(vp * 255), 0, 255))
            if v:
                ll = tuple(int(q) for q in llr[j])
                slots.append(WmSlotRx(j, vq, bits_per_slot, ll, float(f), float(T.df), snr))
            else:
                slots.append(WmSlotRx(j, vq, 0, (), 0.0, float(T.df), snr))
        cues = extract_cues(x, T)
        self.last = {"track": T, "info": info, "soft": soft, "df": T.df, "layout": lay}
        return slots, cues

    def _resolve_alias(self, x, T, d, soft, lay, info, nbits):
        """(f, df) and (f, df -+ f) give the same partials with k off by one. Only odd k carry
        marks, so the reading whose triplets line up as BPSK on odd k (and not on even k) is
        the right count. Try df +- median pitch when they're inside the search range."""
        v = T.vprob > 0.5
        if v.sum() < 10:
            return T, d, soft, lay, info
        fmed = float(np.median(T.f0[v]))
        base = _odd_even_contrast(d)
        best = (base, T, d, soft, lay, info)
        for s in (-1, 1):
            df2 = T.df + s * fmed
            if abs(df2) > self.df_max:
                continue
            if T.dscore is not None:
                # only when the comb itself found the other count nearly as likely
                sc = np.interp(df2, T.dfs, T.dscore)
                lo = np.median(T.dscore)
                if (sc - lo) < self.alias_ratio * (T.dscore.max() - lo):
                    continue
            T2 = tr.track(x, tr.SR, df_init=df2)
            d2, soft2, lay2, info2 = self._read(T2, nbits)
            c = _odd_even_contrast(d2)
            if c > best[0] + self.alias_margin:
                best = (c, T2, d2, soft2, lay2, info2)
        best[5]["alias_contrast"] = round(float(best[0]), 3)
        best[5]["alias_base"] = round(float(base), 3)
        return best[1:]


def _odd_even_contrast(d: Demod) -> float:
    """Mean BPSK alignment |sum kappa e^{2jD}| / sum kappa over odd-k triplets minus the same
    for even-k triplets, taken per phase-bend bin so the filter's bend doesn't cancel it."""
    off, _ = d.find_offset()
    out = []
    for parity in (1, 0):
        lay = d.layout(off)
        num = np.zeros(d.p.nbins, complex)
        den = np.zeros(d.p.nbins)
        edges = np.geomspace(d.edges[0], d.edges[-1], d.p.nbins + 1)
        for (c0, c1, f, v, _) in lay:
            if not v:
                continue
            k = 3 if parity else 4
            while k * f <= d.edges[-1] and k + 1 <= d.kmax:
                fk = k * f
                if fk >= d.edges[0]:
                    a_, b_ = c0 // DEC, c1 // DEC
                    zp, z0, zm = d.Z[k + 1, a_:b_], d.Z[k, a_:b_], d.Z[k - 1, a_:b_]
                    r = np.sum(zp * zm * np.conj(z0) ** 2)
                    bi = min(int(np.searchsorted(edges, fk)) - 1, d.p.nbins - 1)
                    w = 1.0
                    num[max(bi, 0)] += w * np.exp(2j * np.angle(r))
                    den[max(bi, 0)] += w
                k += 2
        out.append(np.abs(num).sum() / (den.sum() + 1e-9))
    return float(out[0] - out[1])
