"""How the channel moved, over time and over the tones, from cells whose symbol is known.

Short-wave fading is slow (a few tenths of a hertz) and smooth across the band (paths well under a millisecond apart),
so a take has only some 50 to 200 numbers to find, not one for each of its 28,000 cells. The channel is written as a sum
of slowly turning, slightly delayed copies of a steady one, each with a strength that is likely beforehand: strong near
no turning and no delay, weaker further out. The strengths' spreads and the hiss's loudness are the ones that explain the known
cells best (evidence). That gives

- each cell's channel, and how far off it may be: an unsure cell gets small soft bits;
- the evidence: how much better the known cells are explained by a hiss than by noise alone, in nats. It
  tells a found hiss from a chance likeness far better than adding cells up.

SPDX-License-Identifier: MIT
"""
from __future__ import annotations

from dataclasses import dataclass
from functools import lru_cache

import numpy as np

from nascosto.c3_wm_tx.hiss import N_TONES, SLOT, SR, TONES

SLOT_S = SLOT / SR
HZ = TONES * SR / SLOT - 1500.0
MAX_TURN_HZ = 0.6
MAX_DELAY_S = 1.3e-3
PAD = 1.3                       # the copies repeat after this many times the take or the band, so its ends aren't tied together
MIN_PERIOD_S = 8.0
WINDOW = 448                    # longer takes are done in pieces of this many slots
OVERLAP = 64
TURN_SPREADS_HZ = (
    0.012,
    0.03,
    0.07,
    0.15,
    0.3,
)
DELAY_SPREADS_S = (
    0.03e-3,
    0.15e-3,
    0.3e-3,
    0.6e-3,
)
POWERS = (                      # of the channel, 1 being the loudness the sender's rule asks for
    0.02,
    0.06,
    0.18,
    0.5,
    1.2,
)


@dataclass(frozen=True)
class Channel:
    gain: np.ndarray            # [slots, tones], complex; 1 where the hiss is as loud as the sender's rule says
    unsure: np.ndarray          # [slots, tones] its variance
    evidence: float             # nats

    def without_own(self, matched: np.ndarray, weight: np.ndarray) -> "Channel":
        """The same with each cell's own part taken out, so no cell helps to read itself."""
        own = np.clip(weight * self.unsure, 0.0, 0.95)
        return Channel((self.gain - self.unsure * matched) / (1 - own), self.unsure / (1 - own), self.evidence)


@lru_cache(maxsize=4)
def _basis(n: int):
    period = max(n * SLOT_S * PAD, MIN_PERIOD_S)
    band = N_TONES * SR / SLOT * PAD
    kt, kf = int(np.ceil(MAX_TURN_HZ * period)), int(np.ceil(MAX_DELAY_S * band))
    turns, delays = np.arange(-kt, kt + 1) / period, np.arange(-kf, kf + 1) / band
    t = np.arange(n) * SLOT_S
    a, b = np.exp(2j * np.pi * np.outer(t, turns)), np.exp(2j * np.pi * np.outer(HZ, delays))
    # products of two copies depend only on how far apart they are
    a_lag = np.exp(2j * np.pi * np.outer(np.arange(-2 * kt, 2 * kt + 1) / period, t))
    b_lag = np.exp(2j * np.pi * np.outer(HZ, np.arange(-2 * kf, 2 * kf + 1) / band))
    i, j = (v.ravel() for v in np.meshgrid(np.arange(2 * kt + 1), np.arange(2 * kf + 1), indexing="ij"))
    return turns, delays, a, b, a_lag, b_lag, (i[None] - i[:, None] + 2 * kt, j[None] - j[:, None] + 2 * kf)


def _likely(x: np.ndarray, spread: float) -> np.ndarray:
    p = np.exp(-0.5 * (x / spread) ** 2) + 1e-6
    return p / p.sum()


def _fit(matched: np.ndarray, weight: np.ndarray) -> Channel:
    turns, delays, a, b, a_lag, b_lag, lag = _basis(len(matched))
    gram = (a_lag @ weight @ b_lag)[lag]
    pull = (a.conj().T @ matched @ b.conj()).ravel()
    best = None
    for spread_t in TURN_SPREADS_HZ:
        for spread_d in DELAY_SPREADS_S:
            r = np.sqrt(np.outer(_likely(turns, spread_t), _likely(delays, spread_d)).ravel())
            e, v = np.linalg.eigh(gram * r[:, None] * r[None])
            e = np.maximum(e, 0.0)
            q = np.abs(v.conj().T @ (r * pull)) ** 2
            for power in POWERS:
                evidence = float(np.sum(q * power / (1 + power * e)) - np.sum(np.log1p(power * e)))
                if best is None or evidence > best[0]:
                    best = evidence, power, r, e, v
    evidence, power, r, e, v = best
    root = r[:, None] * v * np.sqrt(power / (1 + power * e))            # root root^H: the numbers' covariance
    shape = len(turns), len(delays)
    gain = a @ (root @ (root.conj().T @ pull)).reshape(shape) @ b.T
    x = np.tensordot(a, root.reshape(*shape, -1), (1, 0))               # [slot, delay, number]
    cov = x @ x.conj().transpose(0, 2, 1)
    unsure = np.einsum("tjl,fj,fl->tf", cov, b, b.conj(), optimize=True).real
    return Channel(gain, np.maximum(unsure, 0.0), evidence)


def fit(matched: np.ndarray, weight: np.ndarray) -> Channel:
    """Both [slots, tones], 0 where nothing is known of a cell's symbol s. With a cell received as x = a h s + noise of
    variance v, a its expected loudness and h the channel: matched = a conj(s) x / v, weight = |a s|^2 / v."""
    n = len(matched)
    if n <= WINDOW:
        return _fit(matched, weight)
    step = WINDOW - 2 * OVERLAP
    starts = list(range(0, n - WINDOW, step)) + [n - WINDOW]
    gain, unsure, evidence = np.empty((n, N_TONES), complex), np.empty((n, N_TONES)), 0.0
    for k, at in enumerate(starts):
        part = _fit(matched[at:at + WINDOW], weight[at:at + WINDOW])
        skip = 0 if k == 0 else OVERLAP
        gain[at + skip:at + WINDOW] = part.gain[skip:]
        unsure[at + skip:at + WINDOW] = part.unsure[skip:]
        evidence = max(evidence, part.evidence)
    return Channel(gain, unsure, evidence)
