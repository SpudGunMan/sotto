"""C5 PhaseDemodulator: blind (f0, df) track -> soft LLR per slot + 10 ms AnalogCue frames.

SPDX-License-Identifier: MIT
"""
from __future__ import annotations

from dataclasses import replace

import numpy as np

from nascosto.contracts import HISS_LLR_PER_NAT, AnalogCue, HissSlotRx, WmSlotRx

from . import tracker as tr
from .cues import extract_cues
from .demod import DEC, SLOT, Demod, Params, to_llr_q
from .demod2 import BITS_V2, Demod2, Params2, to_llr_q2
from .hissrx import (
    HissParams,
    HissReader,
    bend_phase,
    has_hiss_lock,
    slot_snr_db,
    subtract_pilots,
    subtract_voice_harmonics,
)


class WmReceiver:
    """Implements nascosto.contracts.PhaseDemodulator and HissDemodulator.

    demodulate() keeps what it estimated in self.last (df, timing offset, phase bend, the
    track) for tests and C7; demodulate_hiss() keeps its own in self.last_hiss."""

    def __init__(self, params: Params | None = None, df_max: float = tr.DF_MAX,
                 alias_check: bool = True, alias_ratio: float = 0.6,
                 alias_margin: float = 0.02, params2: Params2 | None = None,
                 alias_margin2: float = 0.05, hiss_params: HissParams | None = None,
                 coupled_edge_var: float = 1.5, coupled_erase_nats: float = 0.0):
        self.ph = hiss_params or HissParams()
        self.last_hiss: dict = {}
        self.p = params or Params()
        self.p2 = params2 or Params2()
        self.alias_margin2 = alias_margin2
        self.alias_margin = alias_margin
        self.alias_ratio = alias_ratio
        self.df_max = df_max
        self.alias_check = alias_check
        self.coupled_edge_var = coupled_edge_var
        self.coupled_erase_nats = coupled_erase_nats
        self.last: dict = {}

    def _read(self, T, bits_per_slot):
        d = Demod(T, bits_per_slot, self.p)
        soft, lay, info = d.read()
        return d, soft, lay, info

    def demodulate(self, pcm_rx: np.ndarray, sr: int = 16000,
                   bits_per_slot: int = 4,
                   hiss_info: dict | None = None) -> tuple[list[WmSlotRx], list[AnalogCue]]:
        if sr != tr.SR:
            raise ValueError("C5 runs at 16 kHz")
        if bits_per_slot not in (2, 4, BITS_V2):
            raise ValueError(f"bits_per_slot must be 2, 4 or {BITS_V2}")
        x = np.asarray(pcm_rx, float)
        coupled = has_hiss_lock(hiss_info)
        if coupled:
            x_work = subtract_pilots(x, hiss_info)
            T = tr.track(x_work, sr, df_max=self.df_max, df_known=float(hiss_info["df"]))
        else:
            x_work = x
            T = tr.track(x, sr, df_max=self.df_max)
        if bits_per_slot == BITS_V2:
            return self._demodulate_v2(x_work, T, hiss_info=hiss_info if coupled else None)
        d, soft, lay, info = self._read(T, bits_per_slot)
        if self.alias_check and not coupled:
            T, d, soft, lay, info = self._resolve_alias(x_work, T, d, soft, lay, info, bits_per_slot)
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
        cues = extract_cues(x_work, T)
        self.last = {"track": T, "info": info, "soft": soft, "df": T.df, "layout": lay}
        return slots, cues

    def demodulate_hiss(self, pcm_rx: np.ndarray, sr: int = 16000,
                        df_hint: float | None = None) -> list[HissSlotRx]:
        """The hiss (c3_wm_tx/HISS.md), blind: slot start, pattern row, tuning and the static's level
        all come from pcm_rx. Slot j starts at sample 512 j + start, with start in [-256, 256), as
        Mode H's slots do, so a slot_idx here names the same 32 ms as in demodulate()'s WmSlotRx when
        both find the same grid. The pattern row of slot j, the sender's slot number modulo 64, is
        (self.last_hiss["pattern_row"] + j) % 64. df_hint (Hz, say Mode H's) narrows the tuning search."""
        if sr != tr.SR:
            raise ValueError("C5 runs at 16 kHz")
        x = np.asarray(pcm_rx, float)
        rd = HissReader(self.ph)
        L, start, info = rd.read(x, df_hint)
        q = np.clip(np.round(L * HISS_LLR_PER_NAT), -127, 127).astype(int)
        snr = slot_snr_db(x, start, len(q), info["sigma"])
        slots = [HissSlotRx(j, tuple(v), float(info["df"]), float(s))
                 for j, (v, s) in enumerate(zip(q.tolist(), snr))]
        self.last_hiss = dict(info, soft=L)
        self._reader, self._hiss_slots = rd, slots
        return slots

    def reread_hiss(self, sent: np.ndarray) -> list[HissSlotRx]:
        """The last recording's hiss once more, after C2 decoded some of it. sent [slots, 120]: -1 or 1 where the bit that was
        sent is known by now, 0 elsewhere. The known bits show how the channel moved far more closely than the known cells
        alone, so the others read better. Call it again when more is known."""
        guess = np.tanh(self.last_hiss["soft"] / 2)
        L = self._reader.reread(np.where(sent != 0, sent, guess))
        self.last_hiss = dict(self.last_hiss, soft=L)
        q = np.clip(np.round(L * HISS_LLR_PER_NAT), -127, 127).astype(int)
        self._hiss_slots = [replace(s, llr=tuple(v)) for s, v in zip(self._hiss_slots, q.tolist())]
        return self._hiss_slots

    def demodulate_both(self, pcm_rx: np.ndarray, sr: int = 16000,
                        df_hint: float | None = None,
                        sic: bool = True) -> tuple[list[HissSlotRx], list[WmSlotRx], list[AnalogCue]]:
        """Read the hiss first, then couple its lock (df, slot start, sigma, filter bend, and pilot
        subtraction) into Mode H demodulation so both carriers share one aligned slot grid.

        When sic=True and hiss lock succeeded, runs a fast Pass-2 voice-harmonic cancellation using
        the coupled pitch track and re-correlates hiss cells (reusing Pass 1's lock) to upgrade the
        hiss LLRs."""
        hiss_slots = self.demodulate_hiss(pcm_rx, sr, df_hint=df_hint)
        modeh_slots, cues = self.demodulate(pcm_rx, sr, bits_per_slot=BITS_V2, hiss_info=self.last_hiss)
        if sic and has_hiss_lock(self.last_hiss) and "track" in self.last:
            x = np.asarray(pcm_rx, float)
            pcm_clean = subtract_voice_harmonics(x, self.last_hiss, self.last["track"])
            if pcm_clean is not x:
                rd2 = HissReader(self.ph)
                L2, start2, info2 = rd2.read_locked(pcm_clean, self.last_hiss)
                q2 = np.clip(np.round(L2 * HISS_LLR_PER_NAT), -127, 127).astype(int)
                snr = slot_snr_db(x, start2, len(q2), info2["sigma"])
                hiss_slots = [HissSlotRx(j, tuple(v), float(info2["df"]), float(s))
                              for j, (v, s) in enumerate(zip(q2.tolist(), snr))]
                self.last_hiss = dict(info2, soft=L2, sic_applied=True)
                self._reader, self._hiss_slots = rd2, hiss_slots
        return hiss_slots, modeh_slots, cues

    def _demodulate_v2(self, x, T, hiss_info: dict | None = None):
        """Layout version 2 (Mode H): 48 places a slot, 0 where nothing was sent."""
        if hiss_info is not None:
            p2 = Params2(**{k: getattr(self.p2, k) for k in dir(self.p2)
                            if not k.startswith("_") and not callable(getattr(self.p2, k))})
            p2.edge_var = self.coupled_edge_var
            p2.erase_nats = self.coupled_erase_nats
            d = Demod2(T, p2, sigma=hiss_info.get("sigma"))
            bend_fn = (lambda f: bend_phase(f, float(hiss_info["tau"]), float(hiss_info["delay"]))) \
                if ("tau" in hiss_info and "delay" in hiss_info) else None
            L, lay, info = d.read(offset=int(hiss_info["start"]), bend_fn=bend_fn)
            info["hiss_coupled"] = True
            erase_nats = p2.erase_nats
        else:
            d = Demod2(T, self.p2)
            L, lay, info = d.read()
            if self.alias_check:
                T, d, L, lay, info = self._resolve_alias_v2(x, T, d, L, lay, info)
            erase_nats = self.p2.erase_nats
        llr = to_llr_q2(L, erase_nats)
        snr_fr = T.snr_fr
        slots = []
        for j, (v, f, vp) in enumerate(lay):
            a = j * SLOT + info["offset"]
            fr = slice(max(a, 0) // tr.HOP, max(a + SLOT, 0) // tr.HOP)
            snr = float(np.mean(snr_fr[fr])) if len(snr_fr[fr]) else -30.0
            vq = int(np.clip(round(vp * 255), 0, 255))
            if v:
                slots.append(WmSlotRx(j, vq, BITS_V2, tuple(int(q) for q in llr[j]), float(f),
                                      float(T.df), snr))
            else:
                slots.append(WmSlotRx(j, vq, 0, (), 0.0, float(T.df), snr))
        cues = extract_cues(x, T, lift=True)
        self.last = {"track": T, "info": info, "soft": L, "df": T.df, "layout": lay, "demod": d}
        return slots, cues

    def _resolve_alias_v2(self, x, T, d, L, lay, info):
        """A tuning error read one pitch off counts harmonics one off: the references then land
        on the wrong pair and stop agreeing with the data's pulse phase. Try df +- median pitch
        when the comb found it nearly as likely, and keep the count whose references agree."""
        v = T.vprob > 0.5
        if v.sum() < 10:
            return T, d, L, lay, info
        fmed = float(np.median(T.f0[v]))
        best = (info["ref_agreement"], T, d, L, lay, info)
        base = info["ref_agreement"]
        for s in (-1, 1):
            df2 = T.df + s * fmed
            if abs(df2) > self.df_max:
                continue
            if T.dscore is not None:
                sc = np.interp(df2, T.dfs, T.dscore)
                lo = np.median(T.dscore)
                if (sc - lo) < self.alias_ratio * (T.dscore.max() - lo):
                    continue
            T2 = tr.track(x, tr.SR, df_init=df2)
            d2 = Demod2(T2, self.p2)
            L2, lay2, info2 = d2.read()
            if info2["ref_agreement"] > best[0] + self.alias_margin2:
                best = (info2["ref_agreement"], T2, d2, L2, lay2, info2)
        best[5]["alias_ref_agreement"] = round(float(best[0]), 3)
        best[5]["alias_base"] = round(float(base), 3)
        return best[1:]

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
