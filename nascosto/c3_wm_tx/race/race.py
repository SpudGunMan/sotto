"""Race of ways to trade voice quality for hidden bits. An experiment, not the C3 embedder: whole
clips at once, and a receiver that is handed the sender's pitch, slot grid and tuning.

    python -m nascosto.c3_wm_tx.race.race NAME [NAME ...]     one line per scheme
SPDX-License-Identifier: MIT
"""
from __future__ import annotations

from concurrent.futures import ProcessPoolExecutor
import json
import os
import sys

import numpy as np

from .. import dsp
from ..embedder import KMAX, SLOT, PitchPath
from ..measure import DATA, load, papr_db

SNRS = (100, 6, 3, 0)
Z = dsp.SLOTZ
BAND = dsp.lowpass(2700.0, 16000, 160) - dsp.lowpass(300.0, 16000, 160)
TONES = np.arange(10, 87)                        # 312 .. 2688 Hz, 31.25 Hz apart (one slot)


def ssb(x):
    return np.convolve(x, BAND, "same")


class Clip:
    """The sender's analysis of a clip: pitch phase, harmonics, and what each slot is."""

    def __init__(self, x):
        self.x, self.n = x, len(x) // SLOT
        x8 = self.to8(x)
        self.path = PitchPath(gate=True)
        self.path.push(x8, True)
        f = np.concatenate([np.full(dsp.HALF, self.path.f[0]), self.path.f])
        self.phi = np.concatenate([[0.0], np.cumsum(2 * np.pi * f / dsp.FS8)])
        self.f0 = np.array([self.path.slot(j) for j in range(self.n)])
        self.z = self.harmonics(x)
        # slots where neither pitch track hears a voice at all: pauses and unvoiced sounds
        p = PitchPath(gate=False); p.push(x8, True)
        q = np.array(p.f0) > 0
        full = PitchPath(gate=False); full.voice = dsp.Fir(np.eye(1, 161, 80)[0]); full.push(x8, True)
        q |= np.array(full.f0)[:len(q)] > 0
        self.quiet = np.array([not q[int(j * 3.2):int(j * 3.2 + 3.2) + 2].any() for j in range(self.n)])

    @staticmethod
    def to8(x):
        return dsp.Fir(dsp.DECIMATE, 2).push(np.concatenate([x, np.zeros(8000)]))

    def harmonics(self, y):
        """z[k, m] for the whole clip, 1 kHz, against the sender's pitch phase."""
        x8 = np.concatenate([np.zeros(dsp.HALF), self.to8(y)])
        return np.concatenate([np.zeros((1, self.n * Z + 1)),
                               dsp.harmonics(x8, self.phi, np.arange(1, KMAX + 1), self.n * Z + 1)])

    def turn(self, target, gain=None):
        """x with harmonic k turned to stand at angle target[k, j] (nan: as spoken) in slot j."""
        now = np.angle(self.mid(self.z))
        want = target - now
        th = np.zeros((KMAX + 1, self.n + 2))                # slot middles, one spare at each end
        for j in range(self.n):
            w = np.where(np.isnan(want[:, j]), 0.0, want[:, j])
            th[:, j + 1] = w + 2 * np.pi * np.round((th[:, j] - w) / (2 * np.pi))
        th[:, -1] = 2 * np.pi * np.round(th[:, -2] / (2 * np.pi))
        m = np.arange(self.n * SLOT) / SLOT + 0.5            # in slots, from the spare's middle
        i, t = m.astype(int), m % 1
        t = t - np.sin(2 * np.pi * t) / (2 * np.pi)
        u = np.arange(self.n * SLOT) / 16
        a, b = u.astype(int), u % 1
        p8 = self.phi[dsp.HALF:dsp.HALF + self.n * dsp.SLOT8 + 1]
        ph = np.interp(np.arange(self.n * SLOT) / 2, np.arange(len(p8)), p8)
        y = self.x.copy()
        for k in np.flatnonzero((th % (2 * np.pi) != 0).any(1)):
            zk = self.z[k, a] * (1 - b) + self.z[k, a + 1] * b
            ang = th[k, i] + (th[k, i + 1] - th[k, i]) * t
            y[:len(ph)] += 2 * np.real(zk * (np.exp(1j * ang) - 1) * np.exp(1j * k * ph))
        return y

    def mid(self, z):
        """The harmonics over the middle of each slot: [k, j]."""
        return np.einsum("kjm,m->kj", z[:, :-1].reshape(KMAX + 1, self.n, Z), dsp.CORE) / dsp.CORE.sum()

    def ks(self, j, lo, hi):
        k = np.arange(2, KMAX)
        return k[(k * self.f0[j] >= lo) & (k * self.f0[j] <= hi)] if self.f0[j] else k[:0]


# ---- schemes: each gives marked audio and a reader: reader(y) -> (soft values, bits) ----

def triplets(c, rng, lo=500.0, hi=2600.0, bits=4):
    """What C3 does (layout version 1 with lo 500, hi 2600, bits 4). bits=0: a bit per carrier."""
    target = np.full((KMAX + 1, c.n), np.nan)
    now = np.angle(c.mid(c.z))
    plan = []
    for j in np.flatnonzero(c.f0):
        ks = [k for k in c.ks(j, lo, hi) if k % 2 and k > 2]
        z = c.z[:, j * Z:(j + 1) * Z]
        data = rng.integers(0, 2, bits or len(ks))
        for i, k in enumerate(ks):
            b = ((k - 1) // 2) % bits if bits else i
            r, _ = dsp.triplet(z[k - 1], z[k], z[k + 1])
            a = np.angle(r * (1 - 2 * data[b])) / 2
            old = target[k, j - 1] - now[k, j - 1] if j else np.nan
            old = 0.0 if np.isnan(old) else old
            target[k, j] = now[k, j] + a + np.pi * np.round((old - a) / np.pi)
        plan.append((j, ks, data))
    y = _turn_exact(c, target, now)

    def reader(r, sigma):
        z = c.harmonics(r)
        s, d = [], []
        for j, ks, data in plan:
            v = np.zeros(len(data))
            for i, k in enumerate(ks):
                t = z[k - 1:k + 2, j * Z:(j + 1) * Z]
                q, a = dsp.triplet(*t)
                v[((k - 1) // 2) % bits if bits else i] -= a * q.real
            s.append(v / sigma), d.append(data)
        return np.concatenate(s), np.concatenate(d)
    return y, reader


def _turn_exact(c, target, now):
    return c.turn(target)


def coherent(c, rng, lo=300.0, hi=2700.0, m=2, spin=True):
    """Every harmonic lo..hi set to a known phase plus data: m=2 one bit, m=4 two bits per slot.
    spin turns the reference 90 degrees each slot, so with m=2 no slot moves more than 90."""
    target = np.full((KMAX + 1, c.n), np.nan)
    ref = np.zeros(c.n)
    plan = []
    for j in np.flatnonzero(c.f0):
        ks = c.ks(j, lo, hi)
        ref[j] = np.pi / 2 * (j % 4) if spin and m == 2 else 0.0
        if m == 2:
            data = rng.integers(0, 2, (len(ks), 1))
            target[ks, j] = ref[j] + np.pi * (1 - data[:, 0])
        else:
            data = rng.integers(0, 2, (len(ks), 2))
            target[ks, j] = np.angle((2 * data[:, 0] - 1) + 1j * (2 * data[:, 1] - 1))
        plan.append((j, ks, data))
    y = c.turn(target)

    def reader(r, sigma):
        z = c.mid(c.harmonics(r))
        p = np.abs(z) ** 2                                   # amplitude from this slot and its neighbours
        p = (np.pad(p, ((0, 0), (1, 1)))[:, :-2] + 2 * p + np.pad(p, ((0, 0), (1, 1)))[:, 2:]) / 4
        a = np.sqrt(np.maximum(p - (0.09 * sigma) ** 2, 0.1 * p))
        s, d = [], []
        for j, ks, data in plan:
            v = z[ks, j] * np.exp(-1j * ref[j]) * a[ks, j] / sigma ** 2
            s.append(v.real if m == 2 else np.stack([v.real, v.imag], 1).ravel()), d.append(data.ravel())
        return np.concatenate(s), np.concatenate(d)
    return y, reader


def gaps(c, rng, level_db=-15.0, base=None):
    """A quiet multitone signal in the slots with no voice at all. level_db: its average power over
    the whole clip against the voice's, both in 300-2700 Hz."""
    y, inner = base if base else (c.x.copy(), None)
    slots = np.flatnonzero(c.quiet)
    data = rng.integers(0, 2, (len(slots), len(TONES), 2))
    t = np.arange(SLOT)
    basis = np.exp(2j * np.pi * TONES[:, None] * t / SLOT)
    g = np.zeros(len(y))
    for i, j in enumerate(slots):
        s = (2 * data[i] - 1) @ np.array([1, 1j])
        g[j * SLOT:(j + 1) * SLOT] = np.real(s @ basis)
    g *= np.sqrt(np.mean(ssb(c.x) ** 2) * 10 ** (level_db / 10) / max(np.mean(g ** 2), 1e-20))

    def reader(r, sigma):
        v = np.stack([r[j * SLOT:(j + 1) * SLOT] @ np.conj(basis).T for j in slots])
        s, d = np.stack([v.real, v.imag], -1).ravel() / sigma / 30, data.ravel()
        out = [(s, d)]
        if inner:
            q = inner(r, sigma)
            out = (q if isinstance(q, list) else [q]) + out
        return out
    return y + g, reader


def processed(x):
    """What an SSB speech processor does: treble lifted 6 dB an octave from 700 to 2600 Hz, the
    envelope clipped 6 dB down and filtered again. Same average power in and out."""
    n = len(x)
    f = np.fft.rfftfreq(n, 1 / 16000)
    lift = np.sqrt((1 + (f / 700) ** 2) / (1 + (f / 2600) ** 2))
    y = ssb(np.fft.irfft(np.fft.rfft(x) * lift, n))
    spec = np.fft.fft(y); spec[1:n // 2] *= 2; spec[n // 2 + 1:] = 0
    env = np.abs(np.fft.ifft(spec))
    y = ssb(y * np.minimum(1, np.max(env) / 2 / np.maximum(env, 1e-9)))
    return y * np.std(x) / np.std(y)


SCHEMES = {
    "layout1": lambda c, r: triplets(c, r),
    "layout1_2bit": lambda c, r: triplets(c, r, bits=2),
    "layout1_each": lambda c, r: triplets(c, r, bits=0),
    "wide300": lambda c, r: triplets(c, r, lo=300.0),
    "wide300_each": lambda c, r: triplets(c, r, lo=300.0, bits=0),
    "coh2": lambda c, r: coherent(c, r),
    "coh2_500": lambda c, r: coherent(c, r, lo=500.0, hi=2600.0),
    "coh2_nospin": lambda c, r: coherent(c, r, spin=False),
    "coh4": lambda c, r: coherent(c, r, m=4),
    "gap15": lambda c, r: gaps(c, r, -15.0),
    "gap20": lambda c, r: gaps(c, r, -20.0),
    "coh2_gap20": lambda c, r: gaps(c, r, -20.0, coherent(c, r)),
    "coh4_gap20": lambda c, r: gaps(c, r, -20.0, coherent(c, r, m=4)),
    "coh4_gap25": lambda c, r: gaps(c, r, -25.0, coherent(c, r, m=4)),
    "gap25": lambda c, r: gaps(c, r, -25.0),
}


def information(s, d, bins=16):
    """Bits a perfect code could carry over these soft values (positive favours 1)."""
    if len(s) < 200:
        return 0.0
    total = 0.0
    for h in np.array_split(np.argsort(np.abs(s)), bins):
        e = np.mean((s[h] > 0) != (d[h] > 0))
        p = np.clip(e, 1e-4, 1 - 1e-4)
        total += len(h) * (1 + p * np.log2(p) + (1 - p) * np.log2(1 - p)) - 1 / (2 * np.log(2))
    return max(total, 0.0)


def run(a):
    name, path = a
    x = load(path)
    if name.startswith("proc_"):                             # marks and plain voice both processed
        x = processed(x)
    c = Clip(x)
    y, reader = SCHEMES[name.removeprefix("proc_")](c, np.random.default_rng(1))
    from pesq import pesq
    from pystoi import stoi
    q = dict(pesq=4.549 - pesq(16000, x.astype("f4"), y.astype("f4"), "nb"), stoi=1 - stoi(x, y, 16000),
             papr=papr_db(y) - papr_db(x), peak=papr_db(ssb(x)) - papr_db(ssb(load(path))), sec=len(x) / 16000, quiet=c.quiet.mean(), voiced=(c.f0 > 0).mean())
    ys = ssb(y)
    got = {}
    for snr in SNRS:
        sigma = np.sqrt(np.mean(ys ** 2) / 10 ** (snr / 10) * 8000 / 2400)
        r = reader(ys + ssb(sigma * np.random.default_rng(99).standard_normal(len(y))), sigma)
        got[snr] = r if isinstance(r, list) else [r]
    return q, got


def summary(name, res):
    q = {k: np.mean([r[0][k] for r in res]) for k in res[0][0]}
    sec = sum(r[0]["sec"] for r in res)
    out = f"{name:14s} PESQ drop {q['pesq']:.2f} (worst {max(r[0]['pesq'] for r in res):.2f}) STOI drop {q['stoi']:.3f} PAPR {q['papr']:+.1f} proc PAPR {q['peak']:+.1f} |"
    for snr in SNRS:
        rate, err = [], []
        for part in range(len(res[0][1][snr])):
            s = np.concatenate([r[1][snr][part][0] for r in res]); d = np.concatenate([r[1][snr][part][1] for r in res])
            rate.append(information(s, d) / sec); err.append(np.mean((s > 0) != (d > 0)))
        out += f" {snr}dB: {sum(rate):.0f}" + (f" ({'+'.join(f'{v:.0f}' for v in rate)})" if len(rate) > 1 else "") + f" err {'/'.join(f'{100*e:.0f}' for e in err)}% |"
    return out + f" voiced {q['voiced']:.2f} quiet {q['quiet']:.2f}"


def main():
    with open(os.path.join(DATA, "corpus_manifest.json")) as f:
        paths = [os.path.join(DATA, c["path"]) for c in json.load(f)["clips"]]
    names = sys.argv[1:] or list(SCHEMES)
    with ProcessPoolExecutor() as pool:
        res = list(pool.map(run, [(n, p) for n in names for p in paths]))
    for i, n in enumerate(names):
        print(summary(n, res[i * len(paths):(i + 1) * len(paths)]), flush=True)


if __name__ == "__main__":
    main()
