"""Polar code with a batched successive-cancellation list decoder, for the hiss's short, very weak blocks.

At 1 to 3 dB below what the convolutional code (conv.py) needs, it delivers the same blocks: the
decoder keeps `width` guesses alive to the end, and the block's CRC picks the right one.

The code has N coded bits, and the information goes on the most reliable of its N inputs. Their order is
the polarization weight (sum of 2^(j/4) over the set bits j of the input's index), which needs no table.
Every array has a leading batch axis. Soft values above 0 favour 1.
SPDX-License-Identifier: MIT
"""
from __future__ import annotations

import numpy as np


def info_set(n: int, k: int) -> np.ndarray:
    """The k most reliable of n inputs, in rising order. Ties can't happen up to n = 2^16 or so."""
    i = np.arange(n)
    weight = sum(((i >> j) & 1) * 2.0 ** (j / 4) for j in range(n.bit_length() - 1))
    return np.sort(np.argsort(weight, kind="stable")[n - k:])


def encode(info: np.ndarray, n: int) -> np.ndarray:
    """(batch, k) information bits -> (batch, n) coded bits."""
    x = np.zeros((len(info), n), np.uint8)
    x[:, info_set(n, info.shape[1])] = info
    half = 1
    while half < n:
        y = x.reshape(len(x), n // (2 * half), 2 * half)
        y[:, :, :half] ^= y[:, :, half:]
        half *= 2
    return x


def decode(soft: np.ndarray, k: int, width: int = 32) -> np.ndarray:
    """(batch, n) soft values -> (batch, up to width, k) information bits, the likeliest first.

    Level s of the decoder's tree works on groups of 2^s: `llr[s]` is what is believed of the group being
    decoded, `left[s]` the bits already decided for its left neighbour. Inside, above 0 favours 0."""
    batch, n = soft.shape
    m, rows = n.bit_length() - 1, np.arange(batch)[:, None]
    is_info = np.zeros(n, bool)
    is_info[info_set(n, k)] = True
    llr: list = [None] * m + [-soft[:, None, :].astype(np.float32)]
    left: list = [None] * m
    cost = np.zeros((batch, 1), np.float32)
    out = np.zeros((batch, 1, k), np.uint8)
    done = 0
    for i in range(n):
        top = m
        if i:                                                   # go up to where this input's branch turns right,
            top = (i & -i).bit_length() - 1
            a, b = np.split(llr[top + 1], 2, axis=2)
            llr[top] = b + (1 - 2 * left[top].astype(np.float32)) * a
        for s in range(top - 1, -1, -1):                        # and down its left edge
            a, b = np.split(llr[s + 1], 2, axis=2)
            llr[s] = np.sign(a) * np.sign(b) * np.minimum(np.abs(a), np.abs(b))
        d = llr[0][:, :, 0]
        if not is_info[i]:
            cost = cost + np.maximum(-d, 0)
            bit = np.zeros(d.shape, np.uint8)
        else:
            paths = d.shape[1]
            both = np.concatenate([cost + np.maximum(-d, 0), cost + np.maximum(d, 0)], 1)       # as 0, as 1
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
