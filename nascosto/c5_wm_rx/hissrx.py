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
4. **Which place is right**, when the sums leave a doubt: each of the best few is refined, and the channel fitted to its
   known cells (fading.py). The one whose known cells are explained best wins, and that evidence also says whether there
   is a hiss at all.
5. **Filters, channel and soft bits**: one delay and one bend for the clip from the known cells, then the
   channel as it moves over time and tones, and from both each bit's soft value.

SPDX-License-Identifier: MIT
"""
from __future__ import annotations

from functools import lru_cache

import numpy as np
from scipy import signal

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

from .fading import Channel, fit

F = TONES * SR / SLOT
X = (F - 1500) / 1200
PN = 1j ** TURNS                       # [PERIOD, N_TONES]
_ROWS = np.arange(PERIOD)


class HissParams:
    df_max = 100.0
    df_step = 7.0              # coarse tuning grid
    start_step = 64            # coarse slot start grid, samples
    fine_start_step = 8
    acq_slots = 384            # slots (12 s) the coarse search looks at: a shorter stretch can lie wholly in a fade
    candidates = 12            # the strongest this many are checked over the whole clip
    span = 64                  # slots the known cells are added in step over while searching
    phase_win = 61             # slots the carrier phase is smoothed over (about 2 s) to find the filters
    clear_peak = 4.0           # a search peak this high needs no second opinion
    doubtful = 6               # places compared by evidence when it is lower
    static_share = 0.95        # of the static's level as measured, in a cell's noise
    voice_share = 0.38         # and of the power round it that is above the static: voice moves its tones about, and part misses
    pause_gain = 0.6           # the hiss where nothing is heard but static, over what the sender's rule gives there: the
    pause_level = (            # slot may as well hold faint speech. Slot power over the static's: all of it, none of it
        1.0,
        1.4,
    )
    static_pct_ratio = 0.8     # the 5th percentile of slot level over the static's own level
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


@lru_cache(maxsize=4)
def _turn(df: float, n: int) -> np.ndarray:
    return np.exp(-2j * np.pi * df / SR * np.arange(n))


def cells(a: np.ndarray, df: float, start: int, n: int) -> np.ndarray:
    """[slot, tone] correlation of every symbol with its tone, df Hz taken off, slot 0 at sample start."""
    need = start + (n + 1) * SLOT + SYMBOL
    a = a[:max(need, 0)]
    if df:
        a = a * (_turn(df, len(a)) * np.exp(2j * np.pi * df * start / SR)).astype(a.dtype)
    if start < 0:
        a = np.concatenate([np.zeros(-start, a.dtype), a])
        start, need = 0, need - start
    if need > len(a):
        a = np.concatenate([a, np.zeros(need - len(a), a.dtype)])
    v = np.lib.stride_tricks.sliding_window_view(a, SYMBOL)
    out = np.empty((n, N_TONES), complex)
    ref = _REF.astype(a.dtype)
    for i, s in enumerate(START):
        out[:, i] = v[start + s:start + s + n * SLOT:SLOT] @ ref[i]
    return out


THIN = 4                                # every start and length in the hiss is a multiple of this
_THIN_REF = (THIN * _REF[:, ::THIN] * np.exp(2j * np.pi * 1500 * np.arange(0, SYMBOL, THIN) / SR)).astype(np.complex64)


def thin(a: np.ndarray) -> np.ndarray:
    """The audio round 1500 Hz at a quarter of the rate, 2 kHz to either side: all that thin_cells() needs."""
    n = -len(a) % THIN
    s = np.fft.fft(np.concatenate([a, np.zeros(n, a.dtype)]))
    f = np.fft.fftfreq(len(s), 1 / SR)
    s[(f < 1500 - SR / THIN / 2) | (f >= 1500 + SR / THIN / 2)] = 0
    return (np.fft.ifft(s)[::THIN] * np.exp(-2j * np.pi * 1500 * THIN / SR * np.arange(len(s) // THIN))).astype(np.complex64)


def thin_cells(b: np.ndarray, df: float, start: int, n: int) -> np.ndarray:
    """cells() from thin() audio, many times faster. start: a multiple of THIN."""
    start, slot, symbol = start // THIN, SLOT // THIN, SYMBOL // THIN
    before, after = max(-start, 0), max(start + (n + 1) * slot + symbol - len(b), 0)
    if df:
        b = b * np.exp(-2j * np.pi * df * THIN / SR * (np.arange(len(b)) - start)).astype(np.complex64)
    if before or after:
        b = np.pad(b, (before, after))
    v = np.lib.stride_tricks.sliding_window_view(b, symbol)
    out = np.empty((n, N_TONES), np.complex64)
    for i, s in enumerate(START // THIN):
        at = start + before + s
        # the 1500 Hz taken off turned on until each symbol's start
        out[:, i] = np.ascontiguousarray(v[at:at + n * slot:slot]) @ _THIN_REF[i]
    first = THIN * (start + START[None, :] // THIN + slot * np.arange(n)[:, None])
    return out * np.exp(2j * np.pi * 1500 / SR * first)


def bend(tau: float, delay: float) -> np.ndarray:
    """What undoes a delay, and a filter whose delay grows as the square of the distance from 1500 Hz."""
    return np.exp(2j * np.pi * (tau * 1200 * X ** 3 / 3 + delay * (F - 1500)))


USUAL = np.stack([bend(t, d) for t in (0, 1.5e-3, 3e-3, 4.5e-3) for d in (-0.6e-3, 0, 0.6e-3)], 1)


def shapes(delays_s, taus=(0, 1.5e-3, 3e-3, 4.5e-3)) -> np.ndarray:
    return np.stack([bend(t, d) for t in taus for d in delays_s], 1)


# a slot start up to 32 samples out is a delay of up to 2 ms
ACQ_SHAPES = shapes(np.arange(-32, 33, 8) / SR)


@lru_cache(maxsize=8)
def _near_dft(span: int, near_hz: float, nfft: int) -> tuple[np.ndarray, np.ndarray]:
    """The few bins of an nfft-point FFT that lie within near_hz, as a matrix: faster than the whole FFT."""
    fr = np.fft.fftfreq(nfft, SLOT / SR)
    k = np.flatnonzero(np.abs(fr) <= near_hz)
    return fr[k], np.exp(-2j * np.pi * np.outer(k, np.arange(span)) / nfft).astype(np.complex64)


_MASK = np.where(KNOWN, np.conj(PN), 0)                                 # [row, tone]


def pattern_search(w: np.ndarray, span: int = 64, near_hz: float = 6.0, nfft: int = 1024,
                   rows0=None, shapes_: np.ndarray = USUAL):
    """w: weighed cells. For each pattern row p0 (received slot 0 is row p0): the known cells, turns
    undone, added across the band for each filter shape and in step over span slots (an FFT over
    slots finds the tuning left over). -> (power per p0, residual tuning per p0 in Hz)."""
    n = len(w)
    p0s = _ROWS if rows0 is None else np.atleast_1d(rows0)
    ns = shapes_.shape[1]
    w = w.astype(np.complex64)
    # z[t, row, shape]: slot t's known cells read as pattern row `row`, added across the band
    undo = (_MASK.T[:, :, None] * shapes_[:, None, :]).reshape(N_TONES, -1).astype(np.complex64)
    z = (w @ undo).reshape(n, PERIOD, ns)
    xb = z[np.arange(n)[:, None], (p0s[None, :] + np.arange(n)[:, None]) % PERIOD].reshape(n, -1)    # [n, P * shapes]
    span = min(span, n)
    fr, turn = _near_dft(span, near_hz, nfft)
    q = 0.0
    for t in range(0, n - span + 1, max(span // 2, 1)):
        y = turn @ xb[t:t + span]
        q = q + (y.real ** 2 + y.imag ** 2)
    q = q.reshape(len(fr), len(p0s), ns).transpose(1, 0, 2)
    q = q.max(2)
    k = q.argmax(1)
    return q[np.arange(len(p0s)), k], fr[k]


class HissReader:
    def __init__(self, p: HissParams | None = None):
        self.p = p or HissParams()
        self.info: dict = {}

    def weighed(self, a, y, df, start, n):
        """a: analytic() audio, or thin() audio for a quick look. Cells weighed as C3's reader weighs them: by how loud the hiss probably is there over the
        static plus whatever voice is in the cell. -> (weighed cells, raw cell power, expected gain)."""
        c = (thin_cells if a.dtype == np.complex64 else cells)(a, df, start, n)
        e = np.abs(c) ** 2
        g = self._gain(y, start, n)
        level = np.convolve(e.mean(1), (0.25, 0.5, 0.25), "same") / self.s2
        lo, hi = self.p.pause_level
        g = g * (1 - (1 - self.p.pause_gain) * np.clip((hi - level) / (hi - lo), 0, 1))[:, None]
        return c * g / self._noise(e), e, g

    def _noise(self, e: np.ndarray) -> np.ndarray:
        """Each cell's noise power: the static, and the voice as the cell and the 8 round it have it. One cell
        alone would take its own hiss and noise for voice whenever they add up."""
        m = np.pad(e, 1, "edge")
        m = m[:-2] + 2 * m[1:-1] + m[2:]
        near = (m[:, :-2] + m[:, 1:-1] + m[:, 2:]) / 12
        return self.p.static_share * self.s2 + self.p.voice_share * near ** 2 / (near + 3 * self.s2)

    def _gain(self, y, start, n):
        key = (start, n)
        if key not in self._gains:
            ys = np.concatenate([np.zeros(-start), y]) if start < 0 else y[start:]
            self._gains[key] = expected_gain(ys, self.sigma, n)
        return self._gains[key]

    def acquire(self, a: np.ndarray, n: int, df_hint: float | None = None):
        """(places, peak). A place is a slot start, the pattern row of received slot 0 and a tuning: the likeliest first,
        found in the loudest acq_slots slots and checked over the whole clip. A slot start off by up
        to half the start grid is a delay, which the filter shapes tried take care of. peak: the
        first place's sum over the median of the 64 rows half a slot away, where nothing lines up."""
        p = self.p
        if df_hint is None:
            dfs = np.arange(-p.df_max, p.df_max + 1e-9, p.df_step)
        else:
            dfs = df_hint + np.arange(-1, 2) * p.df_step
        m = min(n, p.acq_slots)
        at = self._loudest(n, m)        # a long take is searched where the hiss should be strongest
        cand = []
        for df in dfs:
            for st in range(0, SLOT, p.start_step):
                q, r = pattern_search(self.weighed(a, self.y, df, st + at * SLOT, m)[0], p.span, p.df_step / 2 + 0.5, 128,
                                      shapes_=ACQ_SHAPES)
                for k in np.argsort(q)[-2:]:
                    cand.append((float(q[k]), st, int(k - at) % PERIOD, float(df + r[k])))
        # the strongest few, checked over the whole clip
        cand.sort(reverse=True)
        seen: list[tuple[float, int, int, float]] = []
        for _, st, k, df in cand[:p.candidates]:
            q, r = pattern_search(self.weighed(a, self.y, df, st, n)[0], p.span, 1.5, 256, rows0=k,
                                  shapes_=ACQ_SHAPES)
            seen.append((float(q[0]), st, k, float(df + r[0])))
        # a tuning 6.25 Hz out with the slots 2/5 of a slot out lines the known cells up nearly as well
        # (a tone's known cells come every 5 slots), so those neighbours are checked too
        _, st0, _, df0 = max(seen)
        for k in (-2, -1, 1, 2):
            for sgn in (-1, 1):
                st = THIN * round((st0 + sgn * k * SLOT * 2 / 5) / THIN) % SLOT
                q, r = pattern_search(self.weighed(a, self.y, df0 + 6.25 * k, st, n)[0], p.span, 1.5, 256,
                                      shapes_=ACQ_SHAPES)
                j = int(np.argmax(q))
                seen.append((float(q[j]), st, j, float(df0 + 6.25 * k + r[j])))
        seen.sort(reverse=True)
        places: list[tuple[int, int, float]] = []
        for _, st, k, df in seen:
            if not any(_same_place((st, k, df), x) for x in places):
                places.append((st, k, df))
        top, st, _, df = seen[0]
        off, _ = pattern_search(self.weighed(a, self.y, df, (st + SLOT // 2) % SLOT, n)[0], p.span,
                                1.5, 256, shapes_=ACQ_SHAPES)
        return places, top / (float(np.median(off)) + 1e-30)

    def _loudest(self, n: int, m: int) -> int:
        """Where the m slots start whose known cells should stand out the most."""
        if m >= n:
            return 0
        c, e, g = self.weighed(self._thin, self.y, 0.0, 0, n)
        _, w = self._matched(c, e, g, np.zeros(n, int), 1.0)
        total = np.concatenate([[0.0], np.cumsum(w.sum(1))])
        return int(np.argmax(total[m:] - total[:-m]))

    def _read_at(self, a, place, n_samples: int, n: int):
        """The clip read at one place, refined. -> (LLRs, the channel, its cells, info)."""
        start, p0, df = place
        start, df = self.refine(self._thin, start, p0, df, n)
        if start > SLOT // 2:                      # slot 0 as close to the first sample as it gets
            start -= SLOT
            p0 = (p0 - 1) % PERIOD
        n = (n_samples - start - SYMBOL) // SLOT
        rows = (p0 + np.arange(n)) % PERIOD
        c, e, g = self.weighed(a, self.y, df, start, n)
        tau, delay, h = self._filters(c, rows)
        L, ch = self._decode_cells(c, e, g, rows, h)
        return L, ch, self.seen, {"start": int(start), "pattern_row": int(p0), "df": float(df), "tau": float(tau),
                                  "delay": float(delay), "h": h, "g": g}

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

    def _filters(self, c, rows):
        """One delay and one bend for the clip, from the known cells."""
        p = self.p
        x = np.where(KNOWN[rows], c * np.conj(PN[rows]), 0)
        k = np.hanning(p.phase_win + 2)[1:-1]
        return max(
            ((t, d, bend(t, d))
             for t in np.arange(-1, 6.1, 0.5) * 1e-3
             for d in np.arange(-1.5, 1.51, 0.25) * 1e-3),
            key=lambda item: np.sum(np.abs(np.convolve(x @ item[2], k, "same")[::max(p.phase_win // 4, 1)]) ** 2),
        )

    def _matched(self, c, e, g, rows, h):
        """Weighed cells as fading.fit() wants them, before the symbols: (a x / v, a^2 / v), turns and filters undone."""
        k = ENERGY * np.sqrt(2 / N_TONES)
        return c * np.conj(PN[rows]) * h * k, (k * g) ** 2 / self._noise(e)

    def _soft_bits(self, m, w, known, ch: Channel) -> np.ndarray:
        z = (2 ** 1.5 * m * np.conj(ch.gain) / (1 + w * ch.unsure))[~known].reshape(len(m), -1)     # data tones, lowest first
        out = np.stack([z.real, z.imag], -1).reshape(len(m), BITS)
        if self.p.erase_nats:
            out[np.abs(out) < self.p.erase_nats] = 0.0
        return out

    def _decode_cells(self, c: np.ndarray, e: np.ndarray, g: np.ndarray, rows: np.ndarray, h: np.ndarray):
        """-> (LLRs, the channel)."""
        self.seen = (c, e, g, rows, h)
        known = KNOWN[rows]
        m, w = self._matched(c, e, g, rows, h)
        ch = fit(np.where(known, m, 0), np.where(known, w, 0))
        return self._soft_bits(m, w, known, ch), ch

    def reread(self, bits: np.ndarray) -> np.ndarray:
        """Read the same cells again with the data as further known cells, up to five times as many. bits [slots, 120]:
        what each bit is expected to be, from -1 to 1 (0: no idea), by anything but the cell itself: a decoded block, or the
        other places the same coded bit was sent in. -> LLRs in nats, like read()."""
        c, e, g, rows, h = self.seen
        known = KNOWN[rows]
        sym = np.ones(known.shape, complex)
        b = np.asarray(bits, float).reshape(-1, 2)
        sym[~known] = (b[:, 0] + 1j * b[:, 1]) / np.sqrt(2)
        m, w = self._matched(c, e, g, rows, h)
        ms, ws = m * np.conj(sym), w * np.abs(sym) ** 2
        return self._soft_bits(m, w, known, fit(ms, ws).without_own(ms, ws))

    def read(self, pcm: np.ndarray, df_hint: float | None = None):
        """-> (LLRs in nats [received slots, 120], first slot's start sample in pcm, info).
        Received slot r covers samples start + 512 r on; its pattern row is (pattern_row + r) mod 64."""
        p = self.p
        y = np.asarray(pcm, float)
        a = analytic(y)
        n = len(y) // SLOT - 2
        # the static's level, read off the quietest slots; floor at ~28 dB SNR so clean takes don't blow up s2
        band = Loudness.BAND
        lev = np.convolve(np.convolve(y, band, "same") ** 2, np.ones(1024) / 1024, "same")[SLOT // 2::SLOT]
        band_e = float(np.sum(band ** 2))
        sigma = float(np.sqrt(np.percentile(lev, 5) / band_e / p.static_pct_ratio))
        rms = float(np.sqrt(np.mean(lev) / band_e))
        self.sigma = sigma = max(sigma, 0.04 * rms)
        self.s2 = 4 * sigma ** 2 * ENERGY + 1e-20
        self.y, self._gains = y, {}
        self._thin = b = thin(a)
        places, peak = self.acquire(b, n, df_hint)
        ways = [self._read_at(a, x, len(y), n) for x in places[:1 if peak >= p.clear_peak else p.doubtful]]
        L, ch, self.seen, where = max(ways, key=lambda way: way[1].evidence)
        self.info = dict(where, acq_peak=float(peak), sigma=sigma, **_about(ch))
        return L, self.info["start"], self.info

    def read_locked(self, pcm: np.ndarray, lock_info: dict):
        """Fast Pass-2 cell correlation reusing Pass 1's lock (df, start, pattern_row, sigma, g, h).
        Skips acquire()/refine() so voice-cleaned audio can be re-read in a fraction of a second."""
        y = np.asarray(pcm, float)
        start = int(lock_info["start"])
        p0 = int(lock_info["pattern_row"])
        df = float(lock_info["df"])
        sigma = float(lock_info["sigma"])
        g = np.asarray(lock_info["g"], float)
        h = np.asarray(lock_info["h"], complex)
        n = len(g)
        self.sigma = sigma
        self.s2 = 4 * sigma ** 2 * ENERGY + 1e-20
        self.y, self._gains = y, {}
        a = analytic(y)
        c_raw = cells(a, df, start, n)
        e = np.abs(c_raw) ** 2
        c = c_raw * g / self._noise(e)
        rows = (p0 + np.arange(n)) % PERIOD
        L, ch = self._decode_cells(c, e, g, rows, h)
        self.info = dict(lock_info, **_about(ch))
        return L, start, self.info


def _same_place(x: tuple[int, int, float], y: tuple[int, int, float]) -> bool:
    turn = PERIOD * SLOT
    apart = ((x[0] - SLOT * x[1]) - (y[0] - SLOT * y[1])) % turn
    return min(apart, turn - apart) <= 64 and abs(x[2] - y[2]) < 2.0


def _about(ch: Channel) -> dict:
    """trust: how loud the hiss is, 1 being what the sender's rule asks for. u: the channel, [slots, tones]."""
    return {
        "trust": float(np.sqrt(np.mean(np.abs(ch.gain) ** 2))),
        "evidence": float(ch.evidence),
        "u": ch.gain,
    }


MIN_EVIDENCE = 36.0         # nats: 80 takes with no hiss in them reached 30 at most, and no message was read under 43


def has_hiss_lock(info: dict | None) -> bool:
    """True when HissReader found a real hiss: its known cells are far better explained by one than by noise."""
    return bool(info) and "df" in info and "start" in info and float(info.get("evidence", 0.0)) >= MIN_EVIDENCE


def bend_phase(f: np.ndarray, tau: float, delay: float) -> np.ndarray:
    """Channel phase phi(f) in radians estimated by HissReader (inverse of bend(tau, delay))."""
    f = np.asarray(f, float)
    x = (f - 1500.0) / 1200.0
    return -2.0 * np.pi * (tau * 1200.0 * x ** 3 / 3.0 + delay * (f - 1500.0))


def reconstruct_pilots(n_samples: int, info: dict) -> np.ndarray:
    """Reconstruct the 15 known hiss pilot tones per slot in the received audio."""
    if not all(k in info for k in ("g", "u", "h", "start", "pattern_row", "df")):
        return np.zeros(n_samples, float)
    start = int(info["start"])
    p0 = int(info["pattern_row"])
    df = float(info["df"])
    h = np.asarray(info["h"], complex)
    g = np.asarray(info["g"], float)
    u = np.asarray(info["u"], complex)
    n_slots = len(g)
    if n_slots == 0:
        return np.zeros(n_samples, float)
    rows = (p0 + np.arange(n_slots)) % PERIOD
    known = KNOWN[rows]                                             # [n_slots, N_TONES]
    amp = np.sqrt(2.0 / N_TONES) * g * PN[rows] * np.conj(h)[None, :] * u
    pad_l = max(0, -start)
    need = pad_l + start + n_slots * SLOT + SYMBOL
    buf_len = max(pad_l + n_samples, need)
    acc = np.zeros(buf_len, complex)
    tone_wf = np.conj(_REF)                                         # [N_TONES, SYMBOL]
    sym_idx = np.arange(SYMBOL)[None, :]
    for i in range(N_TONES):
        rs = np.flatnonzero(known[:, i])
        if not len(rs):
            continue
        # Pilots on a given tone occur every 5 slots (2560 > 768 samples), so symbols never overlap.
        starts = pad_l + start + rs * SLOT + int(START[i])
        acc[starts[:, None] + sym_idx] += amp[rs, i][:, None] * tone_wf[i][None, :]
    a_out = acc[pad_l:pad_l + n_samples]
    if df:
        t = np.arange(n_samples)
        a_out = a_out * np.exp(2j * np.pi * df * (t - start) / SR)
    return np.real(a_out)


def subtract_pilots(pcm: np.ndarray, info: dict | None) -> np.ndarray:
    """Return pcm with the 15 known hiss pilot tones subtracted (no-op if no hiss lock)."""
    x = np.asarray(pcm, float)
    if not has_hiss_lock(info):
        return x
    return x - reconstruct_pilots(len(x), info)


_SIC_DEC = signal.firwin(63, 3300.0, fs=SR)
_SIC_VSMOOTH = np.hanning(161) / np.hanning(161).sum()


def subtract_voice_harmonics(pcm: np.ndarray, info: dict | None, track,
                             lp_ms: float = 64.0, snr_lo_db: float = 2.0,
                             snr_hi_db: float = 6.0) -> np.ndarray:
    """Subtract strong voiced speech harmonics from pcm to reduce co-channel voice-on-hiss
    interference before Pass-2 hiss demodulation.

    Estimates harmonic complex envelopes from pilot-subtracted audio (so known hiss pilots are
    never cancelled) over a ~64 ms Hann smoother, applies a smooth SNR-gated Wiener weight so
    weak/unvoiced bins are untouched, and returns a no-op if there is no hiss lock or voicing."""
    x = np.asarray(pcm, float)
    n = len(x)
    if n < 256 or track is None or not has_hiss_lock(info):
        return x
    vprob = np.asarray(track.vprob, float)
    f0 = np.asarray(track.f0, float)
    f0v = np.where(vprob > 0.5, f0, np.nan)
    ok = np.isfinite(f0v)
    if int(ok.sum()) < 2:
        return x

    df = float(info["df"])
    sigma = float(info["sigma"])
    n8 = n // 2
    t = np.arange(n) / SR
    # Estimate voice harmonics on pilot-subtracted audio so we never cancel known hiss pilots
    x_work = subtract_pilots(x, info)
    xc = analytic(x_work) * np.exp(-2j * np.pi * df * t)
    x8 = signal.fftconvolve(xc, _SIC_DEC, "same")[::2][:n8]

    hop = 160
    tc = np.arange(len(f0v)) * hop + hop // 2
    f0_s = np.interp(np.arange(n), tc[ok], f0v[ok])
    phi8 = (2.0 * np.pi * np.cumsum(f0_s) / SR)[::2][:n8]
    f0_8 = f0_s[::2][:n8]

    v8 = np.repeat(vprob > 0.5, hop // 2)[:n8].astype(float)
    if len(v8) < n8:
        v8 = np.concatenate([v8, np.zeros(n8 - len(v8))])
    v8 = signal.fftconvolve(v8, _SIC_VSMOOTH, "same")
    if not np.any(v8 > 0.3):
        return x

    lp_len = int(round(lp_ms * 8.0)) | 1
    h_lp = np.hanning(lp_len + 2)[1:-1]
    h_lp /= h_lp.sum()
    p_noise = 4.0 * (sigma ** 2) * float(np.sum(h_lp ** 2)) + 1e-20

    f0_min = float(np.percentile(f0_8[v8 > 0.5], 5)) if np.any(v8 > 0.5) else float(np.min(f0_8))
    kmax = min(int(2750.0 / max(f0_min, 65.0)) + 1, 42)
    denom_db = max(snr_hi_db - snr_lo_db, 0.5)

    v_hat8 = np.zeros(n8, complex)
    for k in range(1, kmax + 1):
        fk = k * f0_8
        inb = (fk >= 250.0) & (fk <= 2750.0)
        if not np.any(inb & (v8 > 0.3)):
            continue
        ph = k * phi8
        a_hat = signal.fftconvolve(x8 * np.exp(-1j * ph), h_lp, "same")
        snr_lin = (np.abs(a_hat) ** 2) / p_noise
        snr_db = 10.0 * np.log10(np.maximum(snr_lin, 1e-6))
        gate = np.clip((snr_db - snr_lo_db) / denom_db, 0.0, 1.0)
        wiener = np.clip(1.0 - 1.0 / np.maximum(snr_lin, 1e-6), 0.0, 1.0)
        w = gate * wiener * v8 * inb
        v_hat8 += w * a_hat * np.exp(1j * ph)

    v16_r = signal.resample_poly(v_hat8.real, 2, 1)[:n]
    v16_i = signal.resample_poly(v_hat8.imag, 2, 1)[:n]
    v16 = v16_r + 1j * v16_i
    if len(v16) < n:
        v16 = np.concatenate([v16, np.zeros(n - len(v16), complex)])
    return x - np.real(v16 * np.exp(2j * np.pi * df * t))


def slot_snr_db(y: np.ndarray, start: int, n: int, sigma: float) -> np.ndarray:
    """Voice and hiss over static per slot, 300-2700 Hz, as C3's hiss_reader.slots() gives it."""
    p = np.convolve(np.asarray(y, float), Loudness.BAND, "same")
    p = np.concatenate([np.zeros(-start), p]) if start < 0 else p[start:]
    p = np.concatenate([p, np.zeros(max(0, n * SLOT - len(p)))])[:n * SLOT].reshape(n, SLOT)
    static = 0.3 * sigma ** 2 + 1e-20
    return 10 * np.log10(np.maximum(np.mean(p ** 2, 1) / static - 1, 1e-3))
