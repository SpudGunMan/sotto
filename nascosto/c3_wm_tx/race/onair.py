"""Idea 3 against layout version 1 over C4's channel: tuning error, crystal filters, fading.

    python -m nascosto.c3_wm_tx.race.onair FADING CFO [CFO ...]      e.g. none 1.5 20 80

The receiver gets the audio, the slot grid and the noise level, nothing else. It finds by itself the
tuning error, the pitch and voicing, the phase of the pitch pulse, the carrier phase and the filters'
phase bend. SPDX-License-Identifier: MIT
"""
from __future__ import annotations

from concurrent.futures import ProcessPoolExecutor
import json
import os
import sys

import numpy as np

from nascosto.c4_channel import HfSsbChannel
from nascosto.contracts import ChannelConfig

from .. import dsp, pitch
from ..embedder import KMAX, SLOT, PitchPath, PitchPhaseEmbedder
from ..layout import BITS_V2, bits_v2, carriers, harmonics_v2
from ..lift import TrebleLift
from ..measure import DATA, bits_for, load
from .blind import W, WH, logcosh, runs, smooth_phase
from .race import Clip, information

SNRS = tuple(int(v) for v in os.environ.get("SNRS", "0,3,6").split(","))
FS, SL = dsp.FS8, dsp.SLOT8
LO, HI, PILOT_LO = float(os.environ.get("LOW","300")), 2700.0, float(os.environ.get("PLOW","450"))
BINS = np.linspace(LO, HI, 13)
LEARN = int(os.environ.get("LEARN", "0"))              # rounds of learning the channel from the data
KEEP = float(os.environ.get("KEEP", "0.05"))       # how hard a bin holds on to its last phase
WINDOW_S = 2.5                                    # the channel is learned over this much either side


def ref(j, m):
    return np.pi / 2 * (j % 4) if m == 2 else 0.0


def roles(f):
    """Harmonics in the band, and which two carry no data: the lowest two clear of the filter edge."""
    ks = np.array([k for k in range(2, KMAX) if LO <= k * f <= HI])
    p = np.flatnonzero(ks * f >= PILOT_LO)[:2]
    return ks, np.isin(np.arange(len(ks)), p)


# ---- sender ----

def send(c, rng, m):
    """Absolute symbols (0..m-1) on every data harmonic; the bits of each form are read off them."""
    target = np.full((KMAX + 1, c.n), np.nan)
    plan = {}
    for j in np.flatnonzero(c.f0):
        ks, pil = roles(c.f0[j])
        s = np.where(pil, -1, rng.integers(0, m, len(ks)))
        target[ks, j] = ref(j, m) + angle(s, m)
        plan[int(j)] = dict(zip(ks.tolist(), s.tolist()))
    return c.turn(target), plan


def angle(s, m):
    return np.where(np.asarray(s) < 0, 0.0, np.pi * np.asarray(s) if m == 2 else np.pi / 4 + np.pi / 2 * np.asarray(s))


# ---- receiver, common part ----

def shift(ya, df):
    return ya * np.exp(-2j * np.pi * df * np.arange(len(ya)) / FS)


def analytic(y8):
    n = len(y8)
    s = np.fft.fft(y8)
    s[1:n // 2] *= 2
    s[n // 2 + 1:] = 0
    return np.fft.ifft(s)


def find_tuning(ya):
    """Tuning error, Hz: the shift that makes the loudest frames most periodic. The same error for
    the whole clip, so the harmonic count can't slip: the pitch moves, the tuning doesn't."""
    n = len(ya) // 80
    e = np.array([np.mean(np.abs(ya[i * 80:(i + 1) * 80]) ** 2) for i in range(n)])
    e = np.convolve(e, np.ones(4), "same")
    fr = np.sort(np.argsort(e[5:-5])[-int(0.3 * n):] + 5)[::2]
    t = pitch.PitchTracker(300.0, 2700.0)

    def score(df):
        t.buf = shift(ya, df).real
        r = [t._frame_scores(i * 80)[0].max() for i in fr]
        return np.mean(r)
    grid = np.arange(-100, 101, 10.0)
    best = grid[np.argmax([score(d) for d in grid])]
    for h in (4.0, 1.5):
        g = best + h * np.arange(-3, 4) / 1.0 * (1.0 if h > 2 else 1.0)
        best = g[np.argmax([score(d) for d in g])]
    return float(best)


def track(y8):
    if os.environ.get("TRACKER") == "noisy":
        from ..noisy_pitch import NoisyPitchTracker
        t = NoisyPitchTracker(300.0, 2700.0)
    else:
        t = pitch.PitchTracker(300.0, 2700.0)
        t.unvoiced = 0.25
    t.push(np.concatenate([y8, np.zeros(800)]))
    t.flush()
    return np.array([f if v else 0.0 for f, v in t.decided()])


class Run:
    """One unbroken stretch of voice: its audio, the receiver's pitch phase and its slots."""

    def __init__(self, a, b, f, pad):
        self.a, self.b = a, b
        self.i0, i1 = a * SL - 256, b * SL + 256
        self.t = np.arange(self.i0, i1)
        t10 = np.arange(len(f)) * pitch.HOP
        ok = (t10 >= self.i0 - 80) & (t10 < i1 + 80) & (f > 0)
        self.f = np.interp(self.t, t10[ok], f[ok])
        self.phi = np.cumsum(2 * np.pi * self.f / FS)
        self.cen = np.arange(a, b) * SL + SL // 2 - self.i0
        self.pad = pad

    def seg(self, yp):
        return yp[self.i0 + self.pad:self.i0 + self.pad + len(self.t)]

    def z(self, yp, df=np.zeros(1)):
        """Per slot: (harmonics, pilot flags, z[pitch error, harmonic])."""
        x = self.seg(yp)
        out = []
        for c in self.cen:
            s = np.arange(c - WH, c - WH + len(W))
            ok = (s >= 0) & (s < len(x))
            s = s[ok]
            ks, pil = roles(self.f[c])
            w = W[ok] * x[s] * np.exp(-1j * np.outer(ks, self.phi[s]))
            d = 2 * np.pi * self.f[c] * (s - c) / FS
            out.append((ks, pil, np.stack([np.sum(w * np.exp(-1j * np.outer(ks, d * e)), 1) for e in df])))
        return out

    def move(self, al, de):
        """Put the pitch phase where the slots said it is."""
        st = (np.diff(al) + np.pi) % (2 * np.pi) - np.pi
        ph = al[0] + np.concatenate([[0], np.cumsum(st)])
        fc = self.f[self.cen]
        self.phi = self.phi + smooth_phase(self.t, self.t[self.cen], ph, de * fc * 2 * np.pi / FS)
        self.f = np.gradient(self.phi) * FS / (2 * np.pi)


def amplitude(z, s2):
    p = np.mean(np.abs(z) ** 2, 0)
    return np.sqrt(np.maximum(p - s2, 0.05 * p)) + 1e-12


def viterbi(M, f, df, turn):
    """Best (pitch error, phase) path; the phase must move as the pitch error says."""
    n, D, NA = M.shape
    drift = np.pi * SL / FS * f[:, None] * df[None, :]
    S, back = M[0], []
    e = np.arange(-6, 7)
    pen = 0.1 * (e * 512 / NA) ** 2
    idx = (np.arange(NA)[None, :] - e[:, None]) % NA
    for i in range(1, n):
        near = S[:, idx] - pen[None, :, None]                # [D, spread, NA]
        q = near.argmax(1)
        near = near.max(1)
        best, arg = np.full((D, NA), -np.inf), np.zeros((D, NA), int)
        for d0 in range(D):
            for d1 in range(max(0, d0 - 4), min(D, d0 + 5)):
                sh = int(round((drift[i - 1, d0] + drift[i, d1]) / (2 * np.pi) * NA))
                src = (np.arange(NA) - sh) % NA
                cand = near[d0, src] - 0.15 * (d0 - d1) ** 2
                up = cand > best[d1]
                best[d1, up] = cand[up]
                arg[d1, up] = d0 * NA + idx[q[d0, src], src][up]
        S = best + M[i]
        back.append(arg)
    s = int(S.argmax())
    path = [s]
    for a in reversed(back):
        s = int(a.reshape(-1)[s])
        path.append(s)
    p = np.array(path[::-1])
    return 2 * np.pi * (p % NA) / NA, df[p // NA]


# ---- first look: the carrier phase and what is left of the tuning error ----

def metric(z, pil, s2, m, rot):
    """Log-likelihood (up to a constant) for z[pitch error, harmonic] turned by each column of
    rot[harmonic, hypothesis]."""
    a = amplitude(z, s2)
    v = (z * np.minimum(2 * a / s2, 20 / a))[:, :, None] * rot[None]
    q = logcosh(v.real) if m == 2 else logcosh(v.real / np.sqrt(2)) + logcosh(v.imag / np.sqrt(2))
    q[:, pil] = v.real[:, pil]
    return q.sum(1)


def carrier(rs, first, grid, s2, m, taus, n):
    """(tau, tuning left over in Hz, carrier phase per slot). In one slot the pulse phase, the pitch
    error and the carrier phase trade against each other; over a few seconds only a steady carrier
    fits every slot, so each slot votes over carrier phase and the votes are added up."""
    al = 2 * np.pi * np.arange(256) / 256
    nb = 16
    be = 2 * np.pi * np.arange(nb) / nb
    use = np.arange(0, len(grid), 3)
    slots = [(r.a + i, r.f[c], r, i, zs) for r, zs in zip(rs, first) for i, (c, zs) in enumerate(zip(r.cen, zs))]

    def votes(some, tau):
        out = np.empty((len(some), nb))
        for q, (j, f, _, _, (ks, pil, z)) in enumerate(some):
            rot = np.exp(-1j * (np.outer(ks, al) + bowl(ks * f, tau)[:, None] + ref(j, m)))
            for h in range(nb):
                out[q, h] = metric(z[use], pil, s2, m, rot * np.exp(-1j * be[h])).max()
        return out - out.max(1, keepdims=True)

    d = np.arange(-9, 9.01, 0.1)

    def fit(some, T):
        t = np.array([q[0] for q in some]) * SL / FS
        w = (t // WINDOW_S).astype(int)
        spec = np.fft.fft(T, axis=1)                         # shift votes by any phase, smoothly
        h = np.fft.fftfreq(nb, 1 / nb)
        tot = np.zeros(len(d)); phase = {}
        for u in np.unique(w):
            g = w == u
            r = np.exp(1j * h[None, None, :] * (2 * np.pi * d[:, None, None] * t[None, g, None]))
            cur = np.fft.ifft((spec[g][None] * r).sum(1), axis=1).real       # [d, carrier phase]
            tot += cur.max(1); phase[u] = cur
        k = int(tot.argmax())
        return tot[k], d[k], {u: be[int(c[k].argmax())] for u, c in phase.items()}

    loud = sorted(slots, key=lambda q: -np.sum(np.abs(q[4][2]) ** 2))[:60]
    tau = max(taus, key=lambda u: fit(loud, votes(loud, u))[0])
    _, left, ph = fit(slots, votes(slots, tau))
    us = sorted(ph)
    tc = np.array([(u + 0.5) * WINDOW_S * FS / SL for u in us])
    c = np.exp(1j * np.array([ph[u] for u in us]))
    j = np.arange(n)
    b = np.interp(j, tc, c.real) + 1j * np.interp(j, tc, c.imag)
    return tau, left, b / (np.abs(b) + 1e-9)


def bowl(f, tau):
    """Phase of a filter whose delay grows as the square of the distance from 1500 Hz, tau seconds
    at 1200 Hz away."""
    x = (f - 1500) / 1200
    return -2 * np.pi * tau * 1200 * x ** 3 / 3


# ---- the channel: a phase per frequency bin and slot, learned from the pilots and soft symbols ----

def learn(cells, s2, m, H, n, use_data=True):
    """cells: (slot, ks f, pilot, z with pitch phase and ref removed). H[bin, slot] -> new H."""
    acc = np.zeros((len(BINS), n), complex)
    for j, fk, pil, z, a in cells:
        h = at(H, fk, j)
        u = z * np.conj(h)
        if use_data:
            if m == 2:
                s = np.tanh(np.clip(2 * a * u.real / s2, -20, 20)) + 0j
            else:
                r = np.sqrt(2)
                s = (np.tanh(np.clip(r * a * u.real / s2, -20, 20)) + 1j * np.tanh(np.clip(r * a * u.imag / s2, -20, 20))) / r
        else:
            s = np.zeros(len(z), complex)
        s = np.where(pil, 1.0, s)
        v = z * np.conj(s) * a / s2
        x = np.clip((fk - LO) / (BINS[1] - BINS[0]), 0, len(BINS) - 1.001)
        i, w = x.astype(int), x % 1
        np.add.at(acc[:, j], i, v * (1 - w))
        np.add.at(acc[:, j], i + 1, v * w)
    r = int(WINDOW_S * FS / SL)
    k = np.hanning(2 * r + 3)[1:-1]
    acc = np.array([np.convolve(q, k, "full")[r:r + n] for q in acc])
    old = H * (np.abs(acc).mean() * KEEP + 1e-12)            # an unheard bin keeps its last phase
    new = acc + old
    return new / np.abs(new)


def at(H, fk, j):
    x = np.clip((fk - LO) / (BINS[1] - BINS[0]), 0, len(BINS) - 1.001)
    i, w = x.astype(int), x % 1
    h = H[i, j] * (1 - w) + H[i + 1, j] * w
    return h / (np.abs(h) + 1e-12)


def cells_of(rs, yp, s2, m):
    out = []
    for r in rs:
        zs = r.z(yp)
        for i, (ks, pil, z) in enumerate(zs):
            nb = [np.interp(ks, q[0], np.abs(q[2][0]) ** 2) for q in zs[max(0, i - 1):i + 2]]
            a = np.sqrt(np.maximum(np.mean(nb, 0) - s2, 0.1 * np.mean(nb, 0))) + 1e-12
            j = r.a + i
            out.append((j, ks * r.f[r.cen[i]], pil, z[0] * np.exp(-1j * ref(j, m)), a, ks))
    return out


def look(rs, yp, H, grid, s2, m):
    """Line every run's pitch phase up with the channel H."""
    al = 2 * np.pi * np.arange(512) / 512
    for r in rs:
        M = []
        for i, (ks, pil, z) in enumerate(r.z(yp, grid)):
            j = r.a + i
            h = np.conj(at(H, ks * r.f[r.cen[i]], j)) * np.exp(-1j * ref(j, m))
            M.append(metric(z, pil, s2, m, np.exp(-1j * np.outer(ks, al)) * h[:, None]))
        r.move(*viterbi(np.stack(M), r.f[r.cen], grid, None))


def read(y, sigma, m):
    """Every form's soft values: {form: {(slot, harmonic): complex}}, positive real and imaginary
    parts favouring 1."""
    y8 = dsp.Fir(dsp.DECIMATE, 2).push(np.concatenate([y, np.zeros(8000)]))
    n = len(y) // SLOT
    ya = analytic(y8)
    df = find_tuning(ya)
    f = track(shift(ya, df).real)
    s2 = sigma ** 2 / 2 * np.sum(W ** 2)
    pad = 1024
    rs = [Run(a, b, f, pad) for a, b in runs(f) if b - a >= 2 and a < n]
    for r in rs:
        r.b = min(r.b, n); r.cen = r.cen[:r.b - r.a]
    yp = np.pad(shift(ya, df).real, pad)
    grid = np.linspace(-0.03, 0.03, 25)
    first = [r.z(yp, grid) for r in rs]
    tau, left, beta = carrier(rs, first, grid, s2, m, np.arange(0, 5) * 1e-3, n)
    yp = np.pad(shift(ya, df + left).real, pad)
    H = np.exp(1j * bowl(BINS, tau))[:, None] * beta[None, :]
    look(rs, yp, H, grid, s2, m)
    cs = cells_of(rs, yp, s2, m)
    for _ in range(LEARN):
        H = learn([c[:5] for c in cs], s2, m, H, n)
    look(rs, yp, H, np.linspace(-0.008, 0.008, 9), s2, m)
    cs = cells_of(rs, yp, s2, m)
    for _ in range(LEARN):
        H = learn([c[:5] for c in cs], s2, m, H, n)

    out = {"coherent": {}, "neighbours": {}, "slots": {}}
    q45 = np.exp(1j * np.pi / 4) if m == 4 else 1.0
    last = {}
    for j, fk, pil, z, a, ks in cs:
        u = z * np.conj(at(H, fk, j))
        for i, k in enumerate(ks.tolist()):
            if not pil[i]:
                out["coherent"][j, k] = u[i] * a[i] / s2
                if i:
                    sc = 1 / (s2 * (a[i] ** 2 + a[i - 1] ** 2) + s2 ** 2) * a[i] * a[i - 1]
                    out["neighbours"][j, k] = u[i] * np.conj(u[i - 1]) * sc * (1.0 if pil[i - 1] else q45)
                if (j - 1, k) in last:
                    v, b, p = last[j - 1, k]
                    sc = 1 / (s2 * (a[i] ** 2 + b ** 2) + s2 ** 2) * a[i] * b
                    out["slots"][j, k] = u[i] * np.conj(v) * sc * (1.0 if p else q45)
        for i, k in enumerate(ks.tolist()):
            last[j, k] = (u[i], a[i], pil[i])
    return out, df + left


def bits_of(s, m):
    """Bits the soft value's real (and imaginary) part should agree with."""
    if m == 2:
        return (1 - s,)
    return (int(s in (0, 3)), int(s in (0, 1)))


def score(plan, got, form, m, rng):
    s, d, sent = [], [], 0
    for j, sy in plan.items():
        ks = list(sy)
        for i, k in enumerate(ks):
            if sy[k] < 0:
                continue
            if form == "coherent":
                v = sy[k]
            elif form == "neighbours":
                if i == 0:
                    continue
                v = (sy[k] - max(sy[ks[i - 1]], 0)) % m
            else:
                if j - 1 not in plan or k not in plan[j - 1]:
                    continue
                v = (sy[k] - max(plan[j - 1][k], 0)) % m
            sent += len(bits_of(0, m))
            if (j, k) in got:
                q = got.pop((j, k))
                for x, b in zip((q.real, q.imag), bits_of(v, m)):
                    s.append(x); d.append(b)
    for q in got.values():                                   # read where nothing was sent
        for x in (q.real, q.imag)[:len(bits_of(0, m))]:
            s.append(x); d.append(int(rng.integers(0, 2)))
    return np.array(s), np.array(d), sent


# ---- layout version 1 with the same front end ----

def read_layout1(y, sigma, n_bits=4):
    y8 = dsp.Fir(dsp.DECIMATE, 2).push(np.concatenate([y, np.zeros(8000)]))
    ya = analytic(y8)
    df = find_tuning(ya)
    y8 = shift(ya, df).real
    f = track(y8)
    n = len(y) // SLOT
    rec = []
    for a, b in runs(f):
        r = Run(a, b, f, dsp.HALF + 512)
        x = np.pad(y8, r.pad)
        for i, c in enumerate(r.cen):
            j = a + i
            if j >= n:
                break
            i0 = c - SL // 2
            seg = r.seg(x)
            if i0 < dsp.HALF:
                continue
            z = np.zeros((KMAX + 1, dsp.SLOTZ), complex)
            z[1:] = dsp.harmonics(seg[i0 - dsp.HALF:], r.phi[i0 - dsp.HALF:], np.arange(1, KMAX + 1), dsp.SLOTZ)
            fm = float(np.median(r.f[i0:i0 + SL]))
            for k, bit in carriers(fm, n_bits):
                u, am = dsp.triplet(z[k - 1], z[k], z[k + 1])
                rec.append((j, bit, k * fm, am * u))
    if not rec:
        return {}
    fk = np.array([r[2] for r in rec]); u = np.array([r[3] for r in rec])
    edges = np.geomspace(500, 2600, 7)
    b = np.clip(np.searchsorted(edges, fk) - 1, 0, 5)
    two = np.angle(np.array([np.sum(u[b == i] ** 2) + 1e-30 for i in range(6)]))
    two[2:] = np.unwrap(two[2:]); two[:3] = np.unwrap(two[:3][::-1])[::-1]
    u = u * np.exp(-0.5j * two[b])
    out = {}
    for (j, bit, _, _), v in zip(rec, u):
        out[j, bit] = out.get((j, bit), 0.0) - v.real / sigma
    return out


# ---- the test ----

def job(a):
    path, scheme, cfo, fading = a
    x = load(path)
    if os.environ.get("PRE"):
        x = TrebleLift().push(x)
    n = len(x) // SLOT
    m = {"3b": 4, "3": 2, "v2": 4}.get(scheme)
    if scheme == "v2":                                       # C3 itself, Mode H; run with LOW=600 PLOW=600
        e = PitchPhaseEmbedder(); slots = bits_for(n, BITS_V2, 1)
        y, plan = e.embed(x, slots).astype(float), None
        marked = e.marked()
        path8 = PitchPath(gate=True)
        path8.push(dsp.Fir(dsp.DECIMATE, 2).push(np.concatenate([x, np.zeros(16000)])), True)
        sent = {(j, k) for j in range(n) if marked[j] for k in harmonics_v2(path8.slot(j))[1]}
    elif m:
        y, plan = send(Clip(x), np.random.default_rng(1), m)
    else:
        e = PitchPhaseEmbedder(); slots = bits_for(n, 4, 1)
        y, plan = e.embed(x, slots).astype(float), None
        marked = e.marked()
    res = {}
    for snr in SNRS:
        ch = HfSsbChannel()
        r = ch.apply(y, ChannelConfig(snr_db=float(snr), cfo_hz=cfo, filter_preset=FILTER,
                                      fading_profile=fading, seed=7)).astype(float)
        p = ch.last_info["noise_band_power"] or 1e-9
        sigma = np.sqrt(p * 8000 / 2400)
        rng = np.random.default_rng(5)
        if scheme == "v2":
            got, df = read(r, sigma, m)
            v, b = [], []
            for (j, k), u in got["neighbours"].items():
                ok = (j, k) in sent
                v += [u.real, u.imag]
                b += [slots[j].bits[i] if ok else rng.integers(0, 2) for i in bits_v2(k)]
            res[snr, "neighbours"] = (np.array(v), np.array(b), 2 * len(sent), df)
        elif m:
            got, df = read(r, sigma, m)
            for form in got:
                res[snr, form] = score(plan, got[form], form, m, rng) + (df,)
        else:
            got = read_layout1(r, sigma)
            s = [(v, slots[j].bits[b] if marked[j] else rng.integers(0, 2)) for (j, b), v in got.items() if j < n]
            s = np.array(s).reshape(-1, 2)
            res[snr, "triplets"] = (s[:, 0], s[:, 1], 4 * sum(marked), 0.0)
    return res, len(x) / 16000


FILTER = os.environ.get("FILTER", "ssb_crystal8")


def main():
    fading, cfos = sys.argv[1], [float(v) for v in sys.argv[2:]]
    names = os.environ.get("SCHEMES", "layout1,3,3b").split(",")
    with open(os.path.join(DATA, "corpus_manifest.json")) as f:
        paths = [os.path.join(DATA, c["path"]) for c in json.load(f)["clips"]]
    with ProcessPoolExecutor() as pool:
        for cfo in cfos:
            for name in names:
                r = list(pool.map(job, [(p, name, cfo, fading) for p in paths]))
                sec = sum(q[1] for q in r)
                for form in dict.fromkeys(k[1] for k in r[0][0]):
                    out = f"{FILTER} fading {fading} cfo {cfo:g} {name:8s}{form:11s}"
                    for snr in SNRS:
                        q = [v[0][snr, form] for v in r]
                        s, d = np.concatenate([v[0] for v in q]), np.concatenate([v[1] for v in q])
                        out += f"| {snr} dB: {information(s, d) / sec:5.1f} bit/s, err {100 * np.mean((s > 0) != (d > 0)):2.0f}% "
                    if form == "coherent":
                        out += "| worst tuning miss " + " ".join(f"{max(abs(v[0][snr, form][3] - cfo) for v in r):.2f}" for snr in SNRS)
                    print(out, flush=True)


if __name__ == "__main__":
    main()
