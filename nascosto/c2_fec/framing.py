"""Block layout for C2: sizes, CRC with the block number folded in, whitening, and the slot map.

A block is `block_bytes` of payload and a `crc_bits` CRC, coded at rate 1/4 (conv.py). It takes a
whole number of steps of `step` slots: as many as the sender needs to fill enough voiced slots for
the wanted code rate, so it is short in steady talking and long across a pause. Its coded bits sit
on that stretch of the fixed slot grid: bit b of the block's slot j is always coded bit map(j, b),
voiced or not. The receiver never counts voiced slots to find its place. It only has to guess how
many steps a block took, and the CRC tells it when it guessed right. A slot the two ends disagree
about costs that slot and nothing after it.

The block number (modulo 4) and the count of padding bytes in a message's last block are XORed
into the CRC. They cost no bits on the air, about two bits of the CRC's false-alarm protection.
SPDX-License-Identifier: MIT
"""
from __future__ import annotations

from dataclasses import dataclass
from math import ceil, gcd

import numpy as np

from . import conv

CRC_POLY = {8: 0x07, 12: 0x80F, 16: 0x1021}
SEQ_MOD = 4                                 # block number carried in the CRC


@dataclass(frozen=True)
class FecConfig:
    """What both ends must agree on, then the receiver's own thresholds."""
    block_bytes: int = 4
    crc_bits: int = 12
    rate: float = 0.5           # (payload + CRC) bits / coded bits sent in voiced slots
    step: int = 8               # slots; blocks start and end on multiples of this
    max_span: int = 256         # slots a block may stretch over; a longer pause starts it again
    # how far the receiver trusts the first and last slot of a voiced run, where voicing is misread
    edge_trust: float = 0.95
    # bits beyond chance (surprise) asked of a block on its own, and of the mean of two or three
    # blocks that vouch for each other. Noise that passes the CRC gives -4 +- 6, and rarely over 4
    single_margin: float = 12.0
    pair_margin: float = 4.0
    triple_margin: float = 0.0

    def __post_init__(self):
        if self.crc_bits not in CRC_POLY:
            raise ValueError(f"crc_bits must be one of {sorted(CRC_POLY)}: {self.crc_bits}")
        if not (1.0 / conv.M <= self.rate <= 1.0) or self.block_bytes < 1 or self.max_span % self.step:
            raise ValueError(f"rate {self.rate}, block_bytes {self.block_bytes} or max_span {self.max_span} out of range")

    @property
    def n_info(self) -> int:
        return 8 * self.block_bytes + self.crc_bits

    def voiced_slots(self, bps: int) -> int:
        """Voiced slots a block has at least. It keeps those left in its last step as well."""
        return ceil(self.n_info / self.rate / bps - 1e-9)


def surprise(soft: np.ndarray, coded: np.ndarray, n_info: int) -> np.ndarray:
    """How sure it is that a decoded block was sent, in bits, for each of (batch, ...) soft values and
    the coded bits decoded from them. Were the block picked at random, it would agree with the soft
    values this well with a chance of about 2^-E (Chernoff's bound, whatever the values' sizes are).
    The decoder had 2^n_info blocks to pick from, so noise gives E about n_info, and a block x bits
    beyond that turns up in noise about once in 2^x tries. Returns x."""
    s = np.asarray(soft, float).reshape(len(soft), soft[0].size if len(soft) else 0)
    s = s / np.maximum(np.abs(s).max(1, keepdims=True, initial=0), 1e-9)
    total = (s * (2.0 * coded.reshape(s.shape) - 1.0)).sum(1)
    size, lo, hi = np.abs(s), np.full(len(s), -7.0), np.full(len(s), 7.0)      # log of the bound's free parameter
    for _ in range(24):
        mid = (lo + hi) / 2
        low = (size * np.tanh(np.exp(mid)[:, None] * size)).sum(1) < total
        lo, hi = np.where(low, mid, lo), np.where(low, hi, mid)
    t = np.exp(lo)
    log_cosh = np.logaddexp(0, -2 * t[:, None] * size) + t[:, None] * size - np.log(2)
    return (t * total - log_cosh.sum(1)) / np.log(2) - n_info


# -------------------------------------------------------------------------------------- CRC

def _crc(bits, width):
    r, top = (1 << width) - 1, 1 << (width - 1)
    for b in bits:
        fb = bool(r & top) ^ bool(b)
        r = ((r << 1) & ((1 << width) - 1)) ^ (CRC_POLY[width] if fb else 0)
    return r


_CRC_TAB: dict = {}


def crc(bits: np.ndarray, width: int) -> np.ndarray:
    """CRC (init all ones, MSB first) of each row of (batch, n) bits, as integers."""
    bits = np.atleast_2d(np.asarray(bits, np.int64))
    n = bits.shape[1]
    if (n, width) not in _CRC_TAB:          # the CRC is affine: one constant, one word per bit
        zero = _crc([0] * n, width)
        _CRC_TAB[n, width] = zero, np.array(
            [_crc(np.eye(1, n, i, dtype=int)[0], width) ^ zero for i in range(n)])
    zero, words = _CRC_TAB[n, width]
    return np.bitwise_xor.reduce(bits * words, axis=1) ^ zero


def frame(data: bytes, seq: int, cfg: FecConfig) -> np.ndarray:
    """Up to block_bytes of payload -> n_info bits."""
    pad = cfg.block_bytes - len(data)
    bits = np.unpackbits(np.frombuffer(data + bytes(pad), np.uint8))
    c = int(crc(bits, cfg.crc_bits)[0]) ^ (seq % SEQ_MOD + SEQ_MOD * pad)
    return np.concatenate([bits, [(c >> i) & 1 for i in range(cfg.crc_bits - 1, -1, -1)]]).astype(np.uint8)


def unframe(info: np.ndarray, cfg: FecConfig):
    """(batch, n_info) decoded bits -> per row (ok, seq, payload bytes)."""
    nb = 8 * cfg.block_bytes
    got = info[:, nb:].astype(np.int64) @ (1 << np.arange(cfg.crc_bits - 1, -1, -1))
    x = crc(info[:, :nb], cfg.crc_bits) ^ got
    seq, pad = x % SEQ_MOD, x // SEQ_MOD
    data = np.packbits(info[:, :nb], axis=1)
    keep = cfg.block_bytes - pad
    ok = keep >= 1
    ok &= ((np.arange(cfg.block_bytes) < keep[:, None]) | (data == 0)).all(1)
    return ok, seq, [bytes(d[:k]) if o else bytes(d) for o, d, k in zip(ok, data, keep)]


# ------------------------------------------------------------------------- whitening and slot map

def _pn(n):
    """x^15 + x^14 + 1, seeded with ones after a run-in, so it is easy to repeat in C."""
    r, out = 0x7FFF, np.empty(n + 64, np.uint8)
    for i in range(n + 64):
        b = ((r >> 14) ^ (r >> 13)) & 1
        r = ((r << 1) | b) & 0x7FFF
        out[i] = b
    return out[64:]


PN = _pn(4096)


def coded_index(n_info: int) -> np.ndarray:
    """Grid position (0 .. 4 n_info - 1, then round again) -> index into the block's mother bits.

    A golden-ratio stride: any run of positions, and so any burst of voicing, is spread evenly
    over the block. The stride is odd, so each of a slot's four sub-bands always carries the
    same generator, and a dead sub-band thins the code evenly instead of cutting holes in it."""
    n = conv.M * n_info
    s = round(n * 0.6180339887)
    while gcd(s, n) != 1:
        s += 1
    return np.arange(n) * s % n


def trust(soft: np.ndarray, p: np.ndarray, level: float = 5.0) -> np.ndarray:
    """(batch, slots, bps) soft values -> LLRs that allow for a slot being marked for this block
    only with probability p (batch, slots). Such a slot can't give more evidence than p does, so
    one that was misread can't outvote the code. level: LLR of an average soft value; 5 is right
    for about 8% raw bit errors, and little changes with it."""
    rms = np.sqrt((soft ** 2).sum((1, 2)) / np.maximum((soft != 0).sum((1, 2)), 1)) + 1e-9
    t = np.tanh(soft * (level / 2 / rms)[:, None, None]) * p[:, :, None]
    return (2 * np.arctanh(np.clip(t, -0.99999, 0.99999))).astype(np.float32)


def block_bits(info: np.ndarray, n_pos: int) -> np.ndarray:
    """The whitened coded bits at grid positions 0 .. n_pos - 1."""
    mother, p = conv.encode(info).reshape(-1), np.arange(n_pos)
    return mother[coded_index(len(info))[p % len(mother)]] ^ PN[p % len(PN)]


def gather(soft: np.ndarray, n_info: int) -> np.ndarray:
    """(batch, n_pos) soft values by grid position -> (batch, n_info, M) for the decoder,
    de-whitened, positions that repeat a coded bit added up."""
    batch, n_pos = soft.shape
    n = conv.M * n_info
    turns = -(-n_pos // n)
    x = np.zeros((batch, turns * n), np.float32)
    x[:, :n_pos] = soft * (1.0 - 2.0 * PN[np.arange(n_pos) % len(PN)])
    out = np.zeros((batch, n), np.float32)
    out[:, coded_index(n_info)] = x.reshape(batch, turns, n).sum(1)
    return out.reshape(batch, n_info, conv.M)
