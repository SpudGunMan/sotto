"""Streaming pitch and voicing, for the embedder and the loopback reader. numpy only.

Each 10 ms frame scores every candidate pitch twice and adds the scores:

- a comb over the flattened spectrum: energy at the harmonics counts for the pitch, energy half-way
  between them counts against it, which rules out half and double the pitch;
- the correlation of the waveform with itself one period later, which tells voiced from unvoiced.

A fixed-lag Viterbi search over pitch and "unvoiced" then settles each frame.

Audio is 8 kHz; frame n is centred on sample 80 n. SPDX-License-Identifier: MIT
"""
from __future__ import annotations

import numpy as np

FS = 8000
HOP = 80
FMIN, FMAX = 65.0, 420.0
STEP = 0.0125                      # log pitch grid
NFFT = 1024
WINDOWS = ((480, 95.0), (320, 150.0), (200, 260.0))   # samples, the pitch each suits best
CORR_WIN = 200                     # samples correlated (25 ms)
FLAT = 26                          # FFT bins either side in the envelope that is divided out
LAG = 6                            # frames a decision waits (60 ms)
REACH = 240                        # samples needed after a frame's centre

F = FMIN * np.exp(STEP * np.arange(int(np.log(FMAX / FMIN) / STEP) + 1))


class PitchTracker:
    """push(x) takes 8 kHz audio whose useful band is lo..hi Hz; decided() returns the frames
    settled since the last call as (f0 Hz, voiced)."""

    unvoiced = 0.50                # score of the unvoiced state
    corr = 0.5                     # weight of the correlation against the comb
    move = 2.0                     # cost per unit of log pitch change between frames
    switch = 0.10                  # cost of turning voicing on or off
    floor_db = -38.0               # frames this far below the recent peak level are unvoiced

    def __init__(self, lo: float = 60.0, hi: float = 3000.0) -> None:
        fb = np.arange(NFFT // 2 + 1) * FS / NFFT
        self.band = ((fb >= lo) & (fb <= hi)).astype(float)
        i = np.arange(len(fb))
        self.ea, self.eb = np.maximum(i - FLAT, 0), np.minimum(i + FLAT + 1, len(fb))
        m = np.concatenate([[0.0], np.cumsum(self.band)])
        self.en = np.maximum(m[self.eb] - m[self.ea], 1)
        self.win = [np.hanning(n + 1)[:-1] for n, _ in WINDOWS]
        self.win = [w / np.sqrt(np.sum(w * w)) for w in self.win]

        q = fb[None, :] / F[:, None]
        comb = np.cos(2 * np.pi * q) * np.where(q < 0.75, 0.5, 1.0) * (q > 0.25)
        comb *= self.band / np.sqrt(np.maximum(fb, 60.0))
        comb /= np.sqrt(np.sum(np.maximum(comb, 0) ** 2, 1, keepdims=True))
        pos = np.interp(np.log(F), np.log([w[1] for w in WINDOWS]), np.arange(len(WINDOWS)))
        self.combs = [comb * np.maximum(0, 1 - np.abs(pos - j))[:, None]
                      for j in range(len(WINDOWS))]

        lag = FS / F
        lags = np.arange(int(lag.min()) - 2, int(lag.max()) + 4)
        self.ia = (-((CORR_WIN + lags) // 2))[:, None] + np.arange(CORR_WIN)[None, :]
        self.ib = self.ia + lags[:, None]         # both windows centred on the frame together
        k = np.floor(lag).astype(int)
        u = lag - k                               # Catmull-Rom from whole lags to the pitch grid
        self.ci = (k - lags[0])[:, None] + np.arange(-1, 3)[None, :]
        self.cw = 0.5 * np.stack([-u + 2 * u**2 - u**3, 2 - 5 * u**2 + 3 * u**3,
                                  u + 4 * u**2 - 3 * u**3, -u**2 + u**3], 1)

        lf = np.log(F)
        self.trans = self.move * np.abs(lf[:, None] - lf[None, :])
        self.buf = np.zeros(REACH)                # starts at sample -REACH
        self.start = -REACH
        self.frame = 0
        self.peak = 1e-9
        self.score: np.ndarray | None = None      # best path score per state, unvoiced last
        self.hist: list[tuple[np.ndarray, np.ndarray]] = []   # (back pointers, pitch scores)
        self.out: list[tuple[float, bool]] = []

    def push(self, x: np.ndarray) -> None:
        self.buf = np.concatenate([self.buf, np.asarray(x, float)])
        while self.frame * HOP + REACH <= self.start + len(self.buf):
            self._step(self.frame * HOP - self.start)
            self.frame += 1
        cut = self.frame * HOP - REACH - self.start
        if cut > 0:
            self.buf = self.buf[cut:]
            self.start += cut

    def decided(self) -> list[tuple[float, bool]]:
        out, self.out = self.out, []
        return out

    def flush(self) -> None:
        """The audio ended: settle every frame still waiting."""
        if self.hist:
            self._decide(len(self.hist))

    def _frame_scores(self, c: int) -> tuple[np.ndarray, float]:
        """Score per candidate pitch and the frame's level, centred on buffer sample c."""
        r = np.zeros(len(F))
        level = 0.0
        for w, comb in zip(self.win, self.combs):
            h = len(w) // 2
            p = np.abs(np.fft.rfft(self.buf[c - h:c + h] * w, NFFT)) * self.band
            level = max(level, float(np.sum(p * p)) / NFFT)
            q = np.concatenate([[0.0], np.cumsum(p)])
            env = (q[self.eb] - q[self.ea]) / self.en
            g = p / (env + 1e-3 * env.max() + 1e-12)
            r += comb @ (g / np.sqrt(np.sum(g * g) + 1e-12))
        a, b = self.buf[self.ia + c], self.buf[self.ib + c]
        rho = np.sum(a * b, 1) / np.sqrt(np.sum(a * a, 1) * np.sum(b * b, 1) + 1e-8)
        return r + self.corr * np.sum(rho[self.ci] * self.cw, 1), level

    def _step(self, c: int) -> None:
        r, level = self._frame_scores(c)
        self.peak = max(self.peak * 0.9977, level)            # falls 1 dB per second
        loud = level > self.peak * 10 ** (self.floor_db / 10) and level > 1e-9
        emit = np.append(r if loud else np.full(len(r), -1.0), self.unvoiced)
        n = len(F)
        if self.score is None:
            self.score, bp = emit, np.arange(n + 1)
        else:
            s = self.score
            cand = s[:n][None, :] - self.trans
            bp = np.empty(n + 1, int)
            bp[:n] = cand.argmax(1)
            stay = cand[np.arange(n), bp[:n]]
            on = s[n] - self.switch
            bp[:n][stay < on] = n
            top = int(s[:n].argmax())
            off = s[top] - self.switch
            bp[n] = n if s[n] >= off else top
            self.score = emit + np.append(np.maximum(stay, on), max(s[n], off))
            self.score -= self.score.max()
        self.hist.append((bp, r))
        if len(self.hist) > LAG:
            self._decide(1)

    def _decide(self, count: int) -> None:
        """Trace back from the best state now and settle the oldest `count` frames."""
        s = int(self.score.argmax())
        path = [s]
        for bp, _ in reversed(self.hist[1:]):
            s = int(bp[s])
            path.append(s)
        path.reverse()
        for i in range(count):
            self.out.append(_refine(path[i], self.hist[i][1]))
        del self.hist[:count]


def _refine(s: int, r: np.ndarray) -> tuple[float, bool]:
    """State -> (pitch at the top of the parabola through its score, voiced)."""
    n = len(F)
    if s == n:
        return 0.0, False
    f = F[s]
    if 0 < s < n - 1:
        d = r[s - 1] - 2 * r[s] + r[s + 1]
        if d < 0:
            f *= np.exp(STEP * float(np.clip((r[s - 1] - r[s + 1]) / (2 * d), -1, 1)))
    return float(f), True
