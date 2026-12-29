"""Jeff's question about idea 3b: the phase changes sound like two slightly shifted pitches, a
tremolo. Does it hide better when it is faster, or when the changes are short?

    python -m nascosto.c3_wm_tx.race.tremolo [NAME ...]      flutter, quality, bits with perfect pitch
    python -m nascosto.c3_wm_tx.race.tremolo --blind NAME ...  bits when the receiver finds the pitch
    python -m nascosto.c3_wm_tx.race.tremolo --listen DIR NAME ...

The bits stay on 32 ms slots. To change faster, each slot is cut into chips and every harmonic is
turned by a further quarter-turn pattern that the receiver knows and takes off again, so the energy
in a bit stays the same. SPDX-License-Identifier: MIT
"""
from __future__ import annotations

from concurrent.futures import ProcessPoolExecutor
import json
import os
import sys
import wave

import numpy as np

from .. import dsp
from ..embedder import KMAX, SLOT
from ..measure import DATA, load, papr_db
from .race import Clip, information, ssb

SNRS = (100, 6, 3, 0)

# chip: ms, or "p1"/"p2" for one or two pitch periods. move: ms each change takes, 0 = the whole chip.
# pulse: changes wait for the pitch pulse. m: symbols (4 = 2 bits; 2 = 1 bit, 180 apart; "q" = 1 bit,
# 90 apart). low: harmonics below this many Hz are left as spoken.
VERSIONS = {
    "32ms_glide": dict(chip=32, move=0),
    "16ms_glide": dict(chip=16, move=0),
    "8ms_glide": dict(chip=8, move=0),
    "two_periods": dict(chip="p2", move=1),
    "one_period": dict(chip="p1", move=1),
    "32ms_quick": dict(chip=32, move=4, pulse=True),
    "32ms_quick_90": dict(chip=32, move=4, pulse=True, m="q"),
    "32ms_quick_low600": dict(chip=32, move=4, pulse=True, low=600.0),
    "32ms_glide_low600": dict(chip=32, move=0, low=600.0),
}


def chips(j, k):
    """The known quarter-turn pattern of harmonic k in slot j: 32 chips are plenty."""
    r = np.random.default_rng([77, max(j, 0), k]).integers(0, 4, 32)
    r[0] = 0
    return r


def phase16(c):
    """The sender's pitch phase at 16 kHz over the whole slots."""
    p8 = c.phi[dsp.HALF:dsp.HALF + c.n * dsp.SLOT8 + 1]
    return np.interp(np.arange(c.n * SLOT) / 2, np.arange(len(p8)), p8)


def edges(c, ph, j, chip, pulse):
    """Sample numbers in slot j where a new chip starts; the first is where the slot's bits start."""
    a, b = j * SLOT, (j + 1) * SLOT
    if chip in ("p1", "p2") or pulse:
        turn = np.floor(ph[max(a - 400, 0):min(b + 400, len(ph))] / (2 * np.pi))
        at = np.flatnonzero(np.diff(turn) > 0) + 1 + max(a - 400, 0)
        if not len(at):
            return np.array([a])
        if chip in ("p1", "p2"):
            at = at[(at >= a) & (at < b)]
            at = at[::1 if chip == "p1" else 2]
            return at if len(at) else np.array([a])
        return np.array([at[np.argmin(np.abs(at - a))]])
    return a + np.arange(0, SLOT, chip * 16)


def track_of(target, start, n, move):
    """Phase over n samples that holds target[i] from start[i], each change taking `move` samples
    centred on its start (0: the whole way between chip middles), the short way round."""
    t = np.arange(n)
    steps = np.diff(target)
    steps = (steps + np.pi) % (2 * np.pi) - np.pi
    out = np.full(n, float(target[0]))
    for i, s in enumerate(steps):
        if abs(s) < 1e-9:
            continue
        e = start[i + 1]
        if move:
            w = move
            a = e - w / 2
        else:                                                # middle of this chip to middle of the next
            nxt = start[i + 2] if i + 2 < len(start) else 2 * start[i + 1] - start[i]
            a = (start[i] + e) / 2
            w = (e + nxt) / 2 - a
        lo, hi = int(max(a, 0)), int(min(a + w + 1, n))
        u = np.clip((t[lo:hi] - a) / w, 0, 1)
        out[lo:hi] += s * (u - np.sin(2 * np.pi * u) / (2 * np.pi))
        out[hi:] += s
    return out


def constellation(m):
    return {4: np.pi / 4 + np.pi / 2 * np.arange(4), 2: np.pi * np.arange(2), "q": np.pi / 4 * np.array([1, -1])}[m]


def make(c, rng, chip=32, move=0, pulse=False, m=4, low=300.0, hi=2700.0, pilots=0):
    """(marked audio, plan, pattern): plan[j][k] is the symbol, pattern[k] the known part of the
    phase over time."""
    ph = phase16(c)
    n = len(ph)
    now = np.angle(c.mid(c.z))
    pts = constellation(m)
    y = c.x.copy()
    plan = {int(j): {int(k): int(rng.integers(0, len(pts))) for k in c.ks(j, low, hi)} for j in np.flatnonzero(c.f0)}
    for sy in plan.values():                                 # the lowest marked harmonics carry no data
        for k in sorted(sy)[:pilots]:
            sy[k] = -1
    ed = {j: edges(c, ph, j, chip, pulse) for j in plan}
    u = np.arange(n) / 16
    ia, ib = u.astype(int), u % 1
    pattern = {}
    for k in range(2, KMAX):
        js = [j for j in plan if k in plan[j]]
        if not js:
            continue
        pat = np.zeros(n)
        for g in np.split(np.array(js), np.flatnonzero(np.diff(js) > 1) + 1):
            tar, known, st = [], [], []
            for j in g:
                e = ed[j]
                q = chips(j, k)[:len(e)] * np.pi / 2
                tar += list((pts[plan[j][k]] if plan[j][k] >= 0 else 0.0) + q); known += list(q); st += list(e)
            st = np.array(st)
            a, b = g[0] * SLOT, (g[-1] + 1) * SLOT
            o = max(a - 400, 0)
            end = min(b + 400, n)
            T = track_of(np.array(tar), st - o, end - o, move * 16)
            pat[a:b] = track_of(np.array(known), st - o, end - o, move * 16)[a - o:b - o]
            mids = (g + 0.5) * SLOT
            nat = np.interp(np.arange(a, b), mids, np.unwrap(now[k, g]))
            fade = np.minimum(1, np.minimum(np.arange(b - a), np.arange(b - a)[::-1]) / 128)
            s = slice(a, b)
            z = c.z[k, ia[s]] * (1 - ib[s]) + c.z[k, ia[s] + 1] * ib[s]
            y[s] += fade * 2 * np.real(z * (np.exp(1j * (T[a - o:b - o] - nat)) - 1) * np.exp(1j * k * ph[s]))
        pattern[k] = pat
    return y, plan, pattern


def read_blind(y, sigma, chip=32, move=0, pulse=False, m=4, low=300.0, hi=2700.0):
    """{slot: {k: soft value}} with the receiver's own pitch, voicing and pulse phase. Handed to it:
    the slot grid, exact tuning, the noise level. The two lowest marked harmonics are references."""
    from .onair import Run, metric, track, viterbi, W, WH
    from .blind import runs
    y8 = dsp.Fir(dsp.DECIMATE, 2).push(np.concatenate([y, np.zeros(8000)]))
    yp = np.pad(y8, 1024)
    f = track(y8)
    s2 = sigma ** 2 / 2 * np.sum(W ** 2)
    locked = chip == "p1"
    al = 2 * np.pi * np.arange(512) / 512
    out = {}
    for a, b in runs(f):
        r = Run(a, b, f, 1024)
        x = r.seg(yp)
        pat = {}

        def pattern(k):
            if k not in pat:
                st, kn = [], []
                for j in range(a, b):
                    e = j * SLOT + np.arange(0, SLOT, chip * 16)
                    st += list(e); kn += list(chips(j, k)[:len(e)] * np.pi / 2)
                o = r.i0 * 2
                pat[k] = track_of(np.array(kn), np.array(st) - o, len(x) * 2, move * 16)[::2]
            return pat[k]

        def values(i, grid, cells):
            """z[phase cell, pitch error, harmonic] of slot a + i"""
            c = r.cen[i]
            sm = np.arange(c - WH, c - WH + len(W))
            sm = sm[(sm >= 0) & (sm < len(x))]
            w = W[sm - (c - WH)]
            ks = np.array([k for k in range(2, KMAX) if low <= k * r.f[c] <= hi])
            base = w * x[sm] * np.exp(-1j * np.outer(ks, r.phi[sm]))
            d = 2 * np.pi * r.f[c] * (sm - c) / dsp.FS8
            if not locked:
                if chip != 32:
                    base = base * np.exp(-1j * np.array([pattern(k)[sm] for k in ks]))
                z = np.stack([np.sum(base * np.exp(-1j * np.outer(ks, d * e)), 1) for e in grid])[None]
                return ks, np.repeat(z, len(cells), 0) if len(cells) > 1 else z
            C = np.stack([np.cumsum(base * np.exp(-1j * np.outer(ks, d * e)), 1) for e in grid])
            C = np.concatenate([np.zeros(C.shape[:2] + (1,)), C], 2)
            z = np.zeros((len(cells), len(grid), len(ks)), complex)
            q = [chips(a + i + o, int(k)) for o in (-1, 0, 1) for k in ks]
            q = np.exp(-0.5j * np.pi * np.array(q).reshape(3, len(ks), -1))
            for h, cell in enumerate(cells):
                turn = np.floor((r.phi + cell) / (2 * np.pi))
                at = np.flatnonzero(np.diff(turn) > 0) + 1               # pulses in the run
                for o in (-1, 0, 1):
                    lo = c - dsp.SLOT8 // 2 + o * dsp.SLOT8
                    e = at[(at >= lo) & (at < lo + dsp.SLOT8)]
                    if not len(e):
                        e = np.array([lo])
                    later = at[at >= lo + dsp.SLOT8]
                    end = np.append(e[1:], later[0] if len(later) else len(x))
                    u, v = np.clip(e - sm[0], 0, len(sm)), np.clip(end - sm[0], 0, len(sm))
                    z[h] += np.sum((C[:, :, v] - C[:, :, u]) * q[o + 1][None, :, :len(e)], 2)
            return ks, z

        for grid in (np.linspace(-0.03, 0.03, 13 if locked else 25), np.linspace(-0.008, 0.008, 9)):
            cells = 2 * np.pi * (np.arange(64) + 0.5) / 64 if locked else np.array([0.0])
            M = []
            for i in range(len(r.cen)):
                ks, z = values(i, grid, cells)
                pil = np.arange(len(ks)) < 2
                t = np.empty((len(grid), 512))
                step = 512 // len(cells)
                for h in range(len(cells)):
                    sel = slice(h * step, (h + 1) * step)
                    t[:, sel] = metric(z[h], pil, s2, m, np.exp(-1j * np.outer(ks, al[sel])))
                M.append(t)
            r.move(*viterbi(np.stack(M), r.f[r.cen], grid, None))
            pat.clear()
        zs = [values(i, np.zeros(1), np.array([0.0])) for i in range(len(r.cen))]
        for i, (ks, z) in enumerate(zs):
            z = z[0, 0]
            p = np.mean([np.interp(ks, q[0], np.abs(q[1][0, 0]) ** 2) for q in zs[max(0, i - 1):i + 2]], 0)
            am = np.sqrt(np.maximum(p - s2, 0.1 * p))
            out[a + i] = {int(k): v for k, v in zip(ks[2:], (z * am / s2)[2:])}
    return out


LAST = {}


def theirs(c, rng, split):
    """PR 226 dqpsk_split, copied, with a reader told the pitch phase: slot against slot before."""
    target = np.full((KMAX + 1, c.n), np.nan); now = np.angle(c.mid(c.z))
    steps = np.array([-3, -1, 1, 3]) * np.pi / 4; prev = np.full(KMAX + 1, np.nan); syms = []
    for j in range(c.n):
        if not c.f0[j]:
            prev[:] = np.nan; continue
        for k in c.ks(j, split, 2700.0):
            if np.isnan(prev[k]): target[k, j] = now[k, j]
            else:
                q = int(rng.integers(0, 4)); target[k, j] = prev[k] + steps[q]; syms.append((k, j, q))
            prev[k] = target[k, j]
    LAST.clear(); LAST.update({(int(j), int(k)): q for k, j, q in syms})

    def read(r, sg):
        z = c.mid(c.harmonics(r)); s, d = [], []
        for k, j, q in syms:
            v = z[k, j] * np.conj(z[k, j - 1]) / sg ** 2
            s += [v.real, v.imag]; d += [int(q in (1, 2)), int(q in (2, 3))]
        return np.array(s), np.array(d)
    return c.turn(target), read


def theirs_plan(c, rng, split):
    y, _ = theirs(c, rng, split)
    return y, LAST


def blind_job(a):
    name, path = a
    x = load(path)
    if os.environ.get("PRE"):
        from .render_examples import dx_preemph
        x = dx_preemph(x)
    c = Clip(x)
    v = dict(VERSIONS[name]); m = v.get("m", 4)
    y, plan, _ = make(c, np.random.default_rng(1), pilots=2, **v)
    ys = ssb(y); res = {}
    v.pop("pulse", None)
    for snr in SNRS[1:]:
        sg = np.sqrt(np.mean(ys ** 2) / 10 ** (snr / 10) * 8000 / 2400)
        got = read_blind(ys + ssb(sg * np.random.default_rng(99).standard_normal(len(y))), sg, **v)
        s, d, junk = [], [], np.random.default_rng(5)
        for j, g in got.items():
            for k, z in g.items():
                q = plan.get(j, {}).get(k, -1)
                bits = junk.integers(0, 2, 2) if q < 0 else (int(q in (0, 3)), int(q in (0, 1)))
                s += [z.real, z.imag]; d += list(bits)
        res[snr] = np.array(s), np.array(d)
    return res, len(x) / 16000


def genie(c, r, sigma, plan, pattern, m):
    """Soft values with the sender's pitch phase and pattern."""
    ph = phase16(c)
    w = np.hanning(SLOT + 2)[1:-1] ** 0.5
    s2 = sigma ** 2 * np.sum(w ** 2)
    Zs = {}
    for k, pat in pattern.items():
        v = r[:len(ph)] * np.exp(-1j * (k * ph + pat))
        Zs[k] = v.reshape(c.n, SLOT) @ w
    s, d = [], []
    for j, sy in plan.items():
        for k, q in sy.items():
            z = Zs[k][j]
            p = np.mean([abs(Zs[k][i]) ** 2 for i in (j - 1, j, j + 1) if i in plan and k in plan[i]])
            a = np.sqrt(max(p - s2, 0.1 * p))
            v = z * a / s2
            if m == 4:
                s += [v.real, v.imag]; d += [int(q in (0, 3)), int(q in (0, 1))]
            elif m == 2:
                s.append(v.real); d.append(1 - q)
            else:
                s.append(v.imag); d.append(1 - q)
    return np.array(s), np.array(d)


# ---- how much it flutters ----

def _stretches(c, least=5):
    js = np.flatnonzero(c.f0)
    return [q for q in np.split(js, np.flatnonzero(np.diff(js) > 1) + 1) if len(q) >= least]


def flutter(c, y):
    """How far the marks move the envelope of each ear-wide band (300 to 2700 Hz) away from the
    original's, in dB rms: movement at 4 to 40 Hz, then 40 to 160 Hz. Louder bands count more."""
    n = c.n * SLOT
    f = np.fft.fftfreq(n, 1 / 16000)
    X, Y = np.fft.fft(c.x[:n]), np.fft.fft(y[:n])
    num, den, fc = np.zeros(2), 0.0, 330.0
    while fc < 2700:
        bw = 24.7 * (4.37 * fc / 1000 + 1) * 1.5
        h = np.exp(-0.5 * ((f - fc) / (bw / 2.355)) ** 2) * 2
        ex, ey = np.abs(np.fft.ifft(X * h))[::16], np.abs(np.fft.ifft(Y * h))[::16]
        for q in _stretches(c):
            i = slice(q[0] * 32 + 16, (q[-1] + 1) * 32 - 16)
            fl = 0.05 * ex[i].max() + 1e-9
            D = 20 * np.log10((ey[i] + fl) / (ex[i] + fl))
            w = np.hanning(len(D)); S = np.abs(np.fft.rfft(D * w)) ** 2; fm = np.fft.rfftfreq(len(D), 1e-3)
            g = np.mean(ex[i] ** 2) ** 0.3 * len(D)
            for b, (lo, hi) in enumerate(((4, 40), (40, 160))):
                num[b] += g * 2 * S[(fm >= lo) & (fm < hi)].sum() / np.sum(w ** 2) / len(D)
            den += g
        fc += bw
    return np.sqrt(num / den)


def off_pitch(c, y):
    """Share of the energy of the harmonics below 1200 Hz that isn't on the pitch: 8 to 40 Hz off
    it (a second, shifted pitch) and further off (breath, roughness). Percent, over 128 ms windows."""
    ph = phase16(c)
    N, tot = 2048, np.zeros(3)
    w = np.hanning(N)
    for q in _stretches(c, 4):
        for a in range(q[0] * SLOT, (q[-1] + 1) * SLOT - N + 1, 1024):
            f0 = c.f0[a // SLOT + 1]
            for k in range(2, int(1200 / f0) + 1):
                S = np.abs(np.fft.fft(y[a:a + N] * w * np.exp(-1j * k * ph[a:a + N]))) ** 2
                fr = np.abs(np.fft.fftfreq(N, 1 / 16000))
                tot += [S[fr <= f0 / 2].sum(), S[(fr > 8) & (fr <= 40)].sum(), S[(fr > 40) & (fr <= f0 / 2)].sum()]
    return 100 * tot[1:] / tot[0]


def run(a):
    name, path = a
    x = load(path)
    if os.environ.get("PRE"):
        from .render_examples import dx_preemph
        x = dx_preemph(x)
    c = Clip(x)
    v = dict(VERSIONS[name]); m = v.get("m", 4)
    y, plan, pattern = make(c, np.random.default_rng(1), **v)
    from pesq import pesq
    from pystoi import stoi
    if os.environ.get("DQ"):
        y, dq = theirs(c, np.random.default_rng(1), float(os.environ["DQ"]))
    q = dict(pesq=4.549 - pesq(16000, x.astype("f4"), y.astype("f4"), "nb"), stoi=1 - stoi(x, y, 16000),
             papr=papr_db(y) - papr_db(x))
    q["slow"], q["fast"] = flutter(c, y)
    q["near"], q["far"] = off_pitch(c, y)
    q["near0"], q["far0"] = off_pitch(c, c.x)
    ys = ssb(y)
    got = {}
    for snr in SNRS:
        sg = np.sqrt(np.mean(ys ** 2) / 10 ** (snr / 10) * 8000 / 2400)
        if os.environ.get("DQ"):
            got[snr] = dq(ys + ssb(sg * np.random.default_rng(99).standard_normal(len(y))), sg); continue
        got[snr] = genie(c, ys + ssb(sg * np.random.default_rng(99).standard_normal(len(y))), sg, plan, pattern, m)
    return q, got, len(x) / 16000


def main():
    with open(os.path.join(DATA, "corpus_manifest.json")) as f:
        paths = [os.path.join(DATA, c["path"]) for c in json.load(f)["clips"]]
    if sys.argv[1:2] == ["--listen"]:
        return listen(sys.argv[2], sys.argv[3:])
    if sys.argv[1:2] == ["--blind"]:
        for name in sys.argv[2:]:
            with ProcessPoolExecutor() as pool:
                r = list(pool.map(blind_job, [(name, p) for p in paths]))
            sec = sum(v[1] for v in r)
            out = f"{name:18s} own pitch:"
            for snr in SNRS[1:]:
                s = np.concatenate([v[0][snr][0] for v in r]); d = np.concatenate([v[0][snr][1] for v in r])
                out += f" {snr} dB {information(s, d) / sec:.0f} bit/s ({100 * np.mean((s > 0) != (d > 0)):.0f}% wrong)"
            print(out, flush=True)
        return
    names = sys.argv[1:] or list(VERSIONS)
    with ProcessPoolExecutor() as pool:
        res = list(pool.map(run, [(n, p) for n in names for p in paths]))
    for i, n in enumerate(names):
        r = res[i * len(paths):(i + 1) * len(paths)]
        q = {k: np.mean([v[0][k] for v in r]) for k in r[0][0]}
        sec = sum(v[2] for v in r)
        out = (f"{n:18s} PESQ -{q['pesq']:.2f} STOI -{q['stoi']:.3f} PAPR {q['papr']:+.1f} flutter {q['slow']:.1f} dB, fast {q['fast']:.1f} dB "
               f"| shifted pitch {q['near0']:.0f}->{q['near']:.0f}%, breath {q['far0']:.0f}->{q['far']:.0f}% |")
        for snr in SNRS:
            s = np.concatenate([v[1][snr][0] for v in r]); d = np.concatenate([v[1][snr][1] for v in r])
            out += f" {snr}: {information(s, d) / sec:.0f} ({100 * np.mean((s > 0) != (d > 0)):.0f}%)"
        print(out, flush=True)


LABEL = {"16ms_glide": "every-16-ms", "8ms_glide": "every-8-ms", "one_period": "every-pitch-pulse",
         "32ms_glide_low600": "every-32-ms_above-600-Hz-only"}


def listen(folder, names):
    os.makedirs(folder, exist_ok=True)
    for cid, stem in (("woman", "librispeech_3536_f"), ("man", "librispeech_2428_m")):
        x = load(os.path.join(DATA, "..", "..", "docs", "samples", "v38", f"{stem}__original16.flac"))
        c = Clip(x)
        for name in names:
            y, _, _ = make(c, np.random.default_rng(1), **VERSIONS[name])
            y *= np.std(x) / np.std(y)
            z = np.concatenate([x, np.zeros(8000), y])
            with wave.open(os.path.join(folder, f"{cid}_{LABEL.get(name, name)}.wav"), "wb") as w:
                w.setparams((1, 2, 16000, 0, "NONE", ""))
                w.writeframes((np.clip(z, -1, 1) * 32767).round().astype("<i2").tobytes())


if __name__ == "__main__":
    main()
