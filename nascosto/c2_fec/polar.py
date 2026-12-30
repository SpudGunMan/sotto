"""Polar code with a batched successive-cancellation list decoder, for the hiss's short, very weak blocks.

At 1 to 3 dB below what the convolutional code (conv.py) needs, it delivers the same blocks: the
decoder keeps `width` guesses alive to the end, and the block's CRC picks the right one.

The code has N coded bits (512, 1024 or 2048 here, any power of two works), and the information goes on
the most reliable of its N inputs. Their order is by default the polarization weight (sum of 2^(j/4) over
the set bits j of the input's index), which needs no table; `info_set(..., design_db=x)` orders them by
Gaussian-approximation density evolution at a design Es/N0 of x dB per coded bit instead, which is tuned
for low rates and the SNR the code actually works at.

The decoder's check-node rule is unnormalized min-sum by default ("minsum", as it always was); "scaled"
multiplies it by `alpha` (0.75 to 0.85 is the usual range) and "boxplus" is the exact rule,
2 atanh(tanh(a/2) tanh(b/2)), with the exact path metric too. The exact rule wants soft values in nats.
Every array has a leading batch axis. Soft values above 0 favour 1.
SPDX-License-Identifier: MIT
"""
from __future__ import annotations

from functools import lru_cache

import numpy as np

KERNELS = ("minsum", "scaled", "boxplus")


def stride(n: int) -> int:
    """The place-to-place step of a golden-ratio interleaver over n coded bits: n / golden ratio, made
    coprime with n. 317 for n = 512, 633 for 1024, 1265 for 2048."""
    s = round(n * 0.6180339887)
    while np.gcd(s, n) != 1:
        s += 1
    return int(s)


def _phi(x: np.ndarray) -> np.ndarray:
    """3-piece monotonic Gaussian approximation: 1 - E[tanh(L/2)] for L ~ N(x, 2x)."""
    x = np.asarray(x, float)
    out = np.ones_like(x)
    s = (x > 0) & (x <= 0.867861)
    out[s] = np.exp(0.0564 * x[s] ** 2 - 0.48560 * x[s])
    lo = (x > 0.867861) & (x < 10)
    out[lo] = np.exp(-0.4527 * x[lo] ** 0.86 + 0.0218)
    hi = x >= 10
    out[hi] = np.sqrt(np.pi / x[hi]) * np.exp(-x[hi] / 4) * (1 - 10 / (7 * x[hi]))
    return out


_GRID = np.concatenate([[0.0], np.geomspace(1e-6, 2e4, 6000)])
_PHI_GRID = np.minimum.accumulate(_phi(_GRID))             # falls monotonically from 1 to 0


def _phi_inv(y: np.ndarray) -> np.ndarray:
    return np.interp(-np.asarray(y, float), -_PHI_GRID, _GRID)


def ga_means(n: int, design_db: float) -> np.ndarray:
    """Mean LLR of each of the n inputs after SC decoding, by the Gaussian approximation, for coded bits
    received at Es/N0 = design_db (mean LLR 4 Es/N0). The input's index bits, highest first, are the
    check (0) and variable (1) nodes on its way from the channel."""
    m = np.array([4 * 10 ** (design_db / 10)])
    for _ in range(n.bit_length() - 1):
        f = _phi_inv(1 - (1 - _phi(m)) ** 2)
        m = np.stack([f, 2 * m], 1).ravel()                 # the newest node is the index's lowest bit
    return m


@lru_cache(maxsize=64)
def _info_set(n: int, k: int, design_db: float | None) -> np.ndarray:
    i = np.arange(n)
    if design_db is None:
        weight = sum(((i >> j) & 1) * 2.0 ** (j / 4) for j in range(n.bit_length() - 1))
    else:
        weight = ga_means(n, design_db) + 1e-9 * sum(((i >> j) & 1) * 2.0 ** (j / 4) for j in range(n.bit_length() - 1))
    s = np.sort(np.argsort(weight, kind="stable")[n - k:])
    s.flags.writeable = False
    return s


def info_set(n: int, k: int, design_db: float | None = None) -> np.ndarray:
    """The k most reliable of n inputs, in rising order. Ties can't happen up to n = 2^16 or so.
    design_db None: polarization weight; a number: Gaussian approximation at that Es/N0 per coded bit."""
    return _info_set(int(n), int(k), None if design_db is None else float(design_db))


def encode(info: np.ndarray, n: int, design_db: float | None = None) -> np.ndarray:
    """(batch, k) information bits -> (batch, n) coded bits."""
    x = np.zeros((len(info), n), np.uint8)
    x[:, info_set(n, info.shape[1], design_db)] = info
    half = 1
    while half < n:
        y = x.reshape(len(x), n // (2 * half), 2 * half)
        y[:, :, :half] ^= y[:, :, half:]
        half *= 2
    return x


def _check(a: np.ndarray, b: np.ndarray, kernel: str, alpha: float) -> np.ndarray:
    m = np.sign(a) * np.sign(b) * np.minimum(np.abs(a), np.abs(b))
    if kernel == "minsum":
        return m
    if kernel == "scaled":
        return np.float32(alpha) * m
    # exact: min-sum plus its two correction terms
    return m + np.log1p(np.exp(-np.abs(a + b))) - np.log1p(np.exp(-np.abs(a - b)))


def decode(soft: np.ndarray, k: int, width: int = 32, kernel: str = "minsum", alpha: float = 0.8,
           design_db: float | None = None) -> np.ndarray:
    """(batch, n) soft values -> (batch, up to width, k) information bits, the likeliest first.

    Level s of the decoder's tree works on groups of 2^s: `llr[s]` is what is believed of the group being
    decoded, `left[s]` the bits already decided for its left neighbour. Inside, above 0 favours 0.
    kernel: "minsum" (default), "scaled" (times alpha) or "boxplus" (exact). design_db: as info_set."""
    if kernel not in KERNELS:
        raise ValueError(f"kernel must be one of {KERNELS}: {kernel}")
    batch, n = soft.shape
    m, rows = n.bit_length() - 1, np.arange(batch)[:, None]
    is_info = np.zeros(n, bool)
    is_info[info_set(n, k, design_db)] = True
    exact = kernel == "boxplus"
    dt = np.float32
    llr: list = [None] * m + [-soft[:, None, :].astype(dt)]
    left: list = [None] * m
    cost = np.zeros((batch, 1), dt)
    out = np.zeros((batch, 1, k), np.uint8)
    pen = (lambda d: np.logaddexp(np.float32(0), d)) if exact else (lambda d: np.maximum(d, np.float32(0)))     # cost of deciding against d
    done = 0
    for i in range(n):
        top = m
        if i:                                                   # go up to where this input's branch turns right,
            top = (i & -i).bit_length() - 1
            a, b = np.split(llr[top + 1], 2, axis=2)
            llr[top] = b + (1 - 2 * left[top].astype(dt)) * a
        for s in range(top - 1, -1, -1):                        # and down its left edge
            a, b = np.split(llr[s + 1], 2, axis=2)
            llr[s] = _check(a, b, kernel, alpha)
        d = llr[0][:, :, 0]
        if not is_info[i]:
            cost = cost + pen(-d)
            bit = np.zeros(d.shape, np.uint8)
        else:
            paths = d.shape[1]
            both = np.concatenate([cost + pen(-d), cost + pen(d)], 1)       # as 0, as 1
            pick = (np.argpartition(both, width - 1, axis=1)[:, :width] if 2 * paths > width else
                    np.broadcast_to(np.arange(2 * paths), both.shape))
            cost, parent = np.take_along_axis(both, pick, 1), pick % paths
            bit = (pick >= paths).astype(np.uint8)
            out = out[rows, parent]
            out[:, :, done] = bit
            done += 1
            llr = [v if v is None or v.shape[1] == 1 and s == m else v[rows, parent] for s, v in enumerate(llr)]
            left = [v if v is None else v[rows, parent] for v in left]
        x, s = bit[:, :, None], 0
        while i >> s & 1:
            x = np.concatenate([left[s] ^ x, x], 2)
            s += 1
        if s < m:
            left[s] = x
    order = np.argsort(cost, axis=1, kind="stable")
    return out[rows, order]
