"""The coherent scheme read without the sender's pitch: the receiver tracks the pitch of what it
hears, then lines up its own pitch phase slot by slot. Still handed to it: the slot grid, the exact
tuning and the noise level.

    python -m nascosto.c3_wm_tx.race.blind [pilots] [m]
SPDX-License-Identifier: MIT
"""
from __future__ import annotations

from concurrent.futures import ProcessPoolExecutor
import json
import os
import sys

import numpy as np

from .. import dsp, pitch
from ..embedder import KMAX, SLOT
from ..measure import DATA, load, papr_db
from .race import Clip, Z, information, ssb

SNRS = tuple(int(v) for v in os.environ.get("SNRS", "100,6,3,0").split(","))
NA = 512                                          # pitch phase grid
ALPHA = 2 * np.pi * np.arange(NA) / NA


def send(c, rng, pilots, m, lo=300.0, hi=2700.0):
    """Phases as race.coherent, but the lowest `pilots` harmonics in band carry the reference alone."""
    target = np.full((KMAX + 1, c.n), np.nan)
    plan = {}
    for j in np.flatnonzero(c.f0):
        ks = c.ks(j, lo, hi)
        r = ref(j, m)
        data = {}
        for i, k in enumerate(ks):
            if i < pilots:
                target[k, j] = r
            else:
                b = rng.integers(0, 2, 2 if m == 4 else 1)
                data[int(k)] = b
                target[k, j] = r + (np.pi * (1 - b[0]) if m == 2 else np.angle(2 * b[0] - 1 + 1j * (2 * b[1] - 1)))
        plan[int(j)] = data
    return c.turn(target), plan


def ref(j, m):
    return np.pi / 2 * (j % 4) if m == 2 else 0.0


UNVOICED = float(os.environ.get("UNVOICED", "0.42"))
TRACKER = os.environ.get("TRACKER", "clean")


def track(y8, unvoiced):
    """Pitch per 10 ms frame, 0 unvoiced, from noisy 300-2700 Hz audio."""
    if TRACKER == "noisy":
        from .. import noisy_pitch
        t = noisy_pitch.NoisyPitchTracker(300.0, 2700.0)
        if "UNVOICED" in os.environ:
            t.unvoiced = unvoiced
    else:
        t = pitch.PitchTracker(300.0, 2700.0)
        t.unvoiced = unvoiced
    t.push(np.concatenate([y8, np.zeros(800)])); t.flush()
    return np.array([f if v else 0.0 for f, v in t.decided()])


def runs(f):
    """[(first slot, last slot + 1)] where every slot's middle is voiced and the pitch is unbroken."""
    n = int(len(f) // 3.2) - 1
    ok = []
    for j in range(n):
        q = f[int(round(j * 3.2 + 0.6)):int(round(j * 3.2 + 2.6)) + 1]
        ok.append(len(q) > 0 and q.all() and np.all(np.abs(np.diff(np.log(q))) < 0.1))
    out, a = [], None
    for j, v in enumerate(ok + [False]):
        if v and a is None:
            a = j
        if not v and a is not None:
            out.append((a, j)); a = None
    return out


LOCK: dict[int, float] = {}                       # slot -> how sure the last read() was of it


def read(y, sigma, pilots, m, unvoiced=0.42, f_given=None):
    """{slot: {k: complex soft value}} for every voiced slot heard. Soft value is z e^{-j ref} times
    its amplitude over the noise: real part for the first bit, imaginary for the second."""
    y8 = dsp.Fir(dsp.DECIMATE, 2).push(np.concatenate([y, np.zeros(8000)]))
    f = track(y8, unvoiced) if f_given is None else f_given
    t10 = np.arange(len(f)) * pitch.HOP
    pad = 1024
    yp = np.concatenate([np.zeros(pad), y8, np.zeros(pad)])
    s2 = sigma ** 2 * np.sum(dsp.WINDOW ** 2)      # noise power in one z (8 kHz, half the band folded)
    s2 = s2 * 1.0
    out = {}
    LOCK.clear()
    for a, b in runs(f):
        v = f > 0
        i0, i1 = a * dsp.SLOT8 - 256, b * dsp.SLOT8 + 256
        t = np.arange(i0, i1)
        fr = (t10 >= i0 - 80) & (t10 < i1 + 80) & v
        ft = np.interp(t, t10[fr], f[fr])
        cen = np.array([j * dsp.SLOT8 + dsp.SLOT8 // 2 for j in range(a, b)]) - i0
        seg = yp[i0 + pad:i1 + pad]
        for width, count in ((0.03, 25), (0.008, 17)):
            phi = np.concatenate([[0.0], np.cumsum(2 * np.pi * ft / dsp.FS8)])[:-1]
            df = np.linspace(-width, width, count)
            al, de, lock = align(seg, phi, ft, cen, a, df, s2, pilots, m)
            # move the track onto what the slots said: phase at every middle, smooth in between
            fc = ft[cen]
            step = np.diff(phi[cen])
            want = al[1:] - al[:-1]
            want = (want + np.pi) % (2 * np.pi) - np.pi
            slope = np.concatenate([[0], np.cumsum(want)])
            corr = np.interp(t, t[cen], al[0] + slope)
            corr = smooth_phase(t, t[cen], al[0] + slope, de * fc * 2 * np.pi / dsp.FS8)
            phi = phi + corr
            ft = np.gradient(phi) * dsp.FS8 / (2 * np.pi)
        zs = [zk(seg, phi, c, KMAX) for c in cen]
        p = np.abs(np.array(zs)) ** 2
        q = np.pad(p, ((1, 1), (0, 0)), mode="edge")
        amp = np.sqrt(np.maximum((q[:-2] + 2 * p + q[2:]) / 4 - s2, 0.1 * p))
        for i, j in enumerate(range(a, b)):
            fm = ft[cen[i]]
            ks = [k for k in range(2, KMAX) if 300 <= k * fm <= 2700]
            LOCK[j] = np.mean(lock[max(0, i - 2):i + 3])
            out[j] = {k: zs[i][k] * np.exp(-1j * ref(j, m)) * amp[i, k] / s2 for k in ks[pilots:]}
    return out


def smooth_phase(t, tc, ph, sl):
    """Cubic Hermite through (tc, ph) with slopes sl; straight outside."""
    if len(tc) == 1:
        return ph[0] + sl[0] * (t - tc[0])
    i = np.clip(np.searchsorted(tc, t) - 1, 0, len(tc) - 2)
    h = tc[i + 1] - tc[i]
    u = (t - tc[i]) / h
    y = ((1 + 2 * u) * (1 - u) ** 2 * ph[i] + u * (1 - u) ** 2 * h * sl[i]
         + u ** 2 * (3 - 2 * u) * ph[i + 1] + u ** 2 * (u - 1) * h * sl[i + 1])
    y = np.where(t < tc[0], ph[0] + sl[0] * (t - tc[0]), y)
    return np.where(t > tc[-1], ph[-1] + sl[-1] * (t - tc[-1]), y)


W = np.convolve(dsp.WINDOW, np.r_[np.ones(128) / 128], "full")   # filter and slot-middle average together
WH = len(W) // 2


def zk(seg, phi, c, kmax):
    s = slice(max(c - WH, 0), min(c - WH + len(W), len(seg)))
    w = W[s.start - (c - WH):s.stop - (c - WH)]
    return (w * seg[s]) @ np.exp(-1j * np.outer(phi[s], np.arange(kmax + 1)))


def align(seg, phi, ft, cen, j0, df, s2, pilots, m):
    """Best phase offset at each slot middle and relative pitch error, by Viterbi over the run."""
    n, D = len(cen), len(df)
    M = np.empty((n, D, NA))
    lock = np.zeros(n)                            # how far the best phase stands above a typical one
    for i, c in enumerate(cen):
        s = slice(c - WH, c - WH + len(W))
        tt = np.arange(s.start, s.stop) - c
        lo = max(0, -s.start); hi = len(W) - max(0, s.stop - len(seg))
        idx = np.arange(s.start, s.stop)[lo:hi]
        x = W[lo:hi] * seg[idx]
        ks = np.array([k for k in range(2, KMAX) if 300 <= k * ft[c] <= 2700])
        base = np.exp(-1j * np.outer(ks, phi[idx]))
        drift = 2 * np.pi * ft[c] * tt[lo:hi] / dsp.FS8
        z = np.stack([(base * np.exp(-1j * np.outer(ks, drift * d))) @ x for d in df])     # [D, K]
        z = z * np.exp(-1j * ref(j0 + i, m))
        a = np.sqrt(np.maximum(np.mean(np.abs(z) ** 2, 0) - s2, 0.05 * np.mean(np.abs(z) ** 2, 0)))
        rot = np.exp(-1j * np.outer(ks, ALPHA))
        g = np.minimum(2 * a / s2, 1e4 / np.max(a + 1e-12))
        g = np.minimum(g, 20 / (a + 1e-12))
        for d in range(D):
            u = z[d][:, None] * rot * g[:, None]
            q = logcosh(u.real) if m == 2 else logcosh(u.real / np.sqrt(2)) + logcosh(u.imag / np.sqrt(2))
            if pilots:
                q[:pilots] = u.real[:pilots]
            M[i, d] = q.sum(0)
        lock[i] = M[i].max() - np.median(M[i])
        M[i] -= M[i].max()
    # transitions: phase moves by the mean pitch error times one slot
    S = M[0].copy(); back = []
    shift = np.pi * dsp.SLOT8 / dsp.FS8 * ft[cen][:, None] * df[None, :]      # half a slot of drift
    spread = np.arange(-6, 7)
    for i in range(1, n):
        best = np.full((D, NA), -np.inf); arg = np.zeros((D, NA), int)
        for d0 in range(D):
            for d1 in range(max(0, d0 - 4), min(D, d0 + 5)):
                sh = int(round((shift[i - 1, d0] + shift[i, d1]) / (2 * np.pi) * NA))
                cand = np.roll(S[d0], sh) - 0.15 * (d0 - d1) ** 2
                w = np.max(np.stack([np.roll(cand, e) - 0.1 * e * e for e in spread]), 0)
                q = np.argmax(np.stack([np.roll(cand, e) - 0.1 * e * e for e in spread]), 0)
                up = w > best[d1]
                best[d1][up] = w[up]
                src = (np.arange(NA) - spread[q] - sh) % NA
                arg[d1][up] = d0 * NA + src[up]
        S = best + M[i]
        back.append(arg)
    s = int(S.argmax()); path = [s]
    for arg in reversed(back):
        s = int(arg.reshape(-1)[s]); path.append(s)
    path = np.array(path[::-1])
    return ALPHA[path % NA], df[path // NA], lock


def logcosh(v):
    v = np.abs(v)
    return v + np.log1p(np.exp(-2 * v)) - np.log(2)


def score(plan, got, m, flip=True):
    """Soft values against bits. flip: with no pilots a whole run may read with odd harmonics
    turned over; count it the better way round (one known bit per run would settle it)."""
    s, d, missed = [], [], 0
    rs = []
    for j in sorted(plan):
        if j not in got:
            missed += sum(len(b) for b in plan[j].values())
            continue
        for k, b in plan[j].items():
            v = got[j].get(k)
            if v is None:
                missed += len(b); continue
            for q, bit in zip((v.real, v.imag), b):
                rs.append((j, k, q, bit))
    # slots the receiver took for marked ones: their values are junk, against bits never sent
    junk = np.random.default_rng(5)
    bad = [(j, k, q, junk.integers(0, 2)) for j in got if j not in plan for k, v in got[j].items()
           for q in ((v.real, v.imag) if m == 4 else (v.real,))]
    if not rs:
        return np.zeros(0), np.zeros(0), missed, np.zeros(0)
    A = np.array(rs)
    if flip:
        js = A[:, 0]
        cut = np.flatnonzero(np.diff(js) > 1) + 1
        for g in np.split(np.arange(len(A)), cut):
            odd = A[g, 1] % 2 == 1
            t = A[g, 2] * (2 * A[g, 3] - 1)
            if t[odd].sum() < 0:
                A[g[odd], 2] *= -1
    A = np.concatenate([A, np.array(bad).reshape(-1, 4)])
    return A[:, 2], A[:, 3], missed, np.array([LOCK[j] for j in A[:, 0]])


def run(a):
    path, pilots, m = a[:3]
    told = len(a) > 3                                # hand it the sender's coarse pitch and voicing
    x = load(path); c = Clip(x)
    y, plan = send(c, np.random.default_rng(1), pilots, m)
    ys = ssb(y); res = {}
    for snr in SNRS:
        sg = np.sqrt(np.mean(ys ** 2) / 10 ** (snr / 10) * 8000 / 2400)
        r = ys + ssb(sg * np.random.default_rng(99).standard_normal(len(y)))
        got = read(r, max(sg, 1e-4), pilots, m, UNVOICED if snr < 50 else 0.42,
                   np.array(c.path.f0) if told else None)
        s, d, missed, q = score(plan, got, m, flip=pilots == 0)
        res[snr] = (s, d, missed, q, len(set(got) - set(plan)), len(got))
    return res, len(x) / 16000


def main():
    pilots, m = int(sys.argv[1]), int(sys.argv[2])
    told = tuple(sys.argv[3:4])
    with open(os.path.join(DATA, "corpus_manifest.json")) as f:
        paths = [os.path.join(DATA, c["path"]) for c in json.load(f)["clips"]]
    with ProcessPoolExecutor() as pool:
        r = list(pool.map(run, [(p, pilots, m) + told for p in paths]))
    sec = sum(q[1] for q in r)
    for snr in SNRS:
        s = np.concatenate([q[0][snr][0] for q in r]); d = np.concatenate([q[0][snr][1] for q in r])
        miss = sum(q[0][snr][2] for q in r)
        lk = np.concatenate([q[0][snr][3] for q in r])
        info = sum(information(s[h], d[h], 8) for h in np.array_split(np.argsort(lk), 4))
        print(f"{"told pitch, " if told else ""}pilots {pilots} m {m} {snr} dB: {info / sec:.0f} bit/s ({information(s, d) / sec:.0f} without its own confidence), err {100 * np.mean((s > 0) != (d > 0)):.0f}% of "
              f"{len(s) / sec:.0f} bit/s read, junk included, {100 * miss / (miss + len(s)):.0f}% missed, false slots {sum(q[0][snr][4] for q in r)} of {sum(q[0][snr][5] for q in r)}", flush=True)


if __name__ == "__main__":
    main()
