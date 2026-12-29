"""C2 for the hiss (contract version 3), with Mode H's bits as extra copies: payload <-> slots.

The hiss is in every slot, voiced or not, so its blocks need none of transport.py's care about voicing:
a block is always `span` slots long and the next one follows at once. Its polar code has 512 coded bits,
each sent some 30 times across the whole block, because a single one is worth almost nothing.

A slot offers COLS = 168 places: the hiss's 120 bits, then Mode H's 48. Which coded bit goes where
depends only on the place within the block. So the sender can fill either carrier or both with the same
payload, and the receiver adds up whatever it heard. A place that was not sent, or not heard, adds 0.
SPDX-License-Identifier: MIT
"""
from __future__ import annotations

from dataclasses import dataclass
from functools import lru_cache
from math import gcd
from typing import Sequence

import numpy as np

from ..c3_wm_tx.hiss import PERIOD
from ..contracts import HISS_LLR_PER_NAT, HISS_SLOT_BITS, WM_MAX_BITS, DecodedBlock, HissSlotRx, HissSlotTx, WmSlotRx, WmSlotTx
from . import framing, polar
from .transport import PayloadTooLong

CODED = 512                                 # coded bits of a block, before they are repeated
COLS = HISS_SLOT_BITS + WM_MAX_BITS
WM_LLR_PER_NAT = 16                         # C5's units for Mode H
STRIDE = 317                                # places from one coded bit to the next: 512 / golden ratio, odd
SEED = 0x4E415346                           # of the whitening bits
LIST = 32                                   # guesses the decoder keeps alive


@dataclass(frozen=True)
class HissConfig:
    """What both ends must agree on, then the receiver's own thresholds."""
    block_bytes: int = 8
    span: int = 128             # slots a block takes: 4.1 s. A multiple of 32
    crc_bits: int = 16
    # bits beyond chance (framing.surprise) asked of a block. Noise that passes the CRC gives -11 +- 3, and
    # over 1 once in a thousand
    margin: float = 0.0
    next_margin: float = -6.0   # of one that follows the last at once or some whole blocks later
    blind_margin: float = 6.0   # instead of margin where every slot is tried as a start
    voiced_trust: float = 0.6   # C5 is surer of Mode H's bits than it should be, by about this much

    def __post_init__(self):
        if self.crc_bits not in framing.CRC_POLY:
            raise ValueError(f"crc_bits must be one of {sorted(framing.CRC_POLY)}: {self.crc_bits}")
        if not 1 <= self.block_bytes <= 32 or self.span < 32 or self.span % 32:
            raise ValueError(f"block_bytes {self.block_bytes} (1 to 32) or span {self.span} (a multiple of 32) out of range")

    @property
    def n_info(self) -> int:
        return 8 * self.block_bytes + self.crc_bits


@lru_cache(maxsize=8)
def _whitening(span: int) -> np.ndarray:
    """[span * COLS] bits from xorshift32 (13, 17, 5), 32 a step, highest first. They don't repeat within a
    block, so one read half a block off, where the repeated bits would line up, is noise."""
    v, words = SEED, []
    for _ in range(-(-span * COLS // 32)):
        v ^= v << 13 & 0xFFFFFFFF
        v ^= v >> 17
        v ^= v << 5 & 0xFFFFFFFF
        words.append(v)
    return np.unpackbits(np.array(words, ">u4").view(np.uint8))[:span * COLS]


@lru_cache(maxsize=8)
def _coded_index(span: int) -> np.ndarray:
    """[span * COLS] which coded bit each place holds, slot by slot."""
    return np.arange(span * COLS) * STRIDE % CODED


def _frame(data: bytes, cfg: HissConfig) -> np.ndarray:
    """The block's information bits. A short last block is filled with zeros, their count XORed into the CRC."""
    pad = cfg.block_bytes - len(data)
    bits = np.unpackbits(np.frombuffer(data + bytes(pad), np.uint8))
    c = int(framing.crc(bits, cfg.crc_bits)[0]) ^ pad
    return np.concatenate([bits, [(c >> i) & 1 for i in range(cfg.crc_bits - 1, -1, -1)]]).astype(np.uint8)


def _unframe(info: np.ndarray, cfg: HissConfig):
    """(n, n_info) bits -> per row (the CRC passes, padding bytes)."""
    nb = 8 * cfg.block_bytes
    pad = framing.crc(info[:, :nb], cfg.crc_bits) ^ (info[:, nb:].astype(np.int64) @ (1 << np.arange(cfg.crc_bits - 1, -1, -1)))
    data = np.packbits(info[:, :nb], axis=1)
    ok = pad < cfg.block_bytes
    ok &= ((np.arange(cfg.block_bytes) < cfg.block_bytes - pad[:, None]) | (data == 0)).all(1)
    return ok, pad


class HissFec:
    """Implements nascosto.contracts.HissTransport, and FecTransport for Mode H's 48-bit slots.

    encode_hiss and encode_slots of the same payload are the same blocks at the same time. Send
    either or both, and give the receiver what there is: decode_hiss(hiss_slots, voiced_slots)."""

    def __init__(self, cfg: HissConfig | None = None):
        self.cfg = cfg or HissConfig()

    # ---------------------------------------------------------------------------- transmit
    def hiss_capacity_bytes(self, n_slots: int) -> int:
        """Payload bytes that fit in n_slots slots."""
        return n_slots // self.cfg.span * self.cfg.block_bytes

    def capacity_bytes(self, voiced_mask: Sequence[bool], bits_per_slot: int = WM_MAX_BITS) -> int:
        """The same for Mode H. How much of it is voiced doesn't change the size, only the odds."""
        return self.hiss_capacity_bytes(len(voiced_mask))

    def _grid(self, payload: bytes, n_slots: int) -> np.ndarray:
        """[slots used, COLS] bits."""
        cfg = self.cfg
        if len(payload) > self.hiss_capacity_bytes(n_slots):
            raise PayloadTooLong(f"{len(payload)} bytes offered, {self.hiss_capacity_bytes(n_slots)} fit in {n_slots} slots")
        if not payload:
            return np.zeros((0, COLS), np.uint8)
        info = np.stack([_frame(payload[i:i + cfg.block_bytes], cfg) for i in range(0, len(payload), cfg.block_bytes)])
        bits = polar.encode(info, CODED)[:, _coded_index(cfg.span)] ^ _whitening(cfg.span)
        return bits.reshape(-1, COLS)

    def encode_hiss(self, payload: bytes, n_slots: int) -> list[HissSlotTx]:
        """The hiss slots that carry the payload, from slot 0. Slots after its last block are left out, and so
        stay without hiss. Raises PayloadTooLong when it doesn't fit."""
        return [HissSlotTx(j, tuple(b)) for j, b in enumerate(self._grid(payload, n_slots)[:, :HISS_SLOT_BITS].tolist())]

    def encode_slots(self, payload: bytes, voiced_mask: Sequence[bool], bits_per_slot: int = WM_MAX_BITS) -> list[WmSlotTx]:
        """Mode H's copies of the same blocks: one WmSlotTx per entry of voiced_mask."""
        if bits_per_slot != WM_MAX_BITS:
            raise ValueError(f"bits_per_slot must be {WM_MAX_BITS}, not {bits_per_slot}: SlotFec does 2 and 4")
        bits = self._grid(payload, len(voiced_mask))[:, HISS_SLOT_BITS:].tolist()
        return [WmSlotTx(j, True, WM_MAX_BITS, tuple(bits[j])) if v and j < len(bits) else WmSlotTx(j, bool(v), 0)
                for j, v in enumerate(voiced_mask)]

    # ----------------------------------------------------------------------------- receive
    def decode_hiss(self, slots: Sequence[HissSlotRx], voiced: Sequence[WmSlotRx] = (),
                    pattern_row: int | None = None) -> list[DecodedBlock]:
        """Every block found, in order. voiced: Mode H's slots, if they were read too, numbered like the
        hiss's. pattern_row: the sender's number, modulo 64, of the slot the receiver calls 0. C5 knows it
        (last_hiss["pattern_row"]). It saves work and finds a few more blocks at the start; without it
        every slot is tried. A block missed between two found ones is reported with crc_ok False and an
        empty payload."""
        return HissDecoder(self.cfg, pattern_row).push(slots, voiced)

    def decode_slots(self, slots: Sequence[WmSlotRx]) -> list[DecodedBlock]:
        """The same with Mode H alone."""
        return HissDecoder(self.cfg).push((), slots)


class HissDecoder:
    """The receiver, a few slots at a time. push() returns the blocks that ended in what was pushed.

    Whoever reads the hiss finds the sender's slot number modulo 64, since the hiss's known pattern repeats
    after that many slots. Given that as pattern_row, blocks can only start at a few places: every 64 slots, or
    32 for a span like 96. Without it, or with Mode H alone, a block can start at any slot."""

    def __init__(self, cfg: HissConfig | None = None, pattern_row: int | None = None):
        self.cfg = cfg or HissConfig()
        blind = pattern_row is None
        self.margin = self.cfg.blind_margin if blind else self.cfg.margin
        self.step = 1 if blind else gcd(self.cfg.span, PERIOD)
        self.row = 0 if blind else pattern_row % self.step
        self.start: int | None = None       # slot of the first row kept, the next place to try
        self.llr = np.zeros((0, COLS), np.float32)
        self.last: tuple[int, int] | None = None    # slot and index of the last block found

    def push(self, slots: Sequence[HissSlotRx], voiced: Sequence[WmSlotRx] = ()) -> list[DecodedBlock]:
        """Give both carriers of a slot in the same call, or the hiss alone. Slots come in order; one
        left out is an erasure."""
        voiced = [s for s in voiced if s.n_bits in (0, WM_MAX_BITS)]
        if not len(slots) and not voiced:
            return []
        numbers = [s.slot_idx for s in slots] + [s.slot_idx for s in voiced]
        if self.start is None:
            self.start = -(-(min(numbers) + self.row) // self.step) * self.step - self.row
        more = max(numbers) + 1 - self.start - len(self.llr)
        if more > 0:
            self.llr = np.concatenate([self.llr, np.zeros((more, COLS), np.float32)])
        for group, a, b, unit in ((slots, 0, HISS_SLOT_BITS, 1 / HISS_LLR_PER_NAT),
                                  ([s for s in voiced if s.n_bits], HISS_SLOT_BITS, COLS, self.cfg.voiced_trust / WM_LLR_PER_NAT)):
            group = [s for s in group if s.slot_idx >= self.start]
            if group:
                self.llr[[s.slot_idx - self.start for s in group], a:b] = np.array([s.llr for s in group], np.float32) * unit
        return self._search()

    def _search(self) -> list[DecodedBlock]:
        out, at = [], np.arange(0, len(self.llr) - self.cfg.span + 1, self.step)
        for i in range(0, len(at), 64):
            soft = self._gather(at[i:i + 64])
            heard = np.any(soft, axis=1)
            for a, *found in self._decode(at[i:i + 64][heard], soft[heard]):
                out += self._judge(self.start + int(a), *found)
        if len(at):
            keep = int(at[-1]) + self.step
            self.llr, self.start = self.llr[keep:], self.start + keep
        return out

    def _gather(self, at: np.ndarray) -> np.ndarray:
        """(batch, CODED) soft values of the blocks at these rows, every copy added up."""
        index, sign = _coded_index(self.cfg.span), 1.0 - 2.0 * _whitening(self.cfg.span)
        return np.stack([np.bincount(index, self.llr[a:a + self.cfg.span].ravel() * sign, CODED) for a in at])

    def _decode(self, at: np.ndarray, soft: np.ndarray):
        """(row, payload, margin, quality) of the blocks whose CRC passes, by row."""
        if not len(at):
            return
        cfg = self.cfg
        guess = polar.decode(soft, cfg.n_info, LIST)
        ok, pad = _unframe(guess.reshape(-1, cfg.n_info), cfg)
        ok, pad = ok.reshape(len(at), -1), pad.reshape(len(at), -1)
        r = np.flatnonzero(ok.any(1))
        best = ok[r].argmax(1)                                      # the likeliest that passes
        info, coded = guess[r, best], polar.encode(guess[r, best], CODED)
        margin = framing.surprise(soft[r], coded, cfg.n_info)
        quality = (soft[r] * (2.0 * coded - 1)).sum(1) / np.abs(soft[r]).sum(1)
        data = np.packbits(info[:, :8 * cfg.block_bytes], axis=1)
        for j, d, p, x, q in zip(r, data, pad[r, best], margin, quality):
            yield at[j], bytes(d[:cfg.block_bytes - p]), float(x), float(q)

    def _judge(self, slot: int, payload: bytes, margin: float, quality: float) -> list[DecodedBlock]:
        span, out = self.cfg.span, []
        if self.last:
            prev, index = self.last
            if slot < prev + span:                                  # overlaps the block just accepted
                return []
            ahead, off = divmod(slot - prev, span)
            if margin < (self.margin if off else self.cfg.next_margin):
                return []
            for k in range(1, ahead):                               # went by unheard
                out.append(DecodedBlock(index + k, prev + k * span, prev + (k + 1) * span - 1, b"", False, 0))
            index += ahead
        else:
            if margin < self.margin:
                return []
            index = -(-slot // span)                                # right if the receiver joined in the first block
        self.last = slot, index
        out.append(DecodedBlock(index, slot, slot + span - 1, payload, True, int(round(255 * min(max(quality, 0.0), 1.0)))))
        return out
