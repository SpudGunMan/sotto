"""Interleaved polar FEC over C3's hiss and Mode H (contract version 3).

A message is one long block where it can be: up to 64 bytes in 4096 coded bits. One long block gets through with about a
quarter less information than the same message in three or four short ones, and a message counts only as a whole.
Several packets of a longer message share one stretch of slots so strong and weak seconds average out:
place (slot s, column c) of a group of G blocks goes to block (s + c) % G, and each block's
places cycle through its length-N polar codeword with a golden-ratio stride.

Each group uses an orthogonal whitening seed derived from (span, G, size). The receiver ranks
candidate (start, span, G, size) windows by the repeated-bit coherence statistic (squared sum of
aligned LLRs minus sum of squares, normalized to a z-score) and polar-decodes the likeliest
candidates first, confirming blocks with CRC + framing.surprise().

Each decoded block k in 0..G-1 of a group [a, a + span) is reported with its proportional
contiguous sub-interval [a + (k * span) // G, a + ((k + 1) * span) // G - 1], so adjacent
blocks meet cleanly, any lost block inside a group leaves a gap for runs_from_blocks(), and
timed_events() receives an accurate per-packet slot position.

A message's packets are all of one size out of cfg.block_sizes, chosen to waste little (cut()).

The CRC also says which group is the message's first and which its last, at no cost in bits: a mark is XORed into it,
as the padding count is. So the receiver knows when it has the whole message (whole()). A sender that had to hold
packets back leaves out the last mark, and its message never counts as whole.
SPDX-License-Identifier: MIT
"""
from __future__ import annotations

from dataclasses import dataclass, replace
from functools import lru_cache
import math
from typing import Sequence, Union

import numpy as np

from nascosto.contracts import (
    HISS_LLR_PER_NAT,
    HISS_SLOT_BITS,
    WM_MAX_BITS,
    DecodedBlock,
    HissSlotRx,
    HissSlotTx,
    WmSlotRx,
    WmSlotTx,
)

from . import framing, hiss_fec, polar

COLS = HISS_SLOT_BITS + WM_MAX_BITS
HISS_COLS = HISS_SLOT_BITS
WM_LLR_PER_NAT = 16
STEP = 32
_SEED_TAG = 0x49000000
FIRST = 32                  # marks in the CRC, above the padding count of 0 to 31
LAST = 64


@dataclass(frozen=True)
class InterleaveConfig:
    """Shared TX/RX layout parameters and receiver thresholds for interleaved polar groups."""
    block_sizes: tuple[int, ...] = (    # bytes
        8,
        12,
        16,
        20,
        24,
        26,
        28,
        30,
        32,
        34,
        36,
        38,
        40,
        42,
        44,
        46,
        48,
        50,
        52,
        54,
        56,
        58,
        60,
        62,
        64,
    )
    coded_bits: int = 4096              # of a large block; see coded()
    kernel: str = "boxplus"
    list_size: int = 256
    crc_bits: int = 16
    group_sizes: tuple[int, ...] = (
        1,
        2,
        3,
        4,
    )
    spans: tuple[int, ...] = (
        32,
        64,
        96,
        128,
        160,
        192,
        224,
        256,
        288,
        320,
        352,
        384,
        416,
        448,
    )
    min_slots_per_block: int = 32
    min_block_info: float = 2.8         # in the units of slot_weights() passed to plan()
    voiced_trust: float = 0.6
    voiced_cap: float = 2.5             # per-bit tanh soft-clip (nats) for Mode H LLRs
    first_threshold: float = 3.5        # surprise (bits) to confirm a group from one block
    blind_first_threshold: float = 7.5  # higher bar when pattern_row is None (every slot tried)
    group_threshold: float = 1.0        # surprise (bits) for sibling blocks in a confirmed group
    min_probe_info: float = 72.0        # skip candidates whose best block holds less soft MI
    medium_coherence_z: float = 2.5
    strong_coherence_z: float = 4.0
    max_trials_per_12s: int = 4         # the size and place come out of the coherence, so the first try is nearly always it
    blind_trials_per_12s: int = 24
    again_list_size: int = 256          # for the few blocks a second reading tries, whose place is known

    def __post_init__(self):
        if not self.block_sizes or any(b < 1 for b in self.block_sizes):
            raise ValueError(f"block_sizes must be positive: {self.block_sizes}")
        if self.crc_bits not in framing.CRC_POLY:
            raise ValueError(f"crc_bits must be one of {sorted(framing.CRC_POLY)}: {self.crc_bits}")
        if self.coded_bits < 64 or self.coded_bits & (self.coded_bits - 1):
            raise ValueError(f"coded_bits must be a power of two >= 64: {self.coded_bits}")
        if self.kernel not in polar.KERNELS:
            raise ValueError(f"kernel must be one of {polar.KERNELS}: {self.kernel}")
        if not self.group_sizes or any(g < 1 for g in self.group_sizes):
            raise ValueError(f"group_sizes must contain positive integers: {self.group_sizes}")
        if not self.spans or any(s < STEP or s % STEP for s in self.spans):
            raise ValueError(f"spans must be multiples of {STEP}: {self.spans}")

    def info_bits(self, size: int) -> int:
        return size * 8 + self.crc_bits

    def coded(self, size: int) -> int:
        """Coded bits of a block: fewer for a small one, or a short stretch would hold none of them twice, and it is the
        repeats that give a block's place away."""
        n = self.coded_bits
        while n > 1024 and n // 2 >= 7 * self.info_bits(size):
            n //= 2
        return n


@dataclass(frozen=True)
class Group:
    """One interleaved group of n_blocks packets spanning [start_slot, start_slot + span)."""
    start_slot: int
    span: int
    n_blocks: int


@dataclass(frozen=True)
class Found:
    """One decoded packet inside an interleaved group."""
    start_slot: int
    end_slot: int               # one past the last slot of the group
    n_blocks: int               # group size G
    order_in_group: int         # 0 .. G - 1
    payload: bytes
    margin: float
    quality: float
    marks: int = 0              # FIRST, LAST, both or neither
    size: int = 16              # bytes the block holds, padding included


@lru_cache(maxsize=None)
def _layout(span: int, g: int, n: int) -> tuple[np.ndarray, np.ndarray]:
    """For each place of a stretch: its block index (0..g-1) and coded bit index (0..n-1)."""
    block = (np.arange(span)[:, None] + np.arange(COLS)[None, :]) % g
    coded = np.empty((span, COLS), np.int64)
    st = polar.stride(n)
    for b in range(g):
        hiss = block[:, :HISS_COLS] == b
        modeh = block[:, HISS_COLS:] == b
        nh = int(hiss.sum())
        nm = int(modeh.sum())
        idx = np.arange(nh + nm) * st % n
        coded[:, :HISS_COLS][hiss] = idx[:nh]
        coded[:, HISS_COLS:][modeh] = idx[nh:]
    return block.ravel(), coded.ravel()


def _whitening(span: int, g: int, size: int) -> np.ndarray:
    return hiss_fec._whitening(span, _SEED_TAG | size << 17 | span << 8 | g)


def _pairs(max_span: int, cfg: InterleaveConfig) -> list[tuple[int, int]]:
    return [
        (s, g)
        for s in cfg.spans
        if s <= max_span
        for g in cfg.group_sizes
        if s >= cfg.min_slots_per_block * g
    ]


def _info(soft: np.ndarray) -> np.ndarray:
    """Estimated bits of mutual information carried by soft LLR values (in nats)."""
    a = np.minimum(np.abs(soft), 50.0)
    e = np.exp(-a)
    return np.sum(1.0 - (np.log1p(e) + a * e / (1.0 + e)) / math.log(2.0), axis=-1)


def cut(data: bytes, cfg: InterleaveConfig = InterleaveConfig()) -> list[bytes]:
    """A message as packets of one size, the way that takes the fewest bits, checksums and padding included."""
    ways = [(cfg.info_bits(b) * -(-len(data) // b), b) for b in cfg.block_sizes]
    size = min(ways)[1]
    return [data[i:i + size] for i in range(0, len(data), size)]


def size_of(packets: Sequence[bytes], cfg: InterleaveConfig) -> int:
    """The block size for these packets: the smallest that holds the longest."""
    longest = max(map(len, packets))
    fit = [b for b in sorted(cfg.block_sizes) if b >= longest]
    if not fit:
        raise ValueError(f"packet length {longest} exceeds the largest block, {max(cfg.block_sizes)}")
    return fit[0]


def _frame_block(data: bytes, cfg: InterleaveConfig, marks: int = 0, size: int = 16) -> np.ndarray:
    """Pad a short block to size bytes and XOR padding count and marks into the CRC."""
    pad = size - len(data)
    bits = np.unpackbits(np.frombuffer(data + bytes(pad), np.uint8))
    c = int(framing.crc(bits, cfg.crc_bits)[0]) ^ pad ^ marks
    crc_bits = [(c >> i) & 1 for i in range(cfg.crc_bits - 1, -1, -1)]
    return np.concatenate([bits, crc_bits]).astype(np.uint8)


def _unframe_blocks(info: np.ndarray, cfg: InterleaveConfig, size: int):
    """(n, info_bits) -> (crc_ok mask, pad counts, marks, packed byte rows)."""
    nb = 8 * size
    got = info[:, nb:].astype(np.int64) @ (1 << np.arange(cfg.crc_bits - 1, -1, -1))
    extra = framing.crc(info[:, :nb], cfg.crc_bits) ^ got
    marks = extra & (FIRST | LAST)
    pad = extra ^ marks
    data = np.packbits(info[:, :nb], axis=1)
    ok = pad < min(size, FIRST)
    ok &= ((np.arange(size) < size - pad[:, None]) | (data == 0)).all(1)
    return ok, pad, marks, data


def plan(weights: np.ndarray, n_blocks: int, cfg: InterleaveConfig = InterleaveConfig()) -> list[Group]:
    """Partition slots into interleaved groups maximizing the minimum per-block weight;
    among ties, prefer the fewest groups (and widest smallest span). Drops excess blocks
    from the end when the poorest block would fall below cfg.min_block_info."""
    units = len(weights) // STEP
    if units <= 0 or n_blocks <= 0:
        return []
    cum = np.concatenate([[0.0], np.cumsum(np.maximum(np.asarray(weights, float), 0.0))])
    moves = [(s // STEP, s, g) for s, g in _pairs(units * STEP, cfg)]
    if not moves:
        return []
    max_cap = min(n_blocks, units * STEP // cfg.min_slots_per_block)
    if max_cap <= 0:
        return []

    def each(t: int, s: int, g: int) -> float:
        return float(cum[t * STEP + s] - cum[t * STEP]) / g

    worst = np.full((units + 1, max_cap + 1), -1.0)
    worst[0, 0] = math.inf
    for t in range(units):
        for k in range(max_cap):
            if worst[t, k] < 0:
                continue
            wk = worst[t, k]
            for du, s, g in moves:
                nt, nk = t + du, k + g
                if nt <= units and nk <= max_cap:
                    val = min(wk, each(t, s, g))
                    if val > worst[nt, nk]:
                        worst[nt, nk] = val

    # Few blocks can't reach over a long clip: then its end goes unused.
    ends = [int(np.argmax(worst[:, m])) for m in range(max_cap + 1)]
    # Pick the largest block count m whose worst block meets min_block_info; fall back to m=1 if nothing meets it.
    chosen_m = 0
    for m in range(max_cap, 0, -1):
        if worst[ends[m], m] >= cfg.min_block_info:
            chosen_m = m
            break
    if chosen_m == 0:
        for m in range(1, max_cap + 1):
            if worst[ends[m], m] >= 0:
                chosen_m = m
                break
    if chosen_m == 0:
        return []

    end = ends[chosen_m]
    floor = worst[end, chosen_m]
    best: dict[tuple[int, int], tuple[int, int]] = {(0, 0): (0, 10 ** 9)}
    came: dict[tuple[int, int], tuple[int, int, int, int]] = {}
    for t in range(units):
        for k in range(chosen_m):
            if (t, k) not in best:
                continue
            bt, bmin = best[t, k]
            for du, s, g in moves:
                to = (t + du, k + g)
                if to[0] > end or to[1] > chosen_m or each(t, s, g) < floor - 1e-9:
                    continue
                cand = (bt - 1, min(bmin, s))
                if to not in best or cand > best[to]:
                    best[to] = cand
                    came[to] = (t, k, s, g)
    out: list[Group] = []
    at = (end, chosen_m)
    while at[1]:
        t, k, s, g = came[at]
        out.append(Group(t * STEP, s, g))
        at = (t, k)
    return out[::-1]


def encode(packets: Sequence[bytes], groups: Sequence[Group], n_slots: int,
           cfg: InterleaveConfig = InterleaveConfig(), whole: bool = True) -> np.ndarray:
    """Encode packets into a [n_slots, 168] bit matrix; slots outside every group are 0. whole: these are all the
    packets the message has."""
    need = sum(g.n_blocks for g in groups)
    if len(packets) != need:
        raise ValueError(f"expected {need} packets for groups, got {len(packets)}")
    out = np.zeros((n_slots, COLS), np.uint8)
    size = size_of(packets, cfg) if packets else 0
    at = 0
    for i, grp in enumerate(groups):
        marks = (FIRST if i == 0 else 0) | (LAST if whole and i == len(groups) - 1 else 0)
        info = np.stack([_frame_block(p, cfg, marks, size) for p in packets[at:at + grp.n_blocks]])
        at += grp.n_blocks
        coded = polar.encode(info, cfg.coded(size), None)
        block, index = _layout(grp.span, grp.n_blocks, cfg.coded(size))
        bits = coded[block, index] ^ _whitening(grp.span, grp.n_blocks, size)
        out[grp.start_slot:grp.start_slot + grp.span] = bits.reshape(-1, COLS)
    return out


Tried = Union[tuple[bytes, float, float, int], None]      # payload, surprise margin, quality, marks


def _try(soft: np.ndarray, cfg: InterleaveConfig, size: int) -> list[Tried]:
    """Polar-decode each row of soft [batch, N] as blocks of size bytes -> Tried."""
    out: list[Tried] = []
    guesses = polar.decode(soft, cfg.info_bits(size), cfg.list_size, cfg.kernel, 0.8, None)
    for s, guess in zip(soft, guesses):
        ok, pad, marks, data = _unframe_blocks(guess, cfg, size)
        if not ok.any():
            out.append(None)
            continue
        idx = np.flatnonzero(ok)
        info = guess[idx].astype(np.uint8)
        coded = polar.encode(info, cfg.coded(size), None)
        margin = framing.surprise(np.repeat(s[None], len(info), 0), coded, cfg.info_bits(size))
        i = int(np.argmax(margin))
        p_len = size - int(pad[idx[i]])
        c_row = coded[i]
        qual = float((s * (2.0 * c_row - 1.0)).sum() / (np.abs(s).sum() + 1e-12))
        out.append((bytes(data[idx[i], :p_len]), float(margin[i]), qual, int(marks[idx[i]])))
    return out


def _soft(llr: np.ndarray, a: int, s: int, g: int, size: int, n: int, power: int = 1) -> np.ndarray:
    """The soft values of the g blocks of n bits of size bytes that slots a to a + s would hold, one after the other."""
    block, index = _layout(s, g, n)
    v = llr[a:a + s].ravel()
    v = v * (1.0 - 2.0 * _whitening(s, g, size)) if power == 1 else v ** power
    return np.bincount(block * n + index, v, g * n)


Place = tuple[int, int, int, int]       # start slot, span, blocks, block size


def places(llr: np.ndarray, pattern_row: int | None, cfg: InterleaveConfig) -> list[tuple[float, Place]]:
    """Where a group may be, by how well the places that repeat a coded bit agree: (coherence, place), the likeliest first."""
    n = len(llr)
    blind = pattern_row is None
    cands: list[tuple[float, Place]] = []
    for s, g in _pairs(n, cfg):
        for a in range(0 if blind else (-int(pattern_row)) % STEP, n - s + 1, 1 if blind else STEP):
            spread = {}                     # by code length: what the coherence comes to by chance, and how far it strays
            for size in cfg.block_sizes:
                c, bits = (a, s, g, size), cfg.coded(size)
                one = _soft(llr, *c, bits)
                if float(_info(one.reshape(g, -1)).max()) < cfg.min_probe_info:
                    continue
                if len(one) not in spread:
                    two = _soft(llr, *c, bits, 2)
                    spread[len(one)] = two.sum(), math.sqrt(max(2.0 * float(two @ two - _soft(llr, *c, bits, 4).sum()), 0.0))
                mean, stray = spread[len(one)]
                cands.append((float(one @ one - mean) / stray if stray > 0 else 0.0, c))
    cands.sort(reverse=True)
    return cands


def by_repeats(llr: np.ndarray, pattern_row: int | None, cfg: InterleaveConfig = InterleaveConfig()) -> np.ndarray:
    """[slots, 168], -1 to 1: what each bit is expected to be by the other places that hold the same coded bit, in the
    likeliest groups. No block has to be decoded for it."""
    llr = np.asarray(llr, float)
    out = np.zeros(llr.shape)
    taken = np.zeros(len(llr), bool)
    for z, (a, s, g, size) in places(llr, pattern_row, cfg):
        if z < cfg.medium_coherence_z:
            break
        if taken[a:a + s].any():
            continue
        taken[a:a + s] = True
        bits = cfg.coded(size)
        block, index = _layout(s, g, bits)
        total = _soft(llr, a, s, g, size, bits)[block * bits + index] * (1.0 - 2.0 * _whitening(s, g, size))
        out[a:a + s] = np.tanh((total.reshape(s, COLS) - llr[a:a + s]) / 2)
    return out


def decode(llr: np.ndarray, pattern_row: int | None,
           cfg: InterleaveConfig = InterleaveConfig()) -> list[Found]:
    """Decode interleaved groups from [slots, 168] LLRs in nats (positive favours 1).

    When pattern_row is given (from C5's hiss lock), candidate group starts align to the
    sender's mod-32 slot grid. When pattern_row is None (Mode H alone), every slot is searched
    and the stricter blind_first_threshold is enforced."""
    llr = np.asarray(llr, float)
    n = len(llr)
    if n < STEP or not np.any(llr):
        return []

    blind = pattern_row is None
    first_thr = cfg.blind_first_threshold if blind else cfg.first_threshold

    trials = cfg.blind_trials_per_12s if blind else cfg.max_trials_per_12s
    left = max(trials, round(trials * n / 375))
    covered = np.zeros(n, bool)
    found: list[Found] = []
    later: list[tuple[Place, dict[int, Tried]]] = []

    def sure(tried: dict[int, Tried]) -> bool:
        m = [r[1] for r in tried.values() if r is not None]
        if any(x >= first_thr for x in m):
            return True
        if not blind and sum(x >= cfg.group_threshold for x in m) > 1:
            return True
        return blind and sum(x >= cfg.first_threshold for x in m) > 1

    def accept(c: Place, soft: np.ndarray, tried: dict[int, Tried]) -> None:
        a, s, g, size = c
        rest = [j for j in range(g) if j not in tried]
        if rest:
            tried.update(zip(rest, _try(soft[rest], cfg, size)))
        covered[a:a + s] = True
        for j in range(g):
            res = tried.get(j)
            if res is not None and res[1] >= cfg.group_threshold:
                found.append(Found(a, a + s, g, j, *res, size))

    def probe(c: Place, tried: dict[int, Tried], count: int) -> None:
        nonlocal left
        a, s, g, size = c
        if covered[a:a + s].any() or left <= 0:
            return
        soft = _soft(llr, *c, cfg.coded(size)).reshape(g, -1)
        take = [int(b) for b in np.argsort(-_info(soft)) if int(b) not in tried][:min(count, left)]
        if not take:
            return
        tried.update(zip(take, _try(soft[take], cfg, size)))
        if sure(tried):
            accept(c, soft, tried)
            return
        left -= len(take)               # only what comes to nothing counts, so a long message may take many
        if len(tried) < g:
            later.append((c, tried))

    for z, c in places(llr, pattern_row, cfg):
        probe(c, {}, c[2] if z >= cfg.strong_coherence_z else 2 if z >= cfg.medium_coherence_z else 1)
    again, later = later, []
    for c, tried in again:
        probe(c, tried, 1)
    return sorted(found, key=lambda f: (f.start_slot, f.order_in_group))


def whole(found: Sequence[Found]) -> bool:
    """True when found, as decode() gives it, is one whole message: every packet of every group from the one marked
    first to the one marked last, with no slot missing between groups."""
    groups: dict[tuple[int, int, int], list[Found]] = {}
    for f in found:
        groups.setdefault((f.start_slot, f.end_slot, f.n_blocks), []).append(f)
    if not groups:
        return False
    keys = list(groups)
    if any(a[1] != b[0] for a, b in zip(keys, keys[1:])):
        return False
    for i, (k, fs) in enumerate(groups.items()):
        want = (FIRST if i == 0 else 0) | (LAST if i == len(keys) - 1 else 0)
        if [f.order_in_group for f in fs] != list(range(k[2])) or any(f.marks != want for f in fs):
            return False
    return True


def group_spans(groups: Sequence[Group]) -> list[int]:
    """Per-block proportional slot shares summing to sum(g.span for g in groups)."""
    out: list[int] = []
    for grp in groups:
        for k in range(grp.n_blocks):
            a = (k * grp.span) // grp.n_blocks
            b = ((k + 1) * grp.span) // grp.n_blocks
            out.append(b - a)
    return out


class InterleavedFec:
    """High-level TX/RX wrapper pairing InterleaveConfig with C3/C5 contract slots."""

    def __init__(self, cfg: InterleaveConfig | None = None):
        self.cfg = cfg or InterleaveConfig()
        self.last_whole = False         # what decode_hiss found last was one whole message
        self.last_found: list[Found] = []

    def plan(self, weights: np.ndarray, n_blocks: int) -> list[Group]:
        return plan(weights, n_blocks, self.cfg)

    def encode_both(
        self,
        packets: Sequence[bytes],
        voiced_mask: Sequence[bool],
        weights: np.ndarray,
        groups: Sequence[Group] | None = None,
    ) -> tuple[list[HissSlotTx], list[WmSlotTx], list[Group]]:
        """Encode as many packets as fit into interleaved groups over both hiss and Mode H."""
        n_slots = len(voiced_mask)
        gr = list(plan(weights, len(packets), self.cfg) if groups is None else groups)
        n_sent = min(len(packets), sum(g.n_blocks for g in gr))
        if n_sent == 0:
            return [], [WmSlotTx(j, bool(v), 0) for j, v in enumerate(voiced_mask)], []
        grid = encode(packets[:n_sent], gr, n_slots, self.cfg, whole=n_sent == len(packets))
        used_end = max(g.start_slot + g.span for g in gr)
        hiss = [
            HissSlotTx(j, tuple(b))
            for j, b in enumerate(grid[:used_end, :HISS_COLS].tolist())
        ]
        mb = grid[:, HISS_COLS:].tolist()
        modeh = [
            WmSlotTx(j, True, WM_MAX_BITS, tuple(mb[j])) if v and j < used_end else WmSlotTx(j, bool(v), 0)
            for j, v in enumerate(voiced_mask)
        ]
        return hiss, modeh, gr

    def decode_hiss(
        self,
        slots: Sequence[HissSlotRx],
        voiced: Sequence[WmSlotRx] = (),
        pattern_row: int | None = None,
    ) -> list[DecodedBlock]:
        """Decode interleaved blocks from C5's HissSlotRx and/or WmSlotRx lists."""
        self.last_whole, self.last_found = False, []
        grid = self._grid(slots, voiced)
        if grid is None:
            return []
        llr, base = grid
        return self._blocks(decode(llr, None if pattern_row is None else int(pattern_row) + base, self.cfg), base)

    def sent_bits(self, n_slots: int) -> np.ndarray:
        """[n_slots, 168]: the bits of the blocks decode_hiss() found last, as -1 and 1, and 0 where it found none."""
        cfg = self.cfg
        out = np.zeros((max([n_slots] + [f.end_slot for f in self.last_found]), COLS))
        for f in self.last_found:
            span = f.end_slot - f.start_slot
            coded = polar.encode(_frame_block(f.payload, cfg, f.marks, f.size)[None], cfg.coded(f.size), None)[0]
            block, index = _layout(span, f.n_blocks, cfg.coded(f.size))
            sign = 2.0 * (coded[index] ^ _whitening(span, f.n_blocks, f.size)) - 1.0
            out[f.start_slot:f.end_slot] += np.where(block == f.order_in_group, sign, 0.0).reshape(-1, COLS)
        return out[:n_slots]

    def expected_bits(
        self,
        slots: Sequence[HissSlotRx],
        voiced: Sequence[WmSlotRx] = (),
        pattern_row: int | None = None,
    ) -> np.ndarray:
        """[slots, 168], -1 to 1: what each slot of the grid was sent as, for C5 to follow the channel by. Sure in the blocks found last;
        elsewhere what the repeats of each coded bit say."""
        grid = self._grid(slots, voiced)
        if grid is None:
            return np.zeros((0, COLS))
        llr, base = grid
        sent = self.sent_bits(len(llr))
        free = np.where((sent != 0).any(1)[:, None], 0.0, llr)
        return np.where(sent != 0, sent, by_repeats(free, None if pattern_row is None else int(pattern_row) + base, self.cfg))

    def decode_again(
        self,
        slots: Sequence[HissSlotRx],
        voiced: Sequence[WmSlotRx] = (),
        pattern_row: int | None = None,
    ) -> list[DecodedBlock]:
        """After decode_hiss(), with better soft values for the same slots: what it found stays, and only what is missing is
        tried. The missing blocks of a group are in a known place with known marks, so a longer list is safe."""
        cfg, kept = self.cfg, list(self.last_found)
        grid = self._grid(slots, voiced)
        if grid is None:
            return []
        llr, base = grid
        longer = replace(cfg, list_size=max(cfg.list_size, cfg.again_list_size))
        groups: dict[tuple[int, int, int], list[Found]] = {}
        for f in kept:
            groups.setdefault((f.start_slot, f.end_slot, f.n_blocks), []).append(f)
        for (a, b, g), fs in groups.items():
            rest = [j for j in range(g) if j not in {f.order_in_group for f in fs}]
            if not rest:
                continue
            soft = _soft(llr, a, b - a, g, fs[0].size, cfg.coded(fs[0].size)).reshape(g, -1)
            for j, res in zip(rest, _try(soft[rest], longer, fs[0].size)):
                if res is not None and res[1] >= cfg.group_threshold and res[3] == fs[0].marks:
                    kept.append(Found(a, b, g, j, *res, fs[0].size))
        free = llr.copy()
        for a, b, _ in groups:
            free[a:b] = 0.0
        if np.any(free):
            for f in decode(free, None if pattern_row is None else int(pattern_row) + base, cfg):
                if all(f.end_slot <= a or b <= f.start_slot for a, b, _ in groups):
                    kept.append(f)
        return self._blocks(sorted(kept, key=lambda f: (f.start_slot, f.order_in_group)), base)

    def _grid(self, slots: Sequence[HissSlotRx], voiced: Sequence[WmSlotRx]) -> tuple[np.ndarray, int] | None:
        """C5's slots as [slots, 168] LLRs in nats, and the number of the first."""
        cfg = self.cfg
        voiced = [s for s in voiced if s.n_bits in (0, WM_MAX_BITS)]
        numbers = [s.slot_idx for s in slots] + [s.slot_idx for s in voiced]
        if not numbers:
            return None
        base = min(numbers)
        n = max(numbers) - base + 1
        llr = np.zeros((n, COLS), np.float32)
        if slots:
            idx = [s.slot_idx - base for s in slots]
            llr[idx, :HISS_COLS] = np.array([s.llr for s in slots], np.float32) / HISS_LLR_PER_NAT
        v_active = [s for s in voiced if s.n_bits == WM_MAX_BITS]
        if v_active:
            idx = [s.slot_idx - base for s in v_active]
            v_raw = np.array([s.llr for s in v_active], np.float32) * (cfg.voiced_trust / WM_LLR_PER_NAT)
            if cfg.voiced_cap > 0.0:
                v_raw = cfg.voiced_cap * np.tanh(v_raw / cfg.voiced_cap)
            llr[idx, HISS_COLS:] = v_raw

        return llr, base

    def _blocks(self, found: list[Found], base: int) -> list[DecodedBlock]:
        self.last_found = found
        self.last_whole = whole(found)
        out: list[DecodedBlock] = []
        for idx_out, f in enumerate(found):
            span = f.end_slot - f.start_slot
            sub_a = base + f.start_slot + (f.order_in_group * span) // f.n_blocks
            sub_b = base + f.start_slot + ((f.order_in_group + 1) * span) // f.n_blocks - 1
            q8 = int(round(255 * min(max(f.quality, 0.0), 1.0)))
            out.append(DecodedBlock(idx_out, sub_a, sub_b, f.payload, True, q8))
        return out

    def decode_slots(self, slots: Sequence[WmSlotRx]) -> list[DecodedBlock]:
        """Decode from Mode H slots alone (pattern_row unknown)."""
        return self.decode_hiss((), slots, pattern_row=None)
