"""C2: payload bytes <-> watermark slots (the FecTransport contract).

The receiver is blind: it does not know where a block starts, or if there is a signal at all. It
decodes every slot that could be a block's first, once enough voiced slots have been heard after
it, and keeps the ones whose CRC passes. A CRC alone is too weak for that many tries, so a block
is believed only if
  - it sits where the block after an accepted one should be, with the right number, or
  - it and another candidate one or two blocks away agree on spacing and number, and fit what
    was heard clearly better than noise does, or
  - nearly every soft value agrees with it, for messages of one block.
SPDX-License-Identifier: MIT
"""
from __future__ import annotations

from dataclasses import dataclass
from math import erf, sqrt
from typing import Sequence

import numpy as np

from ..contracts import DecodedBlock, WmSlotRx, WmSlotTx
from . import conv, framing
from .framing import SEQ_MOD, FecConfig

LOCKED_REACH = 8        # blocks a lock survives without hearing one
PAIR_REACH = 2          # blocks apart two candidates may be to vouch for each other
MISSED_START = 3        # how many slots before a heard one a block may start
SLACK = 4               # voiced slots the two ends may miscount by, plus one per block
QUALITY_DROP = 0.15     # an expected block this much less clear than the last is a chance CRC pass
NORMAL = np.array([0.5 * (1 + erf(z / 16 / sqrt(2))) for z in range(-64, 65)])     # P(x < z sigma)
FLUSH_SHARE = 0.6       # at the end of the input, share of a block's slots worth trying


class PayloadTooLong(ValueError):
    """The voiced slots can't carry the payload."""


@dataclass(frozen=True)
class _Candidate:
    start: int          # grid row of the first slot, end = last slot used
    end: int
    seq: int
    payload: bytes
    quality: float
    flip: bool          # every bit arrived upside down


def _pick(cfg, voiced, bps):
    """The voiced slots of each block in turn: yields (first grid slot, slots filled)."""
    v = np.flatnonzero(voiced)
    nv = cfg.voiced_slots(bps)
    if cfg.layout == "fixed":
        span = cfg.fixed_slots(bps)
        for s in range(0, len(voiced) - span + 1, span):
            yield s, v[(v >= s) & (v < s + span)]
        return
    k = 0
    while k + nv <= len(v):
        if v[k + nv - 1] - v[k] >= cfg.max_span:
            k += 1                          # the block would straddle a long pause: start after it
            continue
        yield int(v[k]), v[k:k + nv]
        k += nv


class SlotFec:
    """Implements nascosto.contracts.FecTransport."""

    def __init__(self, cfg: FecConfig | None = None):
        self.cfg = cfg or FecConfig()

    # ---------------------------------------------------------------------------- transmit
    def capacity_bytes(self, voiced_mask: Sequence[bool], bits_per_slot: int = 4) -> int:
        """Payload bytes that fit in these voiced slots."""
        return self.cfg.block_bytes * sum(1 for _ in _pick(self.cfg, np.asarray(voiced_mask, bool), bits_per_slot))

    def encode_slots(self, payload: bytes, voiced_mask: Sequence[bool], bits_per_slot: int = 4) -> list[WmSlotTx]:
        """One WmSlotTx per entry of voiced_mask. Voiced slots left over after the payload have
        n_bits = 0. Raises PayloadTooLong when the payload doesn't fit (see capacity_bytes)."""
        cfg, bps = self.cfg, bits_per_slot
        if bps not in (2, 4):
            raise ValueError(f"bits_per_slot must be 2 or 4: {bps}")
        voiced = np.asarray(voiced_mask, bool)
        blocks = [payload[i:i + cfg.block_bytes] for i in range(0, len(payload), cfg.block_bytes)]
        places = _pick(cfg, voiced, bps)
        bits = {}
        for seq, data in enumerate(blocks):
            place = next(places, None)
            if place is None:
                raise PayloadTooLong(f"{len(payload)} bytes offered, "
                                     f"{self.capacity_bytes(voiced, bps)} fit in {int(voiced.sum())} voiced slots")
            start, slots = place
            at = np.arange(len(slots)) if cfg.layout == "packed" else slots - start
            if len(slots):
                coded = framing.block_bits(framing.frame(data, seq, cfg), (int(at[-1]) + 1) * bps).reshape(-1, bps)
                bits.update((int(t), tuple(int(x) for x in coded[a])) for t, a in zip(slots, at))
        return [WmSlotTx(t, bool(v), bps if t in bits else 0, bits.get(t, ())) for t, v in enumerate(voiced)]

    # ----------------------------------------------------------------------------- receive
    def decode_slots(self, slots: Sequence[WmSlotRx]) -> list[DecodedBlock]:
        """Every block found, in order. A block missed between two found ones is reported with
        crc_ok False and an empty payload. block_idx counts from the start of the input."""
        d = StreamDecoder(self.cfg)
        return d.push(slots) + d.flush()


class StreamDecoder:
    """The same receiver a few slots at a time: push() returns the blocks each batch completes.
    A block comes out when its last slot is heard, the first of a session with the second."""

    def __init__(self, cfg: FecConfig | None = None):
        self.cfg = cfg or FecConfig()
        self.first_slot: int | None = None
        self.bps = 0
        self.llr = np.zeros((0, 4), np.float32)     # one row per slot since the first
        self.next_start = 0                         # starts below this have been tried
        self.last: tuple[_Candidate, int] | None = None     # the lock: last accepted block, its index
        self.pending: list[_Candidate] = []

    def push(self, slots: Sequence[WmSlotRx]) -> list[DecodedBlock]:
        slots = list(slots)
        if not slots:
            return []
        if self.first_slot is None:
            self.first_slot = slots[0].slot_idx
        if not self.bps:                            # Mode A or B: whichever the first voiced slots use
            sizes = [s.n_bits for s in slots if s.n_bits]
            self.bps = max(set(sizes), key=sizes.count) if sizes else 0
        rows = max(max(s.slot_idx for s in slots) - self.first_slot + 1, len(self.llr))
        self.llr = np.concatenate([self.llr, np.zeros((rows - len(self.llr), 4), np.float32)])
        for s in slots:                             # a slot index never sent is an erasure
            if s.n_bits == self.bps and s.n_bits and s.slot_idx >= self.first_slot:
                self.llr[s.slot_idx - self.first_slot, :self.bps] = s.llr
        return self._search(final=False)

    def flush(self) -> list[DecodedBlock]:
        """End of input: also try the blocks whose last slots were not heard."""
        return self._search(final=True)

    # ------------------------------------------------------------------------------ search
    def _search(self, final):
        cfg, bps = self.cfg, self.bps
        if not bps:
            return []
        heard = (self.llr != 0).any(1)
        self.count = np.concatenate([[0], np.cumsum(heard)])        # voiced slots before each row
        self.edge = np.append(heard & ~(np.append(False, heard[:-1]) & np.append(heard[1:], False)), False)
        v = np.flatnonzero(heard)
        n, nv = len(heard), cfg.voiced_slots(bps)
        s = np.arange(self.next_start, n)
        if cfg.layout == "fixed":
            end = s + cfg.fixed_slots(bps) - 1
        else:
            near = heard[s]
            if cfg.layout == "adaptive":                            # the first slot may itself be missed
                for d in range(1, MISSED_START + 1):
                    near = near | np.append(heard, np.zeros(d, bool))[s + d]
            s = s[near]
            last = self.count[s] + nv - 1                           # its place in the list of voiced slots
            end = np.where(last < len(v), v[np.minimum(last, len(v) - 1)] if len(v) else n, n)
        capped = end >= s + cfg.max_span
        end = np.where(capped, s + cfg.max_span - 1, end)
        done = end < n
        self.next_start = int(s[~done][0]) if (~done).any() else n
        if final:
            end = np.minimum(end, n - 1)
            done = np.ones(len(s), bool)
        s, end = s[done], end[done]
        enough = self.count[end + 1] - self.count[s] >= FLUSH_SHARE * nv
        s, end = s[enough], end[enough]
        out = []
        for i in range(0, len(s), 4096):
            for c in self._decode(s[i:i + 4096], end[i:i + 4096], v):
                out += self._judge(c)
        return out

    def _decode(self, s, end, v):
        """Candidates whose CRC passes among blocks at rows s .. end, in order of completion."""
        if not len(s):
            return []
        cfg, bps, nv = self.cfg, self.bps, self.cfg.voiced_slots(self.bps)
        if cfg.layout == "packed":
            at = self.count[s][:, None] + np.arange(nv)
            rows = np.append(v, len(self.llr))[np.minimum(at, len(v))]
        else:
            rows = s[:, None] + np.arange(int((end - s).max()) + 1)
        rows = np.where(rows <= end[:, None], rows, len(self.llr))  # one past the end: a silent row
        x = np.concatenate([self.llr, np.zeros((1, 4), np.float32)])[rows, :bps]
        nth = self.count[np.minimum(rows, len(self.llr))] - self.count[s][:, None]     # voiced slots into the block
        p = np.where(self.edge[rows], cfg.edge_trust, 1.0)
        if cfg.layout != "fixed":
            p = p * NORMAL[np.clip(np.round(16 * (nv - nth - 0.5) / cfg.end_blur) + 64, 0, 128).astype(int)]
        soft = framing.gather(framing.trust(x, p).reshape(len(s), -1), cfg.n_info)
        info = conv.viterbi(soft)
        # C5's phase estimate can be 180 degrees out, which turns every bit over. All generators
        # have odd weight, so the block then decodes to its complement: one more CRC, no more search
        found = []
        for flip in (False, True):
            ok, seq, data = framing.unframe(info ^ np.uint8(flip), cfg)
            hit = np.flatnonzero(ok)
            sign = 2.0 * conv.encode(info[hit]) - 1.0
            q = (soft[hit] * sign).sum((1, 2)) / (np.abs(soft[hit]).sum((1, 2)) + 1e-9)
            found += [_Candidate(int(s[h]), int(end[h]), int(seq[h]), data[h], float(a), flip)
                      for h, a in zip(hit, q)]
        return sorted(found, key=lambda c: (c.end, -c.quality))

    # ------------------------------------------------------------------------------- judge
    def _distance(self, a, b, reach):
        """How many blocks b comes after a, or 0 if their spacing, numbers or polarity don't fit."""
        if self.cfg.layout == "fixed":
            span = self.cfg.fixed_slots(self.bps)
            k, off, slack = round((b.start - a.start) / span), (b.start - a.start) % span, 0
        else:
            nv = self.cfg.voiced_slots(self.bps)
            d = int(self.count[b.start] - self.count[a.start])
            k = round(d / nv)
            off, slack = abs(d - k * nv), SLACK + k
        fits = a.flip == b.flip and 1 <= k <= reach and off <= slack and (b.seq - a.seq) % SEQ_MOD == k % SEQ_MOD
        return k if fits else 0

    def _judge(self, c):
        noise = self.cfg.noise_quality
        if self.last and self.count[c.start] - self.count[self.last[0].start] < 0.8 * self.cfg.voiced_slots(self.bps):
            return []                               # overlaps the block just accepted
        if self.last:
            k = self._distance(self.last[0], c, LOCKED_REACH)
            if k and c.quality >= max(noise, self.last[0].quality - QUALITY_DROP):
                return self._accept(c, self.last[1] + k)
        for p in reversed(self.pending):
            k = self._distance(p, c, PAIR_REACH)
            if k and (p.quality + c.quality) / 2 >= noise + self.cfg.pair_margin:
                return self._accept(p, self._index(p)) + self._accept(c, self.last[1] + k)
        if c.quality >= noise + self.cfg.single_margin:
            return self._accept(c, self._index(c))
        self.pending = [p for p in self.pending if c.start - p.start <= PAIR_REACH * self.cfg.max_span] + [c]
        return []

    def _index(self, c):
        """Block index of a first find: its number, and the voiced slots heard before it."""
        if self.cfg.layout == "fixed":
            est = c.start / self.cfg.fixed_slots(self.bps)
        else:
            est = self.count[c.start] / self.cfg.voiced_slots(self.bps)
        i = c.seq + SEQ_MOD * max(0, round((est - c.seq) / SEQ_MOD))
        while self.last and i <= self.last[1]:
            i += SEQ_MOD
        return i

    def _accept(self, c, idx):
        out = []
        if self.last:
            a, ia = self.last
            for i in range(ia + 1, idx):            # blocks that went by unheard, spaced evenly
                at = [a.end + 1 + (c.start - a.end - 1) * (i - ia - 1 + e) // (idx - ia - 1) for e in (0, 1)]
                out.append(DecodedBlock(i, at[0] + self.first_slot, max(at[0], at[1] - 1) + self.first_slot, b"", False, 0))
        self.last = (c, idx)
        self.pending = [p for p in self.pending if p.start > c.start]
        out.append(DecodedBlock(idx, c.start + self.first_slot, c.end + self.first_slot, c.payload, True,
                                int(round(255 * min(max(c.quality, 0.0), 1.0)))))
        return out


