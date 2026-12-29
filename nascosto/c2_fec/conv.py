"""Tail-biting K=7 convolutional code, rate-1/4 mother, with a batched soft Viterbi decoder.

The first three generators and the bit order are modem/fec.py's (133, 171, 165 octal), so its
first two streams are the usual rate-1/2 code. The fourth (135) keeps the free distance at 20,
the most a K=7 rate-1/4 code can have. framing.py decides which mother bits are sent, and any
bit the receiver did not hear enters the decoder as 0.

Tail-biting: the register starts in the state it will end in, so a short block pays no six-bit
tail. The decoder goes round the block twice, the second time starting from the path metrics the
first round ended with, and prefers paths that start and end in the same state.

Every array has a leading batch axis: a receiver looking for block starts decodes many
hypotheses, and the benches decode thousands of blocks, with the same code.
SPDX-License-Identifier: MIT
"""
from __future__ import annotations

import numpy as np

G = (0o133, 0o171, 0o165, 0o135)
M = len(G)                                  # mother code: M coded bits per information bit
K = 7
NS = 1 << (K - 1)

_REG = np.arange(2 * NS)                    # register = (state << 1) | newest bit
_OUT = np.array([[bin(r & g).count("1") & 1 for r in _REG] for g in G], np.uint8)   # (M, 2 NS)
_SGN = (2.0 * _OUT - 1.0).astype(np.float32)            # +1 where the coded bit is 1 (LLR > 0: bit 1)


def encode(info: np.ndarray) -> np.ndarray:
    """(..., n) information bits -> (..., n, M) mother-code bits, tail-biting. n >= K - 1."""
    u = np.asarray(info, np.uint8)
    out = np.zeros(u.shape + (M,), np.uint8)
    for d in range(K):                      # bit d of the register is the information bit d steps back
        taps = np.array([(g >> d) & 1 for g in G], np.uint8)
        out ^= np.roll(u, d, -1)[..., None] & taps
    return out


def viterbi(llr: np.ndarray, rounds: int = 2) -> np.ndarray:
    """llr: (batch, n, M) soft values, > 0 favours 1, 0 = not heard. Returns (batch, n) bits."""
    llr = np.asarray(llr, np.float32)
    batch, n, _ = llr.shape
    metric = (llr.reshape(-1, M) @ _SGN).reshape(batch, n, 2 * NS).transpose(1, 0, 2)
    half, rows = NS // 2, np.arange(batch)
    pm = np.zeros((batch, NS), np.float32)
    for r in range(rounds):
        final = r == rounds - 1
        if final:
            start = pm - pm.max(1, keepdims=True)
            pm = start
            decisions = np.empty((n, batch, NS), bool)
            origin = np.broadcast_to(np.arange(NS, dtype=np.uint8), (batch, NS))    # where each path began
        for t in range(n):
            older = np.repeat(pm, 2, 1)                 # state s comes from s >> 1 or that plus half
            lo, hi = older[:, :NS] + metric[t][:, :NS], older[:, NS:] + metric[t][:, NS:]
            pm = np.maximum(lo, hi)
            if final:
                d = np.greater(hi, lo, out=decisions[t])
                o = np.repeat(origin, 2, 1)
                origin = np.where(d, o[:, NS:], o[:, :NS])
    gain = pm - np.take_along_axis(start, origin.astype(np.int64), 1)       # what this round added
    bites = origin == np.arange(NS)                                         # began where it ends
    state = (gain + 1e4 * bites).argmax(1)
    bits = np.empty((batch, n), np.uint8)
    for t in range(n - 1, -1, -1):
        bits[:, t] = state & 1
        state = (state >> 1) | (decisions[t][rows, state] * half)
    return bits
