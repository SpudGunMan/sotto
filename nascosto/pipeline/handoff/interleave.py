"""Several packets interleaved over one shared stretch of slots. Gemini's first draft, 2026-12-30, unreviewed.

Written by Gemini from TUNING.md's first idea; Claude condensed it (same layout, search and thresholds; the planner's
branch for messages longer than 384 slots a group is left out). Place (slot s, column c) of a group of G goes to block
(s + c) % G. The receiver looks for (start, span, G) by how well the repeated bits agree, then decodes the likeliest.
SPDX-License-Identifier: MIT
"""
from __future__ import annotations

from dataclasses import dataclass
from functools import lru_cache
import math

import numpy as np

from nascosto.c2_fec import framing, hiss_fec, polar

COLS = 168
HISS_COLS = 120
STEP = 32
_SEED_TAG = 0x49000000


@dataclass(frozen=True)
class InterleaveConfig:
    block_bytes: int = 16
    coded_bits: int = 1024
    kernel: str = "boxplus"
    list_size: int = 32
    crc_bits: int = 16
    group_sizes: tuple[int, ...] = (
        1,
        2,
        3,
        4,
        5,
        6,
    )
    spans: tuple[int, ...] = tuple(range(32, 385, 32))
    min_slots_per_block: int = 32
    min_block_info: float = 200.0       # in the units of the weights that plan() gets
    first_threshold: float = 3.5
    group_threshold: float = 1.0
    min_probe_info: float = 72.0
    medium_coherence_z: float = 2.5
    strong_coherence_z: float = 4.0
    max_trials_per_12s: int = 280

    @property
    def info_bits(self) -> int:
        return self.block_bytes * 8 + self.crc_bits


@dataclass(frozen=True)
class Group:
    start_slot: int
    span: int
    n_blocks: int


@dataclass(frozen=True)
class Found:
    start_slot: int
    end_slot: int               # one past the last
    order_in_group: int
    payload: bytes
    margin: float


@lru_cache(maxsize=None)
def _layout(span: int, g: int, n: int) -> tuple[np.ndarray, np.ndarray]:
    """For each place of a stretch: its block, and its coded bit."""
    block = (np.arange(span)[:, None] + np.arange(COLS)[None, :]) % g
    coded = np.empty((span, COLS), np.int64)
    for b in range(g):
        hiss, modeh = block[:, :HISS_COLS] == b, block[:, HISS_COLS:] == b
        idx = np.arange(hiss.sum() + modeh.sum()) * polar.stride(n) % n
        coded[:, :HISS_COLS][hiss] = idx[:hiss.sum()]
        coded[:, HISS_COLS:][modeh] = idx[hiss.sum():]
    return block.ravel(), coded.ravel()


def _whitening(span: int, g: int) -> np.ndarray:
    return hiss_fec._whitening(span, _SEED_TAG | span << 8 | g)


def _pairs(max_span: int, cfg: InterleaveConfig) -> list[tuple[int, int]]:
    return [(s, g) for s in cfg.spans if s <= max_span for g in cfg.group_sizes if s >= cfg.min_slots_per_block * g]


def _info(soft: np.ndarray) -> np.ndarray:
    """Bits of information in soft values, in nats."""
    a = np.minimum(np.abs(soft), 50.0)
    e = np.exp(-a)
    return np.sum(1.0 - (np.log1p(e) + a * e / (1.0 + e)) / math.log(2.0), axis=-1)


def plan(weights: np.ndarray, n_blocks: int, cfg: InterleaveConfig = InterleaveConfig()) -> list[Group]:
    """Groups that cover the clip, chosen so that the poorest block gets as much weight as possible; of equals, the
    fewest groups. Fewer blocks than asked when the poorest would get under min_block_info."""
    units = len(weights) // STEP
    cum = np.concatenate([[0.0], np.cumsum(np.maximum(np.asarray(weights, float), 0))])
    moves = [(s // STEP, s, g) for s, g in _pairs(units * STEP, cfg)]
    each = lambda t, s, g: (cum[t * STEP + s] - cum[t * STEP]) / g
    worst = np.full((units + 1, n_blocks + 1), -1.0)
    worst[0, 0] = math.inf
    for t in range(units):
        for k in range(n_blocks):
            if worst[t, k] < 0:
                continue
            for du, s, g in moves:
                if t + du <= units and k + g <= n_blocks:
                    worst[t + du, k + g] = max(worst[t + du, k + g], min(worst[t, k], each(t, s, g)))
    for m in range(n_blocks, 0, -1):
        floor = worst[units, m]
        if floor < cfg.min_block_info:
            continue
        best, came = {(0, 0): (0, 10 ** 9)}, {}
        for t in range(units):
            for k in range(m):
                if (t, k) not in best:
                    continue
                for du, s, g in moves:
                    to = (t + du, k + g)
                    if to[0] > units or to[1] > m or each(t, s, g) < floor - 1e-9:
                        continue
                    cand = (best[t, k][0] - 1, min(best[t, k][1], s))
                    if to not in best or cand > best[to]:
                        best[to], came[to] = cand, (t, k, s, g)
        out, at = [], (units, m)
        while at[1]:
            t, k, s, g = came[at]
            out.append(Group(t * STEP, s, g))
            at = (t, k)
        return out[::-1]
    return []


def encode(packets: list[bytes], groups: list[Group], n_slots: int,
           cfg: InterleaveConfig = InterleaveConfig()) -> np.ndarray:
    """[n_slots, 168] bits; slots outside every group are 0."""
    if len(packets) != sum(g.n_blocks for g in groups):
        raise ValueError("as many packets as places in the groups, please")
    out, at = np.zeros((n_slots, COLS), np.uint8), 0
    for grp in groups:
        data = np.frombuffer(b"".join(packets[at:at + grp.n_blocks]), np.uint8).reshape(grp.n_blocks, cfg.block_bytes)
        at += grp.n_blocks
        bits = np.unpackbits(data, axis=1)
        crc = framing.crc(bits, cfg.crc_bits)[:, None] >> np.arange(cfg.crc_bits - 1, -1, -1) & 1
        coded = polar.encode(np.concatenate([bits, crc], 1).astype(np.uint8), cfg.coded_bits, None)
        block, index = _layout(grp.span, grp.n_blocks, cfg.coded_bits)
        out[grp.start_slot:grp.start_slot + grp.span] = (coded[block, index] ^ _whitening(grp.span, grp.n_blocks)).reshape(-1, COLS)
    return out


def _try(soft: np.ndarray, cfg: InterleaveConfig) -> list[tuple[bytes, float] | None]:
    nb = 8 * cfg.block_bytes
    out = []
    for s, guess in zip(soft, polar.decode(soft, cfg.info_bits, cfg.list_size, cfg.kernel, 0.8, None)):
        crc = guess[:, nb:].astype(np.int64) @ (1 << np.arange(cfg.crc_bits - 1, -1, -1))
        info = guess[framing.crc(guess[:, :nb], cfg.crc_bits) == crc].astype(np.uint8)
        if not len(info):
            out.append(None)
            continue
        margin = framing.surprise(np.repeat(s[None], len(info), 0), polar.encode(info, cfg.coded_bits, None), cfg.info_bits)
        i = int(np.argmax(margin))
        out.append((np.packbits(info[i, :nb]).tobytes(), float(margin[i])))
    return out


def decode(llr: np.ndarray, pattern_row: int | None, cfg: InterleaveConfig = InterleaveConfig()) -> list[Found]:
    """llr: [slots, 168] in nats, positive for a 1. pattern_row None is taken as 0."""
    llr = np.asarray(llr, float)
    n, N = len(llr), cfg.coded_bits
    if not np.any(llr):
        return []

    def soft_of(a, s, g, power=1):
        block, index = _layout(s, g, N)
        v = llr[a:a + s].ravel()
        v = v * (1.0 - 2.0 * _whitening(s, g)) if power == 1 else v ** power
        return np.bincount(block * N + index, v, g * N)

    cands = []
    for s, g in _pairs(n, cfg):
        for a in range(-(pattern_row or 0) % STEP, n - s + 1, STEP):
            one = soft_of(a, s, g)
            if _info(one.reshape(g, N)).max() < cfg.min_probe_info:
                continue
            two, four = soft_of(a, s, g, 2), soft_of(a, s, g, 4)
            var = 2.0 * (two @ two - four.sum())
            cands.append(((one @ one - two.sum()) / math.sqrt(var) if var > 0 else 0.0, s, g, a))
    cands.sort(reverse=True)
    left = max(cfg.max_trials_per_12s, round(cfg.max_trials_per_12s * n / 375))
    covered, found, later = np.zeros(n, bool), [], []

    def sure(tried):
        m = [r[1] for r in tried.values() if r]
        return any(x >= cfg.first_threshold for x in m) or sum(x >= cfg.group_threshold for x in m) > 1

    def probe(a, s, g, tried, count):
        nonlocal left
        if covered[a:a + s].any():
            return
        soft = soft_of(a, s, g).reshape(g, N)
        for b in [int(b) for b in np.argsort(-_info(soft)) if int(b) not in tried][:count]:
            if left <= 0:
                return
            tried[b] = _try(soft[b:b + 1], cfg)[0]
            left -= 1
            if sure(tried):
                rest = [b for b in range(g) if b not in tried]
                if rest:
                    tried.update(zip(rest, _try(soft[rest], cfg)))
                    left -= len(rest)
                covered[a:a + s] = True
                found.extend(Found(a, a + s, b, *tried[b]) for b in range(g) if tried[b] and tried[b][1] >= cfg.group_threshold)
                return
        if len(tried) < g:
            later.append((a, s, g, tried))

    for z, s, g, a in cands:
        probe(a, s, g, {}, g if z >= cfg.strong_coherence_z else 2 if z >= cfg.medium_coherence_z else 1)
    for a, s, g, tried in list(later):
        probe(a, s, g, tried, 1)
    return sorted(found, key=lambda f: (f.start_slot, f.order_in_group))
