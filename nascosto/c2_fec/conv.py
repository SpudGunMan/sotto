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
_FROM = np.arange(NS) >> 1                              # older half of the predecessors
_POW = (1 << np.arange(K - 1)).astype(np.int64)


def encode(info: np.ndarray) -> np.ndarray:
    """(..., n) information bits -> (..., n, M) mother-code bits, tail-biting. n >= K - 1."""
    u = np.asarray(info, np.uint8)
    out = np.zeros(u.shape + (M,), np.uint8)
    for d in range(K):                      # bit d of the register is the information bit d steps back
        taps = np.array([(g >> d) & 1 for g in G], np.uint8)
        out ^= np.roll(u, d, -1)[..., None] & taps
    return out


def _acs(llr, pm, keep):
    """One trip round the block. keep: also return the decisions (n, batch, NS)."""
    n, dec = llr.shape[1], None
    if keep:
        dec = np.empty((n, len(llr), NS), bool)
    for t in range(n):
        bm = llr[:, t] @ _SGN                                       # (batch, 2 NS)
        lo = pm[:, _FROM] + bm[:, :NS]
        hi = pm[:, _FROM + NS // 2] + bm[:, NS:]
        if keep:
            np.greater(hi, lo, out=dec[t])
        pm = np.maximum(lo, hi)
        pm -= pm.max(1, keepdims=True)
    return pm, dec


def viterbi(llr: np.ndarray, rounds: int = 2) -> np.ndarray:
    """llr: (batch, n, M) soft values, > 0 favours 1, 0 = not heard. Returns (batch, n) bits."""
    llr = np.asarray(llr, np.float32)
    batch, n, _ = llr.shape
    pm = np.zeros((batch, NS), np.float32)
    for _ in range(rounds - 1):
        pm, _ = _acs(llr, pm, False)
    start = pm
    end, dec = _acs(llr, start, True)
    # walk back from every final state at once, to know which paths bite their tails
    rows = np.arange(batch)[:, None]
    state = np.broadcast_to(np.arange(NS), (batch, NS)).copy()
    bits = np.empty((batch, NS, n), np.uint8)
    for t in range(n - 1, -1, -1):
        bits[:, :, t] = state & 1
        state = (state >> 1) | (dec[t][rows, state] * (NS // 2))
    gain = end - start[rows, state]         # the metric this round added
    bites = state == np.arange(NS)
    best = np.where(bites, gain, gain - 1e9).argmax(1)
    return bits[np.arange(batch), best]
