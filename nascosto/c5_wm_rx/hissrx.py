"""The hiss reader (nascosto/c3_wm_tx/HISS.md, version 1), blind.

The hiss is 75 faint tones at (11 + i) 31.25 Hz, each sending one complex symbol a slot, every symbol
turned by a known pattern of quarter turns that repeats every 64 slots. In each slot 15 tones send a
known symbol; the other 60 send two bits each.

C3's reference reader (c3_wm_tx/hiss_reader.py) is told where slot 0 starts and how loud the static
is. This one finds both, and which of the pattern's 64 rows comes first, from the received audio:

1. **The static's level**, read off the quietest slots (their 5th percentile of 300-2700 Hz level,
   which on C4's channel sits at 0.8 of the static alone).
2. **Weighed cells.** Every symbol is correlated with its tone, and each cell weighed as C3's reader
   weighs it: by how loud the hiss probably is there (the sender's loudness rule on the received
   level, hiss_reader.expected_gain) over the static plus whatever voice is in the cell.
3. **Slot start, pattern row and tuning.** For a grid of trial tuning errors and slot starts, the
   known cells are read as each of the 64 rows, turns undone, added across the band through filter
   shapes that cover a start up to 32 samples out as well as C4's crystal bend, and in step over 2 s
   windows; an FFT over slots finds the tuning left over. The strongest few are checked over the
   whole clip, and so are the neighbours a 6.25 Hz tuning error makes look alike (a tone's known
   cells come every 5 slots).
4. **Slot start and tuning, finely**, by the same sum at the winning row.
5. **Filters, carrier phase and soft bits**, as C3's reader: one delay and one bend for the clip from
   the known cells, the carrier phase as it moves (smoothed over about 2 s), then cells scaled to
   nats by how far the known cells bear the expected loudness out, times HissParams.gain.

SPDX-License-Identifier: MIT
"""
from __future__ import annotations

import numpy as np

from nascosto.c3_wm_tx.hiss import (
    BITS,
    KNOWN,
    N_TONES,
    PERIOD,
    SLOT,
    SR,
    START,
    SYMBOL,
    TONES,
    TURNS,
    WINDOW,
    Loudness,
)
from nascosto.c3_wm_tx.hiss_reader import (
    ENERGY,
    expected_gain,
)

F = TONES * SR / SLOT
X = (F - 1500) / 1200
PN = 1j ** TURNS                       # [PERIOD, N_TONES]
_ROWS = np.arange(PERIOD)


class HissParams:
    df_max = 100.0
    df_step = 7.0              # coarse tuning grid
    start_step = 64            # coarse slot start grid, samples
    fine_start_step = 8
    acq_slots = 192            # slots (6 s) the coarse search looks at
    candidates = 12            # the strongest this many are checked over the whole clip
    span = 64                  # slots the known cells are added in step over while searching
    phase_win = 61             # slots the carrier phase is smoothed over (about 2 s)
    static_pct_ratio = 0.8     # the 5th percentile of slot level over the static's own level
    gain = 1.4                 # on the LLRs, after C3's scaling to nats: C3's known-cell rule reads them
                               # 1.4 to 1.5 times too weak (best for a code that believes them, 8 clips)
    erase_nats = 0.0           # weaker bits are sent as erasures

    def __init__(self, **kw):
        for k, v in kw.items():
            if not hasattr(self, k):
                raise KeyError(k)
            setattr(self, k, v)


def analytic(x: np.ndarray) -> np.ndarray:
    n = len(x)
    s = np.fft.fft(x)
    s[1:n // 2] *= 2
    s[n // 2 + 1:] = 0
    return np.fft.ifft(s)


_REF = np.stack([WINDOW * np.exp(-2j * np.pi * (b * (s + np.arange(SYMBOL)) % SLOT) / SLOT)
                 for b, s in zip(TONES, START)])


def cells(a: np.ndarray, df: float, start: int, n: int) -> np.ndarray:
    """[slot, tone] correlation of every symbol with its tone, df Hz taken off, slot 0 at sample start."""
    t = np.arange(len(a))
    a = a * np.exp(-2j * np.pi * df * (t - start) / SR) if df else a
    if start < 0:
        a = np.concatenate([np.zeros(-start, complex), a])
        start = 0
    need = start + (n + 1) * SLOT + SYMBOL
    if need > len(a):
        a = np.concatenate([a, np.zeros(need - len(a), complex)])
    v = np.lib.stride_tricks.sliding_window_view(a, SYMBOL)
    out = np.empty((n, N_TONES), complex)
    for i, s in enumerate(START):
        out[:, i] = v[start + s:start + s + n * SLOT:SLOT] @ _REF[i]
    return out


def bend(tau: float, delay: float) -> np.ndarray:
    """What undoes a delay, and a filter whose delay grows as the square of the distance from 1500 Hz."""
    return np.exp(2j * np.pi * (tau * 1200 * X ** 3 / 3 + delay * (F - 1500)))


USUAL = np.stack([bend(t, d) for t in (0, 1.5e-3, 3e-3, 4.5e-3) for d in (-0.6e-3, 0, 0.6e-3)], 1)


def shapes(delays_s, taus=(0, 1.5e-3, 3e-3, 4.5e-3)) -> np.ndarray:
    return np.stack([bend(t, d) for t in taus for d in delays_s], 1)


# a slot start up to 32 samples out is a delay of up to 2 ms
ACQ_SHAPES = shapes(np.arange(-32, 33, 4) / SR)


_MASK = np.where(KNOWN, np.conj(PN), 0)                                 # [row, tone]


def pattern_search(w: np.ndarray, span: int = 64, near_hz: float = 6.0, nfft: int = 1024,
                   rows0=None, shapes_: np.ndarray = USUAL):
    """w: weighed cells. For each pattern row p0 (received slot 0 is row p0): the known cells, turns
    undone, added across the band for each filter shape and in step over span slots (an FFT over
    slots finds the tuning left over). -> (power per p0, residual tuning per p0 in Hz)."""
    n = len(w)
    p0s = _ROWS if rows0 is None else np.atleast_1d(rows0)
    ns = shapes_.shape[1]
    # z[t, row, shape]: slot t's known cells read as pattern row `row`, added across the band
    z = (w @ (_MASK.T[:, :, None] * shapes_[:, None, :]).reshape(N_TONES, -1)).reshape(n, PERIOD, ns)
    xb = z[np.arange(n)[None, :], (p0s[:, None] + np.arange(n)[None, :]) % PERIOD]    # [P, n, shapes]
    fr = np.fft.fftfreq(nfft, SLOT / SR)
    near = np.abs(fr) <= near_hz
    span = min(span, n)
    q = 0.0
    for t in range(0, n - span + 1, max(span // 2, 1)):
        q = q + np.abs(np.fft.fft(xb[:, t:t + span], nfft, axis=1)[:, near]) ** 2
    q = q.max(2)
    k = q.argmax(1)
    return q[np.arange(len(p0s)), k], fr[near][k]


class HissReader:
    def __init__(self, p: HissParams | None = None):
        self.p = p or HissParams()
        self.info: dict = {}

    def weighed(self, a, y, df, start, n):
        """Cells weighed as C3's reader weighs them: by how loud the hiss probably is there over the
        static plus whatever voice is in the cell. -> (weighed cells, raw cell power, expected gain)."""
        c = cells(a, df, start, n)
        e = np.abs(c) ** 2
        g = self._gain(y, start, n)
        return c * g / (self.s2 + e ** 2 / (e + 3 * self.s2)), e, g

    def _gain(self, y, start, n):
        key = (start, n)
        if key not in self._gains:
            ys = np.concatenate([np.zeros(-start), y]) if start < 0 else y[start:]
            self._gains[key] = expected_gain(ys, self.sigma, n)
        return self._gains[key]

    def acquire(self, a: np.ndarray, n: int, df_hint: float | None = None):
        """(slot start, pattern row of received slot 0, tuning, peak): searched over the first
        acq_slots slots, the strongest candidates checked over the whole clip. A slot start off by up
        to half the start grid is a delay, which the filter shapes tried take care of. peak: the
        winner's sum over the median of the 64 rows half a slot away, where nothing lines up."""
        p = self.p
        if df_hint is None:
            dfs = np.arange(-p.df_max, p.df_max + 1e-9, p.df_step)
        else:
            dfs = df_hint + np.arange(-1, 2) * p.df_step
        m = min(n, p.acq_slots)
        cand = []
        for df in dfs:
            for st in range(0, SLOT, p.start_step):
                q, r = pattern_search(self.weighed(a, self.y, df, st, m)[0], p.span, p.df_step / 2 + 0.5, 128,
                                      shapes_=ACQ_SHAPES)
                for k in np.argsort(q)[-2:]:
                    cand.append((float(q[k]), st, int(k), float(df + r[k])))
        # the strongest few, checked over the whole clip
        cand.sort(reverse=True)
        best = (-1.0, 0, 0, 0.0)
        for _, st, k, df in cand[:p.candidates]:
            q, r = pattern_search(self.weighed(a, self.y, df, st, n)[0], p.span, 1.5, 256, rows0=k,
                                  shapes_=ACQ_SHAPES)
            if q[0] > best[0]:
                best = (float(q[0]), st, k, float(df + r[0]))
        # a tuning 6.25 Hz out with the slots 2/5 of a slot out lines the known cells up nearly as well
        # (a tone's known cells come every 5 slots), so those neighbours are checked too
        _, st0, _, df0 = best
        for k in (-2, -1, 1, 2):
            for sgn in (-1, 1):
                st = int(round(st0 + sgn * k * SLOT * 2 / 5)) % SLOT
                q, r = pattern_search(self.weighed(a, self.y, df0 + 6.25 * k, st, n)[0], p.span, 1.5, 256,
                                      shapes_=ACQ_SHAPES)
                j = int(np.argmax(q))
                if q[j] > best[0]:
                    best = (float(q[j]), st, j, float(df0 + 6.25 * k + r[j]))
        off, _ = pattern_search(self.weighed(a, self.y, best[3], (best[1] + SLOT // 2) % SLOT, n)[0], p.span,
                                1.5, 256, shapes_=ACQ_SHAPES)
        return best[1], best[2], best[3], best[0] / (float(np.median(off)) + 1e-30)

    def refine(self, a, start, p0, df, n):
        """Slot start to fine_start_step and the tuning to a fraction of a hertz, by the band-wide sum."""
        p = self.p
        best = (-1.0, start, df)
        half = p.start_step // 2 + p.fine_start_step
        for st in start + np.arange(-half, half + 1, p.fine_start_step):
            q, r = pattern_search(self.weighed(a, self.y, df, int(st), n)[0], p.span, 3.2, 4096, rows0=p0)
            if q[0] > best[0]:
                best = (float(q[0]), int(st), float(df + r[0]))
        return best[1], best[2]

    def read(self, pcm: np.ndarray, df_hint: float | None = None):
        """-> (LLRs in nats [received slots, 120], first slot's start sample in pcm, info).
        Received slot r covers samples start + 512 r on; its pattern row is (pattern_row + r) mod 64."""
        p = self.p
        y = np.asarray(pcm, float)
        a = analytic(y)
        n = len(y) // SLOT - 2
        # the static's level, read off the quietest slots
        band = Loudness.BAND
        lev = np.convolve(np.convolve(y, band, "same") ** 2, np.ones(1024) / 1024, "same")[SLOT // 2::SLOT]
        self.sigma = sigma = float(np.sqrt(np.percentile(lev, 5) / np.sum(band ** 2) / p.static_pct_ratio))
        self.s2 = s2 = 4 * sigma ** 2 * ENERGY + 1e-20
        self.y, self._gains = y, {}
        start, p0, df, peak = self.acquire(a, n, df_hint)
        start, df = self.refine(a, start, p0, df, n)
        if start > SLOT // 2:                      # slot 0 as close to the first sample as it gets
            start -= SLOT
            p0 = (p0 - 1) % PERIOD
        n = (len(y) - start - SYMBOL) // SLOT
        rows = (p0 + np.arange(n)) % PERIOD
        known = KNOWN[rows]
        c, e, g = self.weighed(a, y, df, start, n)
        c = c * np.conj(PN[rows])
        x = np.where(known, c, 0)
        # filters: one delay and one bend for the clip; then the carrier phase as it moves
        k = np.hanning(p.phase_win + 2)[1:-1]
        h = max((bend(t, d) for t in np.arange(-1, 6.1, 0.5) * 1e-3 for d in np.arange(-1.5, 1.51, 0.25) * 1e-3),
                key=lambda h: np.sum(np.abs(np.convolve(x @ h, k, "same")[::max(p.phase_win // 4, 1)]) ** 2))
        u = np.convolve((x * h).sum(1), k, "same")
        c = c * h * np.conj(u / (np.abs(u) + 1e-20))[:, None]
        # to nats, as if the expected loudness were right; then by how far the known cells bear it out (C3's rule)
        amp = g * ENERGY * np.sqrt(2 / N_TONES)
        trust = np.sum(c.real[known]) / (np.sum((amp * g / (s2 + e ** 2 / (e + 3 * s2)))[known]) + 1e-20)
        c = c * 2 ** 1.5 * ENERGY * np.sqrt(2 / N_TONES) * np.clip(trust, 0.02, 1.5) * p.gain
        v = c[~known].reshape(n, -1)                                    # data tones, lowest first
        L = np.stack([v.real, v.imag], -1).reshape(n, BITS)
        if p.erase_nats:
            L[np.abs(L) < p.erase_nats] = 0.0
        self.info = {"start": int(start), "pattern_row": int(p0), "df": float(df), "acq_peak": float(peak),
                     "sigma": sigma, "trust": float(trust)}
        self.cells, self.known = c, known
        return L, int(start), self.info


def slot_snr_db(y: np.ndarray, start: int, n: int, sigma: float) -> np.ndarray:
    """Voice and hiss over static per slot, 300-2700 Hz, as C3's hiss_reader.slots() gives it."""
    p = np.convolve(np.asarray(y, float), Loudness.BAND, "same")
    p = np.concatenate([np.zeros(-start), p]) if start < 0 else p[start:]
    p = np.concatenate([p, np.zeros(max(0, n * SLOT - len(p)))])[:n * SLOT].reshape(n, SLOT)
    static = 0.3 * sigma ** 2 + 1e-20
    return 10 * np.log10(np.maximum(np.mean(p ** 2, 1) / static - 1, 1e-3))
