"""Pull request 226's modulation (dqpsk_split) read blind over C4's channel, on the same bench as
onair.py. 226 has no reader of its own, so this one is ours: each harmonic against itself a slot
ago, lined up with the unmarked harmonics from 300 Hz to the split.
    python -m nascosto.c3_wm_tx.race.pr226 FADING CFO        SPDX-License-Identifier: MIT"""
from __future__ import annotations
from concurrent.futures import ProcessPoolExecutor
import json, os, sys
import numpy as np
from nascosto.c4_channel import HfSsbChannel
from nascosto.contracts import ChannelConfig
from .. import dsp
from ..embedder import SLOT
from ..measure import DATA, load
from .onair import FILTER, FS, SL, SNRS, Run, W, amplitude, analytic, find_tuning, shift, track
from .blind import logcosh, runs
from .race import Clip, information
from .tremolo import theirs_plan

LOWW = float(os.environ.get("LOWW", "1"))      # say of the unmarked harmonics in the pitch fit
SPLIT = float(os.environ.get("SPLIT", "600"))


def read(y, sigma, told=None):
    y8 = dsp.Fir(dsp.DECIMATE, 2).push(np.concatenate([y, np.zeros(8000)]))
    n = len(y) // SLOT
    ya = analytic(y8); df = find_tuning(ya) if told is None else told
    yb = shift(ya, df).real; f = track(yb); yp = np.pad(yb, 1024)
    s2 = sigma ** 2 / 2 * np.sum(W ** 2)
    rs = [Run(a, min(b, n), f, 1024) for a, b in runs(f) if min(b, n) - a >= 2]
    T = SL / FS
    beta = None
    for reach, step in ((1.0, 0.01), (0.15, 0.003), (0.05, 0.002)):
        da = np.arange(-reach, reach + step / 2, step)
        pairs = []
        for r in rs:
            zs = r.z(yp); fc = r.f[r.cen]
            for i in range(1, len(zs)):
                (k0, _, z0), (k1, _, z1) = zs[i - 1], zs[i]
                ks, i0, i1 = np.intersect1d(k0, k1, return_indices=True)
                a, b = amplitude(z0[:, i0], s2), amplitude(z1[:, i1], s2)
                p = z1[0, i1] * np.conj(z0[0, i0]) * np.minimum(2 * a * b / (s2 * (a ** 2 + b ** 2) + s2 ** 2), 20 / (a * b))
                pairs.append((r, i, ks, p, ks * fc[i] < SPLIT))
        bs = np.zeros(1) if told is not None else np.arange(-1.6, 1.6, 0.05) if beta is None else beta + np.arange(-0.2, 0.21, 0.02)
        L = np.empty((len(pairs), len(bs), len(da)))
        for q, (r, i, ks, p, low) in enumerate(pairs):
            R = p[:, None] * np.exp(-1j * np.outer(ks, da))
            for h, be in enumerate(bs):
                v = R * np.exp(-1j * be)
                x, w = v.real / np.sqrt(2), v.imag / np.sqrt(2)
                L[q, h] = np.where(low[:, None], LOWW * v.real, logcosh(x) + logcosh(w)).sum(0)
        h = int(L.max(2).sum(0).argmax()); beta = bs[h]
        # pitch error is smooth: Viterbi over each run
        pen = 0.5 * (np.subtract.outer(da, da) / 0.15) ** 2
        for r in rs:
            idx = [q for q, x in enumerate(pairs) if x[0] is r]
            S = L[idx[0], h].copy(); back = []
            for q in idx[1:]:
                c = S[None, :] - pen; bp = c.argmax(1); S = c.max(1) + L[q, h]; back.append(bp)
            s = int(S.argmax()); path = [s]
            for bp in reversed(back):
                s = int(bp[s]); path.append(s)
            e = da[np.array(path[::-1])]
            ph = np.concatenate([[0], np.cumsum(e)])
            corr = np.interp(r.t, r.t[r.cen], ph)
            r.phi = r.phi + corr; r.f = np.gradient(r.phi) * FS / 2 / np.pi
    out = {}
    for r in rs:
        zs = r.z(yp)
        for i in range(1, len(zs)):
            (k0, _, z0), (k1, _, z1) = zs[i - 1], zs[i]
            ks, i0, i1 = np.intersect1d(k0, k1, return_indices=True)
            a, b = amplitude(z0[:, i0], s2), amplitude(z1[:, i1], s2)
            v = z1[0, i1] * np.conj(z0[0, i0]) * np.exp(-1j * beta) / (s2 * (a ** 2 + b ** 2) + s2 ** 2) * a * b
            for k, x in zip(ks.tolist(), v):
                if k * r.f[r.cen[i]] >= SPLIT:
                    out[r.a + i, k] = x
    return out, df + beta / (2 * np.pi * T)


def job(a):
    path, cfo, fading = a
    x = load(path)
    if os.environ.get("PRE"):
        from .render_examples import dx_preemph
        x = dx_preemph(x)
    y, plan = theirs_plan(Clip(x), np.random.default_rng(1), SPLIT)
    res = {}
    for snr in SNRS:
        ch = HfSsbChannel()
        r = ch.apply(y, ChannelConfig(snr_db=float(snr), cfo_hz=cfo, filter_preset=FILTER, fading_profile=fading, seed=7)).astype(float)
        sg = np.sqrt((ch.last_info["noise_band_power"] or 1e-9) * 8000 / 2400)
        got, df = read(r, sg, cfo if os.environ.get("TOLD") else None); J = np.random.default_rng(5); s, d = [], []
        for key, v in got.items():
            q = plan.get(key)
            b = J.integers(0, 2, 2) if q is None else (int(q in (1, 2)), int(q in (2, 3)))
            s += [v.real, v.imag]; d += list(b)
        res[snr] = np.array(s), np.array(d), df - cfo
    return res, len(x) / 16000


if __name__ == "__main__":
    paths = [os.path.join(DATA, c["path"]) for c in json.load(open(os.path.join(DATA, "corpus_manifest.json")))["clips"]]
    with ProcessPoolExecutor() as pool:
        r = list(pool.map(job, [(p, float(sys.argv[2]), sys.argv[1]) for p in paths]))
    sec = sum(q[1] for q in r); out = f"PR226 split {SPLIT:g} fading {sys.argv[1]} cfo {sys.argv[2]}"
    for snr in SNRS:
        s = np.concatenate([q[0][snr][0] for q in r]); d = np.concatenate([q[0][snr][1] for q in r])
        out += f" | {snr} dB: {information(s, d) / sec:.1f} bit/s, err {100 * np.mean((s > 0) != (d > 0)):.0f}%, tuning miss {max(abs(q[0][snr][2]) for q in r):.1f}"
    print(out)
