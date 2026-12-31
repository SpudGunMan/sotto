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
    fading = "auto"            # "auto" | True | False: sub-band time+freq carrier phase tracking
    fading_win_t = 41          # slots for sub-band fading time smoother
    fading_win_f = 25          # tones for sub-band fading frequency smoother
    fading_auto_margin = 1.02  # LOO pilot coherence ratio required to enable sub-band in "auto" mode
    static_pct_ratio = 0.8     # the 5th percentile of slot level over the static's own level
    gain = 1.7                 # on the LLRs after MRC LOO scaling (Bayes-optimal peak across 0-6 dB AWGN & fading)
    reread_wins = (            # smoothers reread() picks from: slots, tones (None: all of them)
        (61, None),
        (41, 25),
        (21, 25),
        (21, 13),
        (11, 25),
    )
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


def bend(tau: float, delay: float) -> np.ndarray:
    """What undoes a delay, and a filter whose delay grows as the square of the distance from 1500 Hz."""
    return np.exp(2j * np.pi * (tau * 1200 * X ** 3 / 3 + delay * (F - 1500)))


USUAL = np.stack([bend(t, d) for t in (0, 1.5e-3, 3e-3, 4.5e-3) for d in (-0.6e-3, 0, 0.6e-3)], 1)


def shapes(delays_s, taus=(0, 1.5e-3, 3e-3, 4.5e-3)) -> np.ndarray:
    return np.stack([bend(t, d) for t in taus for d in delays_s], 1)


# a slot start up to 32 samples out is a delay of up to 2 ms
ACQ_SHAPES = shapes(np.arange(-32, 33, 4) / SR)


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
        a = a.astype(np.complex64)      # plenty for a search, and twice as fast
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

    def _decode_cells(self, c: np.ndarray, e: np.ndarray, g: np.ndarray,
                      rows: np.ndarray, h: np.ndarray):
        """Carrier phase + local amplitude (MRC) tracking with LOO auto-selection and LLR scaling."""
        p = self.p
        s2 = self.s2
        self.seen = (c, e, g, rows, h)
        n = len(c)
        known = KNOWN[rows]
        c_dn = c * np.conj(PN[rows])
        xh = np.where(known, c_dn, 0) * h
        amp = g * ENERGY * np.sqrt(2 / N_TONES)
        w_exp = amp * g / (s2 + e ** 2 / (e + 3 * s2))
        w_exp_k = np.where(known, w_exp, 0.0)
        u, c_loo, fading_active, pilot_z = _carrier_phase_and_trust(xh, known, p)
        # Local complex channel gain (MRC): preserves time-varying and sub-band fading amplitude
        if fading_active:
            w_sm, sw = _smooth_real(w_exp_k, p.fading_win_t, p.fading_win_f)
            u_2d = u
        else:
            w_sm, sw = _smooth_real(w_exp_k, p.phase_win, None)
            u_2d = u[:, None]
        h_loc = _clip_mag(u_2d / (w_sm + 1e-20), 2.5)
        h_loo = _clip_mag((u_2d - sw * xh) / np.maximum(w_sm - sw * w_exp_k, 1e-20), 2.5)
        trust = float(np.sum(c_loo[known]) / (np.sum(w_exp[known]) + 1e-20))
        num = float(np.sum((xh * np.conj(h_loo)).real[known]))
        den = float(np.sum((np.abs(h_loo) ** 2 * w_exp)[known])) + 1e-20
        # Shrink MRC scale smoothly when pilot evidence is weak (unmarked speech / noise)
        mrc_scale = float(np.clip(num / den, 0.02, 2.0))
        if pilot_z < 4.5:
            mrc_scale = min(mrc_scale, float(np.clip(trust, 0.02, 1.5)))
        c = c_dn * h * np.conj(h_loc) * (2 ** 1.5 * ENERGY * np.sqrt(2 / N_TONES) * mrc_scale * p.gain)
        v = c[~known].reshape(n, -1)                                    # data tones, lowest first
        L = np.stack([v.real, v.imag], -1).reshape(n, BITS)
        if p.erase_nats:
            L[np.abs(L) < p.erase_nats] = 0.0
        self.cells, self.known = c, known
        return L, u, trust, fading_active, pilot_z

    def reread(self, bits: np.ndarray) -> np.ndarray:
        """Read the same cells again with the data as further known cells, five times as many. bits [slots, 120]: what each
        bit is expected to be, from -1 to 1 (0: no idea). Blocks that C2 has decoded are sure, the rest can be
        tanh(LLR / 2). No cell helps to read itself. -> LLRs in nats, like read()."""
        p, s2 = self.p, self.s2
        c, e, g, rows, h = self.seen
        n, known = len(c), KNOWN[rows]
        sym = np.ones(known.shape, complex)
        b = np.asarray(bits, float).reshape(-1, 2)
        sym[~known] = (b[:, 0] + 1j * b[:, 1]) / np.sqrt(2)
        c_dn = c * np.conj(PN[rows]) * h
        power = np.abs(sym) ** 2
        firm = power > 0.9
        xh = c_dn * np.conj(sym)
        amp = g * ENERGY * np.sqrt(2 / N_TONES)
        w = amp * g / (s2 + e ** 2 / (e + 3 * s2)) * power
        best = None
        for win_t, win_f in p.reread_wins:
            u, sw = _smooth_phase(xh, win_t, win_f)
            u = u - sw * xh
            score = float(np.sum((xh * np.conj(u / (np.abs(u) + 1e-20))).real[firm]))
            if best is None or score > best[0]:
                best = (score, win_t, win_f, u)
        _, win_t, win_f, u = best
        w_sm, sw = _smooth_real(w, win_t, win_f)
        h_loo = _clip_mag(u / np.maximum(w_sm - sw * w, 1e-20), 2.5)
        num = float(np.sum((xh * np.conj(h_loo)).real[firm]))
        den = float(np.sum((np.abs(h_loo) ** 2 * w)[firm])) + 1e-20
        scale = float(np.clip(num / den, 0.02, 2.0))
        self.reread_win = (win_t, win_f)
        v = (c_dn * np.conj(h_loo) * (2 ** 1.5 * ENERGY * np.sqrt(2 / N_TONES) * scale * p.gain))[~known].reshape(n, -1)
        return np.stack([v.real, v.imag], -1).reshape(n, BITS)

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
        start, p0, df, peak = self.acquire(a, n, df_hint)
        start, df = self.refine(a, start, p0, df, n)
        if start > SLOT // 2:                      # slot 0 as close to the first sample as it gets
            start -= SLOT
            p0 = (p0 - 1) % PERIOD
        n = (len(y) - start - SYMBOL) // SLOT
        rows = (p0 + np.arange(n)) % PERIOD
        known = KNOWN[rows]
        c, e, g = self.weighed(a, y, df, start, n)
        x = np.where(known, c * np.conj(PN[rows]), 0)
        # filters: one delay and one bend for the clip; then the carrier phase as it moves
        k = np.hanning(p.phase_win + 2)[1:-1]
        tau, delay, h = max(
            ((t, d, bend(t, d))
             for t in np.arange(-1, 6.1, 0.5) * 1e-3
             for d in np.arange(-1.5, 1.51, 0.25) * 1e-3),
            key=lambda item: np.sum(np.abs(np.convolve(x @ item[2], k, "same")[::max(p.phase_win // 4, 1)]) ** 2),
        )
        L, u, trust, fading_active, pilot_z = self._decode_cells(c, e, g, rows, h)
        self.info = {"start": int(start), "pattern_row": int(p0), "df": float(df), "acq_peak": float(peak),
                     "sigma": sigma, "trust": float(trust), "pilot_z": float(pilot_z),
                     "fading_active": bool(fading_active),
                     "tau": float(tau), "delay": float(delay), "h": h, "g": g, "u": u}
        return L, int(start), self.info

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
        self.s2 = s2 = 4 * sigma ** 2 * ENERGY + 1e-20
        self.y, self._gains = y, {}
        a = analytic(y)
        c_raw = cells(a, df, start, n)
        e = np.abs(c_raw) ** 2
        c = c_raw * g / (s2 + e ** 2 / (e + 3 * s2))
        rows = (p0 + np.arange(n)) % PERIOD
        L, u, trust, fading_active, pilot_z = self._decode_cells(c, e, g, rows, h)
        self.info = dict(lock_info)
        self.info.update({"trust": float(trust), "pilot_z": float(pilot_z),
                          "fading_active": bool(fading_active), "u": u})
        return L, start, self.info


def _clip_mag(z: np.ndarray, hi: float) -> np.ndarray:
    mag = np.abs(z)
    return z * (np.minimum(mag, hi) / (mag + 1e-20))


def _smooth_real(w: np.ndarray, win_t: int, win_f: int | None) -> tuple[np.ndarray, float]:
    """Smooth real expected pilot weights with the same kernel as _smooth_phase."""
    kt = np.hanning(win_t + 2)[1:-1]
    if win_f is None:
        s = np.convolve(w.sum(1), kt, "same")[:, None]
        self_w = float(kt[len(kt) // 2])
    else:
        wf = np.hanning(win_f + 2)[1:-1]
        wt = np.stack([np.convolve(v, kt, "same") for v in w.T], 1)
        s = np.stack([np.convolve(v, wf, "same") for v in wt])
        self_w = float(kt[len(kt) // 2] * wf[len(wf) // 2])
    return s, self_w


def _smooth_phase(xh: np.ndarray, win_t: int, win_f: int | None) -> tuple[np.ndarray, float]:
    """Smooth complex pilot correlations over time (and optionally frequency). Returns (u, self_weight)."""
    kt = np.hanning(win_t + 2)[1:-1]
    if win_f is None:
        u = np.convolve(xh.sum(1), kt, "same")[:, None]
        self_w = float(kt[len(kt) // 2])
    else:
        wf = np.hanning(win_f + 2)[1:-1]
        ut = np.stack([np.convolve(v, kt, "same") for v in xh.T], 1)
        u = np.stack([np.convolve(v, wf, "same") for v in ut])
        self_w = float(kt[len(kt) // 2] * wf[len(wf) // 2])
    return u, self_w


def _pilot_z(c_loo: np.ndarray, known: np.ndarray) -> float:
    vals = c_loo[known]
    return float(np.sum(vals) / (np.sqrt(np.sum(vals ** 2)) + 1e-20))


def _carrier_phase_and_trust(xh: np.ndarray, known: np.ndarray, p: HissParams):
    """Select wideband vs sub-band carrier phase tracker via leave-one-out pilot coherence.
    Returns (u [n] or [n, N_TONES], c_loo_real [n, N_TONES], fading_active, pilot_z)."""
    mode = p.fading
    if mode in (False, "none"):
        uw, sw = _smooth_phase(xh, p.phase_win, None)
        uw_loo = uw - sw * xh
        cw_loo = (xh * np.conj(uw_loo / (np.abs(uw_loo) + 1e-20))).real
        return uw[:, 0], cw_loo, False, _pilot_z(cw_loo, known)
    if mode is True:
        us, ss = _smooth_phase(xh, p.fading_win_t, p.fading_win_f)
        us_loo = us - ss * xh
        cs_loo = (xh * np.conj(us_loo / (np.abs(us_loo) + 1e-20))).real
        return us, cs_loo, True, _pilot_z(cs_loo, known)
    # "auto": compare out-of-sample (LOO) pilot real correlation of wideband vs sub-band
    uw, sw = _smooth_phase(xh, p.phase_win, None)
    uw_loo = uw - sw * xh
    cw_loo = (xh * np.conj(uw_loo / (np.abs(uw_loo) + 1e-20))).real
    sc_w = float(np.sum(cw_loo[known]))

    us, ss = _smooth_phase(xh, p.fading_win_t, p.fading_win_f)
    us_loo = us - ss * xh
    cs_loo = (xh * np.conj(us_loo / (np.abs(us_loo) + 1e-20))).real
    sc_s = float(np.sum(cs_loo[known]))

    if sc_s > p.fading_auto_margin * sc_w and sc_s > 0.0:
        return us, cs_loo, True, _pilot_z(cs_loo, known)
    return uw[:, 0], cw_loo, False, _pilot_z(cw_loo, known)


def has_hiss_lock(info: dict | None) -> bool:
    """True when HissReader found a real hiss signal (strong acquisition peak or refined LOO pilot z-score)."""
    if not info or "df" not in info or "start" not in info:
        return False
    peak = float(info.get("acq_peak", 0.0))
    trust = float(info.get("trust", 0.0))
    pz = float(info.get("pilot_z", 0.0))
    return (peak >= 2.9 or (peak >= 2.35 and pz >= 6.0)) and trust > 0.05


def bend_phase(f: np.ndarray, tau: float, delay: float) -> np.ndarray:
    """Channel phase phi(f) in radians estimated by HissReader (inverse of bend(tau, delay))."""
    f = np.asarray(f, float)
    x = (f - 1500.0) / 1200.0
    return -2.0 * np.pi * (tau * 1200.0 * x ** 3 / 3.0 + delay * (f - 1500.0))


def reconstruct_pilots(n_samples: int, info: dict) -> np.ndarray:
    """Reconstruct the 15 known hiss pilot tones per slot in the received audio."""
    trust = float(np.clip(info.get("trust", 0.0), 0.0, 1.5))
    if trust <= 0.0 or not all(k in info for k in ("g", "u", "h", "start", "pattern_row", "df")):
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
    u_unit = u / (np.abs(u) + 1e-20)                                # [n_slots] or [n_slots, N_TONES]
    if u_unit.ndim == 1:
        u_unit = u_unit[:, None]
    amp = (trust * np.sqrt(2.0 / N_TONES)) * g * PN[rows] * np.conj(h)[None, :] * u_unit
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
