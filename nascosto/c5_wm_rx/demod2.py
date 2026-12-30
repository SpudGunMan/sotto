"""Layout version 2 (Mode H) reader: two bits on every harmonic from 600 to 2700 Hz, each read
against the harmonic below it (nascosto/c3_wm_tx/MODULATION.md, "Layout version 2").

The sender sets harmonic k's phase psi_k against its own pitch phase Phi at the middle of each
32 ms slot: the two lowest harmonics at or above 600 Hz (k0, k0 + 1) to 0, and every harmonic
above them, up to 2700 Hz, a quarter turn times 0..3 from the one below, plus 45 degrees on the
first data harmonic. So u_k = z_k conj(z_{k-1}) stands on 0 for the reference pair and on 45, 135,
225 or 315 degrees (after the layout's 45 degree turn) for data.

What cancels and what has to be found (all blind):
- Carrier phase and the part of the tuning error left after the tracker cancel in u_k.
- The tuning error itself comes from the tracker (tracker.track), so harmonic k sits at k f0.
- The pulse phase does not cancel: if the receiver's pitch phase is off by theta, every u_k turns
  by theta. It is found per slot, with the 45 degree grid of the data and the reference pair,
  and followed from slot to slot along a run of voice (a Viterbi path whose steps follow the
  pitch error measured in each slot).
- The pitch error inside a slot: each slot is read on a small grid of pitch scales around the
  tracked pitch, and the scale that gathers the most harmonic energy is kept.
- A filter's phase bend: u_k picks up phi(k f0) - phi((k - 1) f0), about f0 times the filter's
  group delay. The constant part is a delay and goes into the pulse phase; what is left near the
  SSB band edges (a crystal filter's delay climbs there) is fitted as a smooth phi(f) from the
  decisions, then the pulse phase is found again.
- Slot timing: the grid offset (modulo 512 samples) where the slots line up best as references
  plus QPSK. The marks hold at slot middles and glide between them.

Soft bits: per data harmonic, the posterior of its four phases (von Mises, concentration from the
two harmonics' SNRs plus a floor for errors that are not noise) gives each of its two bits an LLR
in nats; contract units are 1/16 nat, positive favours 1, 0 is an erasure. Positions not sent in a
slot read 0. Harmonics k and k + 24 carry the same two bits (only below about 80 Hz); their LLRs
add.

SPDX-License-Identifier: MIT
"""
from __future__ import annotations

import numpy as np
from scipy import signal

from nascosto.c3_wm_tx.layout import BAND_V2, BITS_V2, bits_v2, harmonics_v2

from .demod import LLR_UNITS_PER_NAT, SLOT
from .tracker import HOP, SR, WIN, Track

FS = 8000                               # the reader runs on 8 kHz analytic audio
_HANN = np.hanning(321)                 # 40 ms, as C3's harmonic filter
_HANN /= _HANN.sum()
CORE = 128                              # the middle half of a slot at 8 kHz
W = np.convolve(_HANN, np.ones(CORE) / CORE, "full")
WH = len(W) // 2
_Q4 = np.pi / 4 + np.pi / 2 * np.arange(4)       # the data points: 45, 135, 225, 315 degrees
# bits of the four points (first, second): 45 -> (1, 1), 135 -> (0, 1), 225 -> (0, 0), 315 -> (1, 0)
_B1 = np.array([1, 0, 0, 1])
_B2 = np.array([1, 1, 0, 0])


class Params2:
    # the variance of u's phase, rad^2: noise from the two harmonics' SNRs, a floor for errors
    # that are not noise (glides not settled, the pitch read differently), a part that grows
    # with the harmonic number (pitch error), and the top of the SSB passband, where the
    # filter's delay climbs faster than the bend fit follows. Fitted to the most information
    # per sent bit over the corpus through C4's crystal filter, 0 to 6 dB.
    noise_scale = 1.0
    var_floor = 0.24
    k_var = 0.16            # times (k / 20)^2
    edge_var = 7.0          # times a ramp from edge_lo to edge_hi
    edge_lo = 2300.0
    edge_hi = 2700.0
    gain = 1.0              # on the LLRs
    erase_nats = 0.5        # weaker bits are sent as erasures
    vgate = 0.5             # frame voicing probability a slot needs throughout
    e_span = 0.02           # pitch scale searched per slot, +-
    e_step = 0.0025
    na = 72                 # pulse phase grid (5 degrees)
    turn_sigma = 0.45       # rad: slot-to-slot pulse phase wander beyond the measured drift
    timing_step = 32        # samples at 16 kHz
    bend_rounds = 2         # fit the filter bend, then find the pulse phase again, this often
    bend_smooth = 0.05      # smoothness weight on the filter phase fit
    bend_knots = (
        300.0,
        325.0,
        350.0,
        375.0,
        400.0,
        425.0,
        450.0,
        475.0,
        500.0,
        525.0,
        550.0,
        575.0,
        600.0,
        625.0,
        650.0,
        675.0,
        700.0,
        800.0,
        900.0,
        1000.0,
        1100.0,
        1200.0,
        1300.0,
        1400.0,
        1500.0,
        1600.0,
        1700.0,
        1800.0,
        1900.0,
        2000.0,
        2100.0,
        2200.0,
        2300.0,
        2325.0,
        2350.0,
        2375.0,
        2400.0,
        2425.0,
        2450.0,
        2475.0,
        2500.0,
        2525.0,
        2550.0,
        2575.0,
        2600.0,
        2625.0,
        2650.0,
        2675.0,
        2700.0,
        2725.0,
        2750.0,
        2775.0,
        2800.0,
        2825.0,
        2850.0,
        2875.0,
        2900.0,
        2925.0,
        2950.0,
    )
    bend_mid = 700.0        # Hz either side of 1500 fitted smoothly before the edges
    bend_final_iters = 12
    bend_prior = 0.5        # cost of a quarter turn away from the straight extrapolation
    bend_grow = 100.0      # Hz the fit window widens per step, outward from 1500 Hz

    def __init__(self, **kw):
        for k, v in kw.items():
            if not hasattr(self, k):
                raise KeyError(k)
            setattr(self, k, v)


def _logsumexp(a: np.ndarray, axis: int) -> np.ndarray:
    m = a.max(axis=axis, keepdims=True)
    return np.squeeze(m, axis) + np.log(np.sum(np.exp(a - m), axis=axis))


class Slot:
    """What one slot read gives: the layout's harmonics at the receiver's pitch, and per harmonic
    pair the phase of u, its concentration and the frequency of the upper harmonic."""
    __slots__ = ("j", "f", "refs", "data", "ks", "z", "e", "beta", "kappa", "fk", "is_ref", "kk",
                 "vp")


class Demod2:
    """Reads layout version 2 from a Track (tracker.track of the received audio)."""

    def __init__(self, T: Track, p: Params2 | None = None, sigma: float | None = None):
        self.T = T
        self.p = p or Params2()
        n = len(T.xa)
        self.n = n
        t = np.arange(n) / SR
        xc = T.xa * np.exp(-2j * np.pi * T.df * t)
        f0v = np.where(T.vprob > 0.5, T.f0, np.nan)
        tc = np.arange(len(f0v)) * HOP + HOP // 2
        ok = np.isfinite(f0v)
        f0_s = np.interp(np.arange(n), tc[ok], f0v[ok]) if ok.sum() >= 2 else np.full(n, 120.0)
        phi = 2 * np.pi * np.cumsum(f0_s) / SR
        h = signal.firwin(63, 3300.0, fs=SR)
        self.x8 = signal.fftconvolve(xc, h, "same")[::2]
        self.phi8 = phi[::2]
        self.f0_s = f0_s
        self.vprob = T.vprob
        # noise power of one z at frequency f: the real audio's noise PSD (two-sided, per Hz)
        # is N / (SR * sum(w^2)); the analytic signal carries 4 times that on positive
        # frequencies, and z sums it at FS with the weights W
        wss = np.sum(np.hanning(WIN) ** 2)
        fr = np.arange(len(T.N)) * T.dbin
        kz = 4.0 / (SR * wss) * FS * np.sum(W ** 2)
        if sigma is not None and sigma > 0:
            nz_hiss = 2.0 * (float(sigma) ** 2) * float(np.sum(W ** 2))
            self._nz = lambda f: np.minimum(np.interp(f, fr, T.N) * kz, nz_hiss * 2.0)
        else:
            self._nz = lambda f: np.interp(f, fr, T.N) * kz
        vg = T.vprob > self.p.vgate
        self._vcum = np.concatenate([[0], np.cumsum(np.repeat(vg, HOP))])
        if len(self._vcum) < n + 1:
            self._vcum = np.concatenate([self._vcum, np.full(n + 1 - len(self._vcum), self._vcum[-1])])
        self._vpc = np.concatenate([[0], np.cumsum(np.repeat(T.vprob, HOP))])
        if len(self._vpc) < n + 1:
            self._vpc = np.concatenate([self._vpc, np.full(n + 1 - len(self._vpc), self._vpc[-1])])

    # ---- slot grid ----

    def slots_at(self, offset: int):
        """(slot index, start sample, median pitch, mean voicing) for every slot on the grid
        j * SLOT + offset whose frames are all voiced; also the number of slots."""
        ns = self.n // SLOT
        out = []
        for j in range(ns):
            a, b = j * SLOT + offset, (j + 1) * SLOT + offset
            if a < 0 or b > self.n:
                continue
            if self._vcum[b] - self._vcum[a] != b - a:
                continue
            f = float(np.median(self.f0_s[a:b]))
            vp = float((self._vpc[b] - self._vpc[a]) / (b - a))
            out.append((j, a, f, vp))
        return out, ns

    # ---- reading one slot ----

    def _z(self, c8: int, ks: np.ndarray, es: np.ndarray) -> np.ndarray:
        """z[e, k] at 8 kHz sample c8 (the slot middle) for pitch scales es."""
        s = c8 - WH + np.arange(len(W))
        ok = (s >= 0) & (s < len(self.x8))
        s, w = s[ok], W[ok]
        ph = self.phi8[s]
        base = np.exp(-1j * np.outer(ks, ph)) * (w * self.x8[s])[None, :]
        if len(es) == 1 and es[0] == 0.0:
            return base.sum(1)[None, :]
        dph = ph - self.phi8[min(max(c8, 0), len(self.phi8) - 1)]
        rot = np.exp(-1j * es[:, None, None] * ks[None, :, None] * dph[None, None, :])
        return np.einsum("ekt,kt->ek", rot, base)

    def read_slot(self, j: int, a: int, f: float, vp: float, es: np.ndarray) -> Slot | None:
        refs, data = harmonics_v2(f)
        if len(refs) < 2 or not data:
            return None
        ks = np.array(refs + data)
        c8 = (a + SLOT // 2) // 2
        Z = self._z(c8, ks, es)
        if len(es) > 1:
            pw = np.sum(np.abs(Z) ** 2, 1)
            ie = int(np.argmax(pw))
        else:
            ie = 0
        z = Z[ie]
        S = Slot()
        S.j, S.f, S.refs, S.data, S.ks, S.z, S.e, S.vp = j, f, refs, data, ks, z, float(es[ie]), vp
        # pairs: index i (>= 1) of ks pairs ks[i] with ks[i - 1]
        u = z[1:] * np.conj(z[:-1])
        rot = np.where(np.arange(1, len(ks)) >= 2, np.exp(0.25j * np.pi), 1.0)
        rot[0] = 1.0
        rot[1] = 1.0                       # the first data harmonic is read against a reference
        v = u * rot
        fk = ks * f
        g = np.abs(z) ** 2 / np.maximum(self._nz(fk), 1e-30) - 1.0
        g = np.maximum(g, 1e-3)
        p = self.p
        edge = np.clip((fk[1:] - p.edge_lo) / (p.edge_hi - p.edge_lo), 0.0, 1.0)
        var = (p.noise_scale * (0.5 / g[1:] + 0.5 / g[:-1]) + p.var_floor
               + p.k_var * (ks[1:] / 20.0) ** 2 + p.edge_var * edge)
        S.beta = np.angle(v)
        S.kappa = 1.0 / var
        S.fk = fk[1:]
        S.kk = ks[1:]
        S.is_ref = np.arange(1, len(ks)) == 1
        return S

    # ---- pulse phase ----

    def _metric(self, S: Slot, bend: np.ndarray | None, alpha: np.ndarray) -> np.ndarray:
        """Log-likelihood of each pulse phase alpha for one slot (up to a constant)."""
        b = S.beta - (bend if bend is not None else 0.0)
        d = b[None, :] - alpha[:, None]                    # [NA, pairs]
        kap = S.kappa[None, :]
        ref = (kap * np.cos(d))[:, S.is_ref].sum(1)
        dd = d[:, ~S.is_ref, None] - _Q4[None, None, :]
        data = _logsumexp(kap[:, ~S.is_ref, None] * np.cos(dd), 2).sum(1)
        return ref + data

    def pulse_path(self, run: list[Slot], bends: list[np.ndarray | None]) -> np.ndarray:
        """Viterbi over the pulse phase along one run of consecutive slots."""
        na = self.p.na
        al = 2 * np.pi * np.arange(na) / na
        kt = 1.0 / self.p.turn_sigma ** 2
        M = [self._metric(S, bd, al) for S, bd in zip(run, bends)]
        score = M[0].copy()
        back = []
        for i in range(1, len(run)):
            A, B = run[i - 1], run[i]
            ca, cb = (A.j * SLOT + SLOT // 2), (B.j * SLOT + SLOT // 2)
            if B.j - A.j != 1:
                drift = 0.0
                k_use = 0.0
            else:
                fm = 0.5 * (A.f + B.f)
                half = np.pi * fm * (cb - ca) / SR             # pitch phase over half the step
                drift = A.e * half + B.e * half
                k_use = kt
            # trans[to, from] = k_use * cos(al_to - al_from - drift)
            T = k_use * np.cos(al[:, None] - al[None, :] - drift)
            tot = T + score[None, :]
            arg = tot.argmax(1)
            score = tot[np.arange(na), arg] + M[i]
            back.append(arg)
        s = int(score.argmax())
        path = [s]
        for arg in reversed(back):
            s = int(arg[s])
            path.append(s)
        return al[np.array(path[::-1])]

    # ---- filter bend ----

    def _knots(self):
        return np.asarray(self.p.bend_knots, float)

    def _hat(self, q: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
        kn = self._knots()
        q = np.clip(q, kn[0], kn[-1] - 1e-6)
        i = np.clip(np.searchsorted(kn, q, "right") - 1, 0, len(kn) - 2)
        t = (q - kn[i]) / (kn[i + 1] - kn[i])
        return i, t

    def _G(self, fk: np.ndarray, f: np.ndarray) -> np.ndarray:
        """Rows: phi(fk) - phi(fk - f) on the knots."""
        kn = self._knots()
        G = np.zeros((len(fk), len(kn)))
        rows = np.arange(len(fk))
        for q, c in ((fk, 1.0), (fk - f, -1.0)):
            i, t = self._hat(q)
            np.add.at(G, (rows, i), c * (1 - t))
            np.add.at(G, (rows, i + 1), c * t)
        return G

    def fit_bend(self, slots: list[Slot], alphas: list[float]) -> np.ndarray:
        """phi on the knots from the residual phases once the pulse phase is off: data to the
        nearest point (fourth power), references to 0."""
        rows_fk, rows_f, rows_b, rows_k, rows_r = [], [], [], [], []
        for S, a in zip(slots, alphas):
            rows_fk.append(S.fk)
            rows_f.append(np.full(len(S.fk), S.f))
            rows_b.append(S.beta - a)
            rows_k.append(S.kappa)
            rows_r.append(S.is_ref)
        kn = self._knots()
        if not rows_fk:
            return np.zeros(len(kn))
        fk, f, b, kap, isr = (np.concatenate(r) for r in (rows_fk, rows_f, rows_b, rows_k, rows_r))
        G = self._G(fk, f)
        nk = len(kn)
        Lr = np.zeros((nk - 2, nk))
        for i in range(nk - 2):
            h0, h1 = kn[i + 1] - kn[i], kn[i + 2] - kn[i + 1]
            Lr[i, i:i + 3] = np.array([1.0 / h0, -1.0 / h0 - 1.0 / h1, 1.0 / h1]) * 100.0
        lam = self.p.bend_smooth * max(kap.sum(), 1.0) / nk
        reg = lam * Lr.T @ Lr + 1e-3 * lam * np.eye(nk)
        phi = np.zeros(nk)
        lo = fk - f

        def gn(use, phi, iters=8):
            Gu, bu, ku, iu = G[use], b[use], kap[use], isr[use]
            for _ in range(iters):
                r = bu - Gu @ phi
                e = np.where(iu, np.angle(np.exp(1j * r)), np.angle(-np.exp(4j * r)) / 4)
                w = ku * np.clip(np.where(iu, np.cos(e), np.cos(4 * e)), 0.05, None)
                A = Gu.T @ (w[:, None] * Gu) + reg
                step = np.linalg.solve(A, Gu.T @ (w * e) - reg @ phi)
                phi = phi + step
                if np.max(np.abs(step)) < 1e-3:
                    break
            return phi

        # 1. the flat middle of the band, outward from 1500 Hz
        mid = self.p.bend_mid
        for half in np.arange(300.0, mid + 1e-9, self.p.bend_grow):
            use = (lo >= 1500.0 - half) & (fk <= 1500.0 + half)
            if use.sum() >= 8:
                phi = gn(use, phi)
        # 2. towards each edge knot by knot: a crystal filter's delay climbs too fast there for
        # a local fit to follow, so each new knot is searched over a whole turn first
        cand = np.linspace(-np.pi, np.pi, 73)[:-1]
        kap_c = np.minimum(kap, 20.0)

        def align(r, iu):
            return np.where(iu, np.cos(r), -np.cos(4 * r))

        for side in (+1, -1):
            order = [i for i in range(nk) if (kn[i] > 1500.0 + mid if side > 0 else kn[i] < 1500.0 - mid)]
            order = order if side > 0 else order[::-1]
            for i in order:
                prev = i - side
                pp = prev - side
                ext = phi[prev] + (phi[prev] - phi[pp]) * (kn[i] - kn[prev]) / (kn[prev] - kn[pp])
                if side > 0:
                    rows = (fk > kn[prev]) & (fk <= kn[i]) & (lo >= 1500.0 - mid)
                else:
                    rows = (lo < kn[prev]) & (lo >= kn[i]) & (fk <= 1500.0 + mid)
                if rows.sum() < 3:
                    phi[i] = ext
                    continue
                best, bv = -np.inf, ext
                for c in cand:
                    ph2 = phi.copy()
                    ph2[i] = ext + c
                    rest = [q for q in range(nk) if (q > i if side > 0 else q < i)]
                    for q in rest:
                        ph2[q] = ph2[i] + (ph2[i] - phi[prev]) * (kn[q] - kn[i]) / (kn[i] - kn[prev])
                    r = b[rows] - G[rows] @ ph2
                    v = float(np.sum(kap_c[rows] * align(r, isr[rows])))
                    # data alone repeat every quarter turn: stay near the extrapolation
                    v -= self.p.bend_prior * float(np.sum(kap_c[rows])) * (c / (np.pi / 2)) ** 2
                    if v > best:
                        best, bv = v, ext + c
                phi[i] = bv
                rest = [q for q in range(nk) if (q > i if side > 0 else q < i)]
                for q in rest:
                    phi[q] = phi[i] + (phi[i] - phi[prev]) * (kn[q] - kn[i]) / (kn[i] - kn[prev])
        # 3. everything together
        phi = gn(np.ones(len(fk), bool), phi, self.p.bend_final_iters)
        return phi

    # ---- slot timing ----

    def find_offset(self) -> tuple[int, float]:
        """Slot timing from how fast the harmonics' relative phases move. The sender holds every
        harmonic's phase at slot middles and turns it in between, so u_k = z_k conj(z_{k-1})
        moves fastest at slot edges and slowest at middles, once per slot. Folded over the slot
        grid, the phase speed is a cosine; its peak is the slot edge. Speech moves too, but not
        on a 32 ms grid."""
        dec = 4                                    # 2 kHz
        n8 = len(self.x8)
        f8 = self.f0_s[::2][:n8]
        lo, hi = BAND_V2
        kmax = int(hi / 70.0) + 1
        v8 = np.repeat(self.vprob > self.p.vgate, HOP // 2)[:n8]
        if len(v8) < n8:
            v8 = np.concatenate([v8, np.zeros(n8 - len(v8), bool)])
        prev = None
        num = np.zeros(SLOT // 2 // dec)
        den = np.zeros(SLOT // 2 // dec)
        nd = -(-n8 // dec)
        ph = (np.arange(nd) * dec * 2) % SLOT // (2 * dec)      # position in the slot, 2 kHz
        fd = f8[::dec][:nd]
        vd = v8[::dec][:nd]
        for k in range(2, kmax + 1):
            z = signal.fftconvolve(self.x8 * np.exp(-1j * k * self.phi8), _HANN, "same")[::dec]
            if prev is not None:
                inb = vd & (k * fd >= lo) & (k * fd <= hi) & ((k - 1) * fd >= lo * 0.9)
                u = z * np.conj(prev)
                a = np.abs(u)
                sp = np.abs(np.angle(u[1:] * np.conj(u[:-1])))
                w = np.sqrt(a[1:] * a[:-1]) * inb[1:] * inb[:-1]
                np.add.at(num, ph[1:], w * sp)
                np.add.at(den, ph[1:], w)
            prev = z
        m = num / np.maximum(den, 1e-30)
        pos = (np.arange(len(m)) - 0.5) * 2 * dec           # a speed sits between two samples
        c = np.sum((m - m.mean()) * np.exp(2j * np.pi * pos / SLOT))
        edge = np.angle(c) / (2 * np.pi) * SLOT                  # fastest: the slot edge
        off = int(np.round(edge)) % SLOT
        off = (off + SLOT // 2) % SLOT - SLOT // 2
        return off, float(np.abs(c) / (np.abs(m).mean() * len(m) + 1e-30))

    # ---- everything ----

    def read(self, offset: int | None = None, bend_fn=None):
        """-> (LLRs in nats [slots x 48], per slot (voiced, pitch, mean voicing), info).
        offset fixes the slot timing instead of finding it; bend_fn(f) -> radians replaces the
        fitted filter phase with a known one (both for experiments)."""
        p = self.p
        if offset is None:
            offset, tm = self.find_offset()
        else:
            tm = float("nan")
        sl, ns = self.slots_at(offset)
        es = np.arange(-p.e_span, p.e_span + 1e-9, p.e_step)
        slots = [S for S in (self.read_slot(j, a, f, vp, es) for (j, a, f, vp) in sl) if S is not None]
        runs: list[list[Slot]] = []
        for S in slots:
            if runs and S.j == runs[-1][-1].j + 1:
                runs[-1].append(S)
            else:
                runs.append([S])
        phi = None
        alphas: dict[int, float] = {}
        for rnd in range(p.bend_rounds + 1):
            if bend_fn is not None:
                bends = {S.j: bend_fn(S.fk) - bend_fn(S.fk - S.f) for S in slots}
            else:
                bends = {S.j: (self._G(S.fk, np.full(len(S.fk), S.f)) @ phi if phi is not None else None)
                         for S in slots}
            alphas = {}
            for r in runs:
                al = self.pulse_path(r, [bends[S.j] for S in r])
                alphas.update({S.j: float(a) for S, a in zip(r, al)})
            if bend_fn is not None:
                break
            if rnd < p.bend_rounds:
                phi = self.fit_bend(slots, [alphas[S.j] for S in slots])
        L = np.zeros((ns, BITS_V2))
        lay = [(False, 0.0, 0.0)] * ns
        refagree = []
        for S in slots:
            bd = bends[S.j] if bends[S.j] is not None else 0.0
            d = S.beta - bd - alphas[S.j]
            lay[S.j] = (True, S.f, S.vp)
            if S.is_ref.any():
                refagree.append((np.cos(d[S.is_ref][0]), S.kappa[S.is_ref][0]))
            for i in np.flatnonzero(~S.is_ref):
                lk = S.kappa[i] * np.cos(d[i] - _Q4)
                l1 = _logsumexp(lk[_B1 == 1], 0) - _logsumexp(lk[_B1 == 0], 0)
                l2 = _logsumexp(lk[_B2 == 1], 0) - _logsumexp(lk[_B2 == 0], 0)
                b1, b2 = bits_v2(int(S.kk[i]))
                L[S.j, b1] += l1
                L[S.j, b2] += l2
        ra = np.array(refagree) if refagree else np.zeros((0, 2))
        info = {"offset": int(offset), "timing_metric": tm, "n_slots_read": len(slots),
                "bend_phi_deg": None if phi is None else np.degrees(phi).round(1).tolist(),
                "ref_agreement": float(np.sum(ra[:, 0] * ra[:, 1]) / (ra[:, 1].sum() + 1e-9)),
                "pitch_scale_mean": float(np.mean([S.e for S in slots])) if slots else 0.0}
        self.alphas = alphas
        self.bends = bends
        self.slots = slots
        return L * p.gain, lay, info


def to_llr_q2(L: np.ndarray, erase_nats: float) -> np.ndarray:
    """LLRs in nats (positive favours 1) -> int8 contract units, 1/16 nat, 0 = erasure."""
    q = np.clip(np.round(L * LLR_UNITS_PER_NAT), -127, 127).astype(int)
    q[np.abs(q) < erase_nats * LLR_UNITS_PER_NAT] = 0
    return q


def sent_places(f0: float) -> list[int]:
    """The places of a slot's 48 that layout version 2 sends at pitch f0."""
    return sorted({i for k in harmonics_v2(f0)[1] for i in bits_v2(k)})


__all__ = [
    "BAND_V2",
    "BITS_V2",
    "Demod2",
    "Params2",
    "sent_places",
    "to_llr_q2",
]
