"""Harmonic phase demodulator: second-difference phases of odd harmonics -> soft bits.

Follows the sender side of watermark/harmonic.py (and C3's MODULATION.md once published):
per 32 ms slot on a fixed grid, odd harmonics k (k >= 3) in the data band carry
D_k = arg(z_{k+1} z_{k-1} / z_k^2) = 0 for bit 0 and pi for bit 1 (layout version 1 of
nascosto/c3_wm_tx/MODULATION.md). Harmonic k carries bit ((k - 1) / 2) mod n_bits; Mode A
(4 bits) uses 500-2600 Hz, Mode B (2 bits) 900-2000 Hz.

Receiver chain (all blind):
1. Remove df (from the tracker) from the analytic audio, so harmonic k sits at k f0.
2. Heterodyne every harmonic by k Phi(t) and low-pass at 30 Hz: z_k.
3. Per slot and odd k: r = sum over the slot core of z_{k+1} z_{k-1} conj(z_k)^2, and a
   reliability kappa from the three harmonics' SNRs (phase noise of D adds 1/(2 g) for each
   neighbour and 4/(2 g) for the centre) plus a fixed floor for errors that are not noise.
4. Slot timing: the grid offset where the soft values line up best as BPSK.
5. Filter phase bend: an SSB crystal filter adds phi''(f) f0^2 to D (its second difference
   over a triplet one pitch wide). Per frequency bin, c0 + c1 f0^2 is fitted to the squared
   phasors (squaring removes the data), c0 kept in (-pi/2, pi/2].
6. Soft value per (slot, sub-band) = sum of kappa cos(D - bend); LLR = -2 * gain * value
   (positive favours bit 1, contract convention), int8 with 1 unit = 1/16 nat.

SPDX-License-Identifier: MIT
"""
from __future__ import annotations

import numpy as np
from scipy import signal

from .tracker import HOP, SR, WIN, Track, _per_sample

SLOT = 512
DEC = 8           # phasor decimation
BANDS = {
    4: (500.0, 2600.0),
    2: (900.0, 2000.0),
}
LLR_UNITS_PER_NAT = 16.0


def _enbw_two_sided(lpf: float, sr: int = SR) -> float:
    """Noise bandwidth (Hz, two-sided) of the zero-phase 2nd-order Butterworth low-pass."""
    sos = signal.butter(2, lpf, "low", fs=sr, output="sos")
    w, h = signal.sosfreqz(sos, worN=1 << 16, fs=sr)
    return float(2 * np.trapezoid(np.abs(h) ** 4, w))


class Params:
    lpf = 30.0              # Hz, harmonic heterodyne low-pass
    core_frac = 0.25        # slot edges dropped each side (the sender's blend and the LPF)
    var_floor = 0.60        # rad^2 of D error that isn't noise (pitch mismatch, speech)
    noise_scale = 0.55      # on the triplet's noise phase variance
    gain = 1.0              # LLR = -2 * gain * soft value
    erase_nats = 0.5        # weaker bits are sent as erasures
    vgate = 0.5             # frame voicing probability a slot needs throughout
    nbins = 20              # phase-bend frequency cells over the data band
    nf0 = 6                 # phase-bend pitch cells, 70-420 Hz
    min_cell = 3            # triplets a cell needs
    bend_smooth = 0.05      # smoothness weight on the filter phase fit
    # filter phase knots: dense near the SSB band edges where group delay climbs
    bend_knots = (
        150.0,
        250.0,
        325.0,
        400.0,
        475.0,
        550.0,
        650.0,
        800.0,
        1000.0,
        1250.0,
        1500.0,
        1750.0,
        2000.0,
        2200.0,
        2350.0,
        2450.0,
        2550.0,
        2625.0,
        2700.0,
        2800.0,
        2950.0,
    )
    bend_grow = 100.0       # Hz the fit window widens per step
    # (smoothness, widening step) pairs tried; the fit that best explains the doubled
    # phases wins
    bend_tries = (
        (0.3, 100.0),
        (0.05, 100.0),
        (0.01, 100.0),
        (0.05, 200.0),
    )
    span = 256              # slot timing search +- samples (a whole slot)
    step = 32
    min_kappa = 0.0

    def __init__(self, **kw):
        for k, v in kw.items():
            if not hasattr(self, k):
                raise KeyError(k)
            setattr(self, k, v)


def sub_edges(nbits: int) -> np.ndarray:
    lo, hi = BANDS[nbits]
    return np.geomspace(lo, hi, nbits + 1)


class Demod:
    """Computes the harmonic phasors once; slots can then be read at any grid offset."""

    def __init__(self, T: Track, nbits: int = 4, p: Params | None = None):
        self.T = T
        self.p = p or Params()
        self.nbits = nbits
        self.edges = sub_edges(nbits)
        n = len(T.xa)
        self.n = n
        t = np.arange(n) / SR
        xc = T.xa * np.exp(-2j * np.pi * T.df * t)
        f0v = np.where(T.vprob > 0.5, T.f0, np.nan)
        if np.isfinite(f0v).sum() >= 2:
            ok = np.isfinite(f0v)
            tc = np.arange(len(f0v)) * HOP + HOP // 2
            f0_s = np.interp(np.arange(n), tc[ok], f0v[ok])
        else:
            f0_s = np.full(n, 120.0)
        self.f0_s = f0_s
        self.vprob_s = _per_sample(T.vprob, n)
        phi = 2 * np.pi * np.cumsum(f0_s) / SR
        hi = BANDS[4][1]
        self.kmax = int(hi / 70.0) + 2
        sos = signal.butter(2, self.p.lpf, "low", fs=SR, output="sos")
        # the phasors are low-passed at tens of Hz, so they're kept at SR / DEC
        nd = -(-n // DEC)
        Z = np.zeros((self.kmax + 2, nd), np.complex128)
        for k in range(1, self.kmax + 2):
            Z[k] = signal.sosfiltfilt(sos, xc * np.exp(-1j * k * phi))[::DEC]
        self.Z = Z
        # noise power of a phasor at frequency f: analytic white noise of variance s2 has PSD
        # 4 s2 / SR per Hz; spectrogram bin power of that noise is s2 * sum(w^2)
        wss = np.sum(np.hanning(WIN) ** 2)
        self.b2 = _enbw_two_sided(self.p.lpf)
        fr = np.arange(len(T.N)) * T.dbin
        self._nz = lambda f: np.interp(f, fr, T.N) / wss * 4.0 / SR * self.b2
        # per-sample cumulative sums for every odd k: triplet product and harmonic powers
        self._cum = {}
        for k in range(3, self.kmax + 1, 2):
            pr = Z[k + 1] * Z[k - 1] * np.conj(Z[k]) ** 2
            self._cum[k] = (np.concatenate([[0], np.cumsum(pr)]),
                            np.concatenate([[0], np.cumsum(np.abs(Z[k + 1]) ** 2)]),
                            np.concatenate([[0], np.cumsum(np.abs(Z[k]) ** 2)]),
                            np.concatenate([[0], np.cumsum(np.abs(Z[k - 1]) ** 2)]))
        self._vcum = np.concatenate([[0], np.cumsum(self.vprob_s > self.p.vgate)])

    def layout(self, offset: int = 0):
        """Slots on the grid j*SLOT + offset: (core start, core end, median f0, voiced, mean vprob)."""
        p = self.p
        ns = self.n // SLOT
        out = []
        for j in range(ns):
            a, b = j * SLOT + offset, (j + 1) * SLOT + offset
            if a < 0 or b > self.n:
                out.append((0, 0, 100.0, False, 0.0))
                continue
            c = int(SLOT * p.core_frac)
            c0, c1 = a + c, b - c
            v = (self._vcum[b] - self._vcum[a]) == (b - a)
            out.append((c0, c1, float(np.median(self.f0_s[a:b])), bool(v),
                        float(np.mean(self.vprob_s[a:b]))))
        return out

    def triplets(self, offset: int = 0):
        """Arrays over every triplet read: slot, sub-band, frequency k f0, f0, phase D, kappa."""
        p = self.p
        lay = self.layout(offset)
        rows = []
        M_per = self.b2 / SR
        lo, hi = self.edges[0], self.edges[-1]
        for j, (c0, c1, f, v, _) in enumerate(lay):
            if not v:
                continue
            M = max(1.0, (c1 - c0) * M_per)
            k = 3
            while k * f <= hi and k <= self.kmax:
                fk = k * f
                if fk >= lo:
                    sb = ((k - 1) // 2) % self.nbits
                    cp, cu, c0p, cm = self._cum[k]
                    a_, b_ = c0 // DEC, c1 // DEC
                    r = cp[b_] - cp[a_]
                    L = b_ - a_
                    gp = (cu[b_] - cu[a_]) / L / self._nz(fk + f)
                    g0 = (c0p[b_] - c0p[a_]) / L / self._nz(fk)
                    gm = (cm[b_] - cm[a_]) / L / self._nz(fk - f)
                    gp, g0, gm = (max(g - 1.0, 1e-3) for g in (gp, g0, gm))
                    var = p.noise_scale * (0.5 / gp + 2.0 / g0 + 0.5 / gm) / M + p.var_floor
                    rows.append((j, sb, fk, f, np.angle(r), 1.0 / var))
                k += 2
        if not rows:
            return len(lay), np.zeros((0, 6))
        return len(lay), np.array(rows)

    @staticmethod
    def _soft(n, nb, R, bend=None):
        S = np.zeros((n, nb), complex)
        if len(R):
            ph = R[:, 4] - (bend if bend is not None else 0.0)
            np.add.at(S, (R[:, 0].astype(int), R[:, 1].astype(int)), R[:, 5] * np.exp(1j * ph))
        return S

    def find_offset(self):
        """Blind slot timing: per (frequency, pitch) cell, how well the doubled triplet phases
        agree (a filter's bend is constant within a cell, so it doesn't cancel the sum); the
        curve over offsets is smoothed before its peak is taken, since the marks hold over
        the middle half of a slot and the peak is broad."""
        p = self.p
        offs = np.arange(-p.span, p.span, p.step)
        m = np.zeros(len(offs))
        ncell = p.nbins * p.nf0
        for i, off in enumerate(offs):
            n, R = self.triplets(int(off))
            if not len(R):
                continue
            c = self._cells(R)
            num = np.zeros(ncell, complex)
            den = np.zeros(ncell)
            np.add.at(num, c, R[:, 5] * np.exp(2j * R[:, 4]))
            np.add.at(den, c, R[:, 5])
            m[i] = np.abs(num).sum() / (den.sum() + 1e-30)
        # circular smoothing over the grid (offsets wrap modulo a slot)
        k = np.hanning(7)
        k /= k.sum()
        ms = np.convolve(np.concatenate([m[-3:], m, m[:3]]), k, "valid")
        i = int(np.argmax(ms))
        return int(offs[i]), float(ms[i])

    def _cells(self, R):
        p = self.p
        fe = np.geomspace(self.edges[0], self.edges[-1], p.nbins + 1)
        ge = np.geomspace(70.0, 420.0, p.nf0 + 1)
        fb = np.clip(np.searchsorted(fe, R[:, 2]) - 1, 0, p.nbins - 1)
        gb = np.clip(np.searchsorted(ge, R[:, 3]) - 1, 0, p.nf0 - 1)
        return gb * p.nbins + fb

    def _bend_fit(self, R, sm, grow):
        """Blind filter phase bend from a smooth filter phase phi(f).

        A filter with phase phi(f) turns D_k by phi(f + f0) - 2 phi(f) + phi(f - f0), which
        depends on the pitch as well as the frequency (an 8-pole crystal ladder in TX and RX
        reaches 200 degrees near the band edges at a 300 Hz pitch). phi is piecewise linear on
        50 Hz knots; it is fitted to the doubled triplet phases (doubling removes the data) by
        Gauss-Newton on the wrapped residuals, with a smoothness penalty on phi's second
        difference. The fit starts from phi = 0 on triplets near mid-band (where SSB filters
        are flattest; this also fixes the polarity) and widens the window outward in steps.
        Returns the bend in radians for each triplet row and a summary."""
        p = self.p
        if len(R) < 8:
            return np.zeros(len(R)), {}
        knots = np.asarray(p.bend_knots, float)
        nk = len(knots)
        f, f0, D, kap = R[:, 2], R[:, 3], R[:, 4], R[:, 5]

        def hat(q):
            q = np.clip(q, knots[0], knots[-1] - 1e-6)
            i = np.clip(np.searchsorted(knots, q, "right") - 1, 0, nk - 2)
            t = (q - knots[i]) / (knots[i + 1] - knots[i])
            return i, t

        G = np.zeros((len(R), nk))
        rows = np.arange(len(R))
        for q, c in ((f + f0, 1.0), (f, -2.0), (f - f0, 1.0)):
            i, t = hat(q)
            np.add.at(G, (rows, i), c * (1 - t))
            np.add.at(G, (rows, i + 1), c * t)
        Lr = np.zeros((nk - 2, nk))
        for i in range(nk - 2):
            # second difference of phi on the uneven knots (a change of slope = of delay)
            h0, h1 = knots[i + 1] - knots[i], knots[i + 2] - knots[i + 1]
            Lr[i, i:i + 3] = np.array([1.0 / h0, -1.0 / h0 - 1.0 / h1, 1.0 / h1]) * 100.0
        lam = sm * max(kap.sum(), 1.0) / nk
        reg = lam * Lr.T @ Lr + 1e-6 * lam * np.eye(nk)
        phi = np.zeros(nk)
        lo_hi = (f - f0, f + f0)
        for half in np.arange(350.0, 1500.0 + 1e-9, grow):
            use = (lo_hi[0] >= 1500.0 - half) & (lo_hi[1] <= 1500.0 + half)
            if use.sum() < 8:
                continue
            Gu, Du, ku = G[use], D[use], kap[use]
            for _ in range(8):
                e = np.angle(np.exp(2j * (Du - Gu @ phi))) / 2
                w = ku * np.clip(np.cos(2 * e), 0.05, None)
                A = Gu.T @ (w[:, None] * Gu) + reg
                rhs = Gu.T @ (w * e) - reg @ phi
                step = np.linalg.solve(A, rhs)
                phi = phi + step
                if np.max(np.abs(step)) < 1e-3:
                    break
        bend = G @ phi
        J = float(np.sum(kap * np.cos(2 * (D - bend))) / (kap.sum() + 1e-30))
        info = {"phi_deg": np.degrees(phi).round(0).tolist(),
                "max_abs_deg": round(float(np.degrees(np.abs(bend).max())), 1), "fit": round(J, 4)}
        return bend, info

    def phase_bend(self, R):
        """Best of the fits in Params.bend_tries by how well it explains the doubled phases."""
        best = None
        for sm, grow in self.p.bend_tries:
            b, info = self._bend_fit(R, sm, grow)
            if best is None or info.get("fit", -1) > best[1].get("fit", -1):
                info["smooth"], info["grow"] = sm, grow
                best = (b, info)
        return best

    def read(self):
        """-> (soft values [slots x nbits], real, positive = bit 0; per-slot layout; info)."""
        off, m = self.find_offset()
        n, R = self.triplets(off)
        bend, binfo = self.phase_bend(R)
        S = self._soft(n, self.nbits, R, bend)
        Rr = np.real(S)
        c = np.angle(np.sum(S ** 2, axis=0)) / 2
        info = {"offset": off, "timing_metric": float(m), "bend": binfo,
                "residual_deg": np.degrees(c).round(1).tolist(), "n_triplets": int(len(R))}
        return Rr, self.layout(off), info


def to_llr_q(soft: np.ndarray, gain: float, erase_nats: float = 0.0) -> np.ndarray:
    """Soft values (positive = bit 0) -> int8 LLRs, positive favours bit 1, 1/16 nat units.
    Bits weaker than erase_nats become erasures (0): they carry almost nothing (an LLR of
    0.5 nat is worth 0.06 bit) but count fully in a raw bit error rate."""
    L = -2.0 * gain * soft * LLR_UNITS_PER_NAT
    q = np.clip(np.round(L), -127, 127).astype(int)
    q[np.abs(q) < erase_nats * LLR_UNITS_PER_NAT] = 0
    return q
