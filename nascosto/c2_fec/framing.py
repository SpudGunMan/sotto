"""Block layout for C2: sizes, CRC with the block number folded in, whitening, and the slot map.

A block is `block_bytes` of payload and a `crc_bits` CRC, coded at rate 1/4 (conv.py). Its coded
bits are laid out on the slot grid that starts at the block's first voiced slot: bit b of the slot
`j` places later is always coded bit map(j, b), whether or not the slots between were voiced. The
sender moves on to the next block once it has filled enough voiced slots for the wanted code rate.
So a slot the two ends disagree about costs that slot and nothing after it, while the block still
gets longer or shorter with the talking.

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
LAYOUTS = ("adaptive", "fixed", "packed")


@dataclass(frozen=True)
class FecConfig:
    """What both ends must agree on, then the receiver's own thresholds."""
    block_bytes: int = 4
    crc_bits: int = 12
    rate: float = 0.5           # (payload + CRC) bits / coded bits sent in voiced slots
    # adaptive: see the module text. For comparison only: fixed = every block takes the same
    # number of slots, voiced or not; packed = positions count voiced slots only
    layout: str = "adaptive"
    fixed_voicing: float = 0.5  # fixed layout: the voiced share its block length allows for
    max_span: int = 256         # slots a block may stretch over; a longer pause starts it again
    # how far the receiver trusts a slot: the first and last of a voiced run, and those near the
    # block's end, where the two ends' counts of voiced slots differ by about end_blur (1 sigma)
    edge_trust: float = 0.95
    end_blur: float = 1.5
    # soft agreement (1 = every value heard fits the decoded block) asked of the mean of two
    # blocks that vouch for each other, and of a block on its own, above what noise reaches
    pair_margin: float = 0.05
    single_margin: float = 0.15

    def __post_init__(self):
        if self.layout not in LAYOUTS or self.crc_bits not in CRC_POLY:
            raise ValueError(f"unknown layout or CRC size: {self.layout}, {self.crc_bits}")
        if not (1.0 / conv.M <= self.rate <= 1.0) or self.block_bytes < 1:
            raise ValueError(f"rate {self.rate} or block_bytes {self.block_bytes} out of range")

    @property
    def n_info(self) -> int:
        return 8 * self.block_bytes + self.crc_bits

    @property
    def noise_quality(self) -> float:
        """Median agreement of a block decoded from noise: the lower the rate, the less the code
        can bend to fit it. Measured 0.84, 0.754 and 0.713 at rates 1/2, 1/3 and 1/4."""
        return 0.585 + 0.51 * self.rate

    def voiced_slots(self, bps: int) -> int:
        """Voiced slots the sender fills per block."""
        return ceil(self.n_info / self.rate / bps - 1e-9)

    def fixed_slots(self, bps: int) -> int:
        return ceil(self.voiced_slots(bps) / self.fixed_voicing - 1e-9)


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
