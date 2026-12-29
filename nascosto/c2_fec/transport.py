"""C2: payload bytes <-> watermark slots (the FecTransport contract).

The receiver is blind: it does not know where a block starts, or if there is a signal at all. It
decodes every stretch of slots that could be a block and keeps the ones whose CRC passes. A CRC
alone is too weak for that many tries, so a block is believed only if
  - it follows an accepted one by a whole number of steps, with the right number, or
  - it and one or two candidates before it agree on spacing and number, and together fit what was
    heard better than chance allows, or
  - it fits so much better than chance that it needs no other.
SPDX-License-Identifier: MIT
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Sequence

import numpy as np

from ..contracts import DecodedBlock, WmSlotRx, WmSlotTx
from . import conv, framing
from .framing import SEQ_MOD, FecConfig

MOST_HEARD = 2.0        # voiced slots heard in a block, over those the sender had to fill. On clean
                        # speech a receiver heard up to 1.5 times what was marked
WORST_RATE = 0.72       # information bits over coded bits heard: with fewer, a block isn't worth trying
LOCK_BLOCKS = 5         # blocks' worth of voiced slots a lock outlives without a block
LOCKED_MARGIN = -3.0    # bits beyond chance asked of a block where one is expected, plus a fifth of what
                        # the last one had: on a clear channel a weak pass is a chance one
CHUNK = 256             # rows searched at a time


class PayloadTooLong(ValueError):
    """The voiced slots can't carry the payload."""


@dataclass(frozen=True)
class _Candidate:
    start: int          # grid row of the first slot, end = last slot used
    end: int
    seq: int
    payload: bytes
    flip: bool          # every bit arrived upside down
    quality: float      # agreement between what was heard and the decoded block, 1 = all of it
    margin: float       # how far beyond chance that is, in bits (framing.surprise)


def _pick(cfg, voiced, bps):
    """The place of each block in turn: yields (first grid slot, voiced slots filled)."""
    n, nv = len(voiced), cfg.voiced_slots(bps)
    count = np.concatenate([[0], np.cumsum(voiced)])
    s = 0
    while s < n:
        ends = np.minimum(np.arange(s + cfg.step, s + cfg.max_span + 1, cfg.step), n)
        full = np.flatnonzero(count[ends] - count[s] >= nv)
        # don't start on a step with a single voiced slot, which is easily missed, or before a pause
        # too long to straddle
        if count[ends[0]] - count[s] < 2 or not len(full):
            s += cfg.step
            continue
        e = int(ends[full[0]])
        yield s, s + np.flatnonzero(voiced[s:e])
        s = e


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
            coded = framing.block_bits(framing.frame(data, seq, cfg), (slots[-1] - start + 1) * bps).reshape(-1, bps)
            bits.update((int(t), tuple(int(x) for x in coded[t - start])) for t in slots)
        return [WmSlotTx(t, bool(v), bps if t in bits else 0, bits.get(t, ())) for t, v in enumerate(voiced)]

    # ----------------------------------------------------------------------------- receive
    def decode_slots(self, slots: Sequence[WmSlotRx]) -> list[DecodedBlock]:
        """Every block found, in order. A block missed between two found ones is reported with
        crc_ok False and an empty payload. block_idx counts from the start of the input."""
        d = StreamDecoder(self.cfg)
        return d.push(slots) + d.flush()


class StreamDecoder:
    """The same receiver a few slots at a time: push() returns the blocks each batch completes.
    A block comes out once enough of it was heard. On a poor channel the first of a session waits for
    the second or third."""

    def __init__(self, cfg: FecConfig | None = None):
        self.cfg = cfg or FecConfig()
        self.first_slot: int | None = None
        self.bps = 0
        self.llr = np.zeros((0, 4), np.float32)     # one row per slot since the first
        self.row = 0                                # blocks ending before this row have been tried
        self.last: tuple[_Candidate, int] | None = None     # last accepted block and its index
        self.locked = False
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
            self.least = self.cfg.n_info / WORST_RATE / max(self.bps, 1)
        self._extend(max(s.slot_idx for s in slots) - self.first_slot + 1 - len(self.llr))
        for s in slots:                             # a slot index never sent is an erasure
            if s.n_bits == self.bps and s.n_bits and s.slot_idx >= self.first_slot:
                self.llr[s.slot_idx - self.first_slot, :self.bps] = s.llr
        return self._search()

    def flush(self) -> list[DecodedBlock]:
        """End of input: also try the blocks whose last step was cut short."""
        self._extend(self.cfg.step - 1)
        return self._search()

    def _extend(self, n):
        self.llr = np.concatenate([self.llr, np.zeros((max(n, 0), 4), np.float32)])

    # ------------------------------------------------------------------------------ search
    def _search(self):
        """Try every block that could end in the rows not searched yet, in order of its end.
        Without a lock a block can start at any row. With one, only a whole number of steps
        after the last block. The outcome doesn't depend on how the slots were batched."""
        out, n = [], len(self.llr)
        if not self.bps:
            return out
        heard = (self.llr != 0).any(1)
        self.count = np.concatenate([[0], np.cumsum(heard)])        # voiced slots before each row
        self.edge = heard & ~(np.append(False, heard[:-1]) & np.append(heard[1:], False))
        while self.row < n:
            to = min(self.row + CHUNK, n)
            if self.locked:
                limit = self.count[self.last[0].end + 1] + LOCK_BLOCKS * self.cfg.voiced_slots(self.bps)
                to = min(to, int(np.searchsorted(self.count, limit)))       # where the lock runs out
                if to <= self.row:
                    self.locked = False
                    continue
            was = self.locked
            for c in self._decode(*self._places(self.row, to)):
                out += self._judge(c)
                if self.locked != was:                              # the rest of the rows are searched anew
                    to = c.end + 1
                    break
            self.row = to
        return out

    def _places(self, r0, r1):
        """(starts, ends) of the blocks worth trying that end in rows r0 .. r1 - 1."""
        cfg, nv = self.cfg, self.cfg.voiced_slots(self.bps)
        after = np.arange(r0, r1) + 1                               # the row after the block's last
        if self.locked:
            after = after[(after - self.last[0].start) % cfg.step == 0]
        size = np.arange(-(-nv // cfg.step), cfg.max_span // cfg.step + 1) * cfg.step
        s, e = (x.ravel() for x in np.broadcast_arrays(after[:, None] - size, after[:, None]))
        s, e = s[s >= 0], e[s >= 0]
        c = self.count
        ok = (c[e] - c[s] >= self.least) & (c[e] - c[s] <= MOST_HEARD * nv + cfg.step)
        ok &= c[e] > c[e - cfg.step]                    # its last step has voicing, and so has its first,
        ok &= (c[s + cfg.step] > c[s]) | self.locked    # though a receiver can miss all of that
        return s[ok], e[ok] - 1

    def _decode(self, s, end):
        """The candidates whose CRC passes among blocks at rows s .. end, in order of their end."""
        cfg, found = self.cfg, []
        for i in range(0, len(s), 2048):
            a, b = s[i:i + 2048], end[i:i + 2048]
            rows = a[:, None] + np.arange(int((b - a).max()) + 1)
            inside = rows <= b[:, None]
            rows = np.where(inside, rows, 0)
            x = self.llr[rows, :self.bps] * inside[:, :, None]
            edge = self.edge[rows] | (rows == b[:, None])           # what follows the last is not known yet
            x = framing.trust(x, np.where(edge, cfg.edge_trust, 1.0))
            soft = framing.gather(x.reshape(len(a), -1), cfg.n_info)
            info = conv.viterbi(soft)
            size = np.abs(soft).sum((1, 2)) + 1e-9
            # C5's phase estimate can be 180 degrees out, which turns every bit over. All generators
            # have odd weight, so the block then decodes to its complement: one more CRC, no more search
            for flip in (False, True):
                ok, seq, data = framing.unframe(info ^ np.uint8(flip), cfg)
                hit = np.flatnonzero(ok)
                coded = conv.encode(info[hit])
                q = (soft[hit] * (2.0 * coded - 1.0)).sum((1, 2)) / size[hit]
                x = framing.surprise(soft[hit], coded, cfg.n_info)
                found += [_Candidate(int(a[h]), int(b[h]), int(seq[h]), data[h], flip, float(u), float(v))
                          for h, u, v in zip(hit, q, x)]
        return sorted(found, key=lambda c: (c.end, -c.margin))

    # ------------------------------------------------------------------------------- judge
    def _blocks_between(self, a, b):
        """How many blocks b comes after a, or 0 if place, number or polarity don't fit."""
        nv, d = self.cfg.voiced_slots(self.bps), b.start - a.start
        if d < nv or d % self.cfg.step or a.flip != b.flip:
            return 0
        k, heard = (b.seq - a.seq) % SEQ_MOD or SEQ_MOD, self.count[b.start] - self.count[a.start]
        return k if k * self.least <= heard <= k * (MOST_HEARD * nv + self.cfg.step) else 0

    def _judge(self, c):
        if self.last and c.start - self.last[0].start < self.cfg.voiced_slots(self.bps):
            return []                               # overlaps the block just accepted
        if self.locked:
            k = self._blocks_between(self.last[0], c)
            if k and c.margin >= LOCKED_MARGIN + max(self.last[0].margin, 0) / 5:
                return self._accept(c, self.last[1] + k)
            return []
        chain = self._chain(c)
        if chain:
            out = self._accept(chain[0], self._index(chain[0]))
            for a, b in zip(chain, chain[1:]):
                out += self._accept(b, self.last[1] + self._blocks_between(a, b))
            return out
        if c.margin >= self.cfg.single_margin:
            return self._accept(c, self._index(c))
        if not any(p.start == c.start and p.payload == c.payload for p in self.pending):
            self.pending = [p for p in self.pending if c.start - p.start <= 4 * self.cfg.max_span] + [c]
        return []

    def _chain(self, c):
        """Two or three candidates ending in c that vouch for each other, or None. Chance CRC passes
        line up now and then, so two of them also have to be clearer than noise."""
        def before(b):
            return [p for p in reversed(self.pending) if 1 <= self._blocks_between(p, b) <= 2]
        for p in before(c):
            if (p.margin + c.margin) / 2 >= self.cfg.pair_margin:
                return [p, c]
        for p in before(c):
            for o in before(p):
                if (o.margin + p.margin + c.margin) / 3 >= self.cfg.triple_margin:
                    return [o, p, c]
        return None

    def _index(self, c):
        """Block index of a find with no lock: its number, and the voiced slots heard before it.
        The receiver hears more or fewer voiced slots than the sender fills, so it goes by the
        blocks found so far when it can. A first find beyond the message's start is a guess."""
        per, at, base = self.cfg.voiced_slots(self.bps) + self.cfg.step / 4, 0, 0
        if self.last:
            at, base = self.count[self.last[0].start], self.last[1]
            if base > self.first[1]:
                per = (at - self.count[self.first[0].start]) / (base - self.first[1])
        est = base + (self.count[c.start] - at) / per
        i = c.seq + SEQ_MOD * max(0, round((est - c.seq) / SEQ_MOD))
        while self.last and i <= base:
            i += SEQ_MOD
        return i

    def _accept(self, c, idx):
        out = []
        if self.last:
            a, ia = self.last
            for i in range(ia + 1, idx):            # blocks that went by unheard, spaced evenly
                at = [a.end + 1 + (c.start - a.end - 1) * (i - ia - 1 + e) // (idx - ia - 1) for e in (0, 1)]
                out.append(DecodedBlock(i, at[0] + self.first_slot, max(at[0], at[1] - 1) + self.first_slot, b"", False, 0))
        else:
            self.first = (c, idx)
        self.last, self.locked, self.pending = (c, idx), True, []
        out.append(DecodedBlock(idx, c.start + self.first_slot, c.end + self.first_slot, c.payload, True,
                                int(round(255 * min(max(c.quality, 0.0), 1.0)))))
        return out
