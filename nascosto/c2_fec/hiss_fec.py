"""C2 for the hiss (contract version 3), with Mode H's bits as extra copies: payload <-> slots.

The hiss is in every slot, voiced or not, so its blocks need none of transport.py's care about voicing:
a block takes `span` slots (fixed, or energy-adaptive from `cfg.spans`) and the next one follows at once.
Its polar code has `cfg.coded_bits` coded bits (default 512; also supports 1024 and 2048), each sent many
times across the whole block, because a single one is worth almost nothing.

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

from ..c3_wm_tx.hiss import N_TONES, PERIOD, SLOT, TONES, UNDER_SPEECH, Loudness
from ..contracts import HISS_LLR_PER_NAT, HISS_SLOT_BITS, WM_MAX_BITS, DecodedBlock, HissSlotRx, HissSlotTx, WmSlotRx, WmSlotTx
from . import framing, polar
from .transport import PayloadTooLong

CODED = 512                                 # default coded bits of a block, before they are repeated
COLS = HISS_SLOT_BITS + WM_MAX_BITS
WM_LLR_PER_NAT = 16                         # C5's units for Mode H
STRIDE = 317                                # places from one coded bit to the next for CODED=512
SEED = 0x4E415346                           # of the whitening bits
LIST = 32                                   # default guesses the decoder keeps alive
DEFAULT_ADAPTIVE_SPANS = (64, 96, 128, 160, 192, 256)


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
    voiced_cap: float = 1.0     # per-bit soft-clip cap (nats) for Mode H after voiced_trust; 0 disables
    coded_bits: int = CODED     # polar code length N: 512, 1024, or 2048
    list_size: int = LIST       # polar SCL list width
    kernel: str = "minsum"      # polar check-node rule: "minsum", "scaled", or "boxplus"
    alpha: float = 0.8          # scaling factor for "scaled" kernel
    design_db: float | None = None  # None: polarization weight; float: GA design Es/N0 (dB)
    spans: tuple[int, ...] | None = None  # adaptive candidate spans, e.g. (64, 96, 128, 160, 192, 256)
    energy_budget: float = 1.0  # cumulative slot weight budget for adaptive span selection

    def __post_init__(self):
        if self.crc_bits not in framing.CRC_POLY:
            raise ValueError(f"crc_bits must be one of {sorted(framing.CRC_POLY)}: {self.crc_bits}")
        if not 1 <= self.block_bytes <= 32 or self.span < 32 or self.span % 32:
            raise ValueError(f"block_bytes {self.block_bytes} (1 to 32) or span {self.span} (a multiple of 32) out of range")
        if self.coded_bits < 64 or (self.coded_bits & (self.coded_bits - 1)) or self.coded_bits < self.n_info:
            raise ValueError(f"coded_bits {self.coded_bits} must be a power of two >= {self.n_info}")
        if self.kernel not in polar.KERNELS:
            raise ValueError(f"kernel must be one of {polar.KERNELS}: {self.kernel}")
        if self.spans is not None:
            if not self.spans or any(s < 32 or s % 32 for s in self.spans):
                raise ValueError(f"spans must be non-empty multiples of 32 >= 32: {self.spans}")

    @property
    def n_info(self) -> int:
        return 8 * self.block_bytes + self.crc_bits

    @property
    def adaptive(self) -> bool:
        return self.spans is not None

    @property
    def active_spans(self) -> tuple[int, ...]:
        return tuple(sorted(self.spans)) if self.spans is not None else (self.span,)


def _span_seed(span: int, adaptive: bool) -> int:
    """Whitening seed. Fixed-span mode keeps SEED (frozen layout); adaptive mode derives an
    orthogonal seed per candidate span so shorter/longer spans never collide on a shared prefix."""
    if not adaptive:
        return SEED
    return (SEED ^ ((span * 0x9E3779B1) & 0xFFFFFFFF)) & 0xFFFFFFFF


@lru_cache(maxsize=32)
def _whitening(span: int, seed: int = SEED) -> np.ndarray:
    """[span * COLS] bits from xorshift32 (13, 17, 5), 32 a step, highest first. They don't repeat within a
    block, so one read half a block off, where the repeated bits would line up, is noise."""
    v, words = seed or 1, []
    for _ in range(-(-span * COLS // 32)):
        v ^= v << 13 & 0xFFFFFFFF
        v ^= v >> 17
        v ^= v << 5 & 0xFFFFFFFF
        words.append(v)
    return np.unpackbits(np.array(words, ">u4").view(np.uint8))[:span * COLS]


@lru_cache(maxsize=32)
def _coded_index(span: int, coded_bits: int = CODED) -> np.ndarray:
    """[span * COLS] which coded bit each place holds, slot by slot."""
    return np.arange(span * COLS) * polar.stride(coded_bits) % coded_bits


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


def slot_weights(pcm: np.ndarray, voiced_mask: Sequence[bool] | None = None,
                 voiced_bonus: float = 0.005) -> np.ndarray:
    """Per-slot relative channel capacity weight (75-tone spectral Shannon-capacity proxy of hiss
    over nominal 0 dB noise + per-tone TX voice self-interference, plus optional Mode H voiced bonus)
    for energy-adaptive and interleaved block planning at TX.

    Normalized against the clip's 300-2700 Hz speech power and scaled to ~0.03-0.055 per slot
    so quiet stretches and clips with dense upper-band (1300-2656 Hz) voice harmonics naturally
    receive lower weights than cleaner stretches."""
    y = np.asarray(pcm, float)
    n_slots = len(y) // SLOT
    if n_slots == 0:
        return np.zeros(0, np.float32)
    ld = Loudness()
    ld.push(np.concatenate([y, np.zeros(Loudness.LEAD)]))
    ms_per_slot = SLOT // 16                                        # 32 ms
    n_ms = n_slots * ms_per_slot
    sp = np.asarray(ld.speech[:n_ms], float)
    pa = np.asarray(ld.pause[:n_ms], float)
    if len(sp) < n_ms:
        sp = np.pad(sp, (0, n_ms - len(sp)))
        pa = np.pad(pa, (0, n_ms - len(pa)))
    sp_s = sp.reshape(n_slots, ms_per_slot).mean(1)
    pa_s = pa.reshape(n_slots, ms_per_slot).mean(1)
    win = np.hanning(SLOT)
    frames = y[:n_slots * SLOT].reshape(n_slots, SLOT) * win[None, :]
    spec = np.abs(np.fft.rfft(frames, axis=1)[:, TONES]) ** 2 * (2.0 / (SLOT * float(np.sum(win ** 2))))
    sig_band = np.convolve(y, Loudness.BAND, "same")
    clip_pwr = float(np.mean(sig_band ** 2)) + 1e-12
    n0_tone = clip_pwr / N_TONES
    h_tone = ((sp_s[:, None] * UNDER_SPEECH[None, :] + pa_s[:, None]) ** 2) / N_TONES
    w = 0.012 * 0.8 * np.sum(np.log2(1.0 + h_tone / (n0_tone + spec)), axis=1)
    if voiced_mask is not None and voiced_bonus > 0:
        vm = np.asarray(voiced_mask[:n_slots], float)
        w = w + voiced_bonus * vm
    return w.astype(np.float32)


def plan_spans(weights: np.ndarray, spans: Sequence[int] = DEFAULT_ADAPTIVE_SPANS,
               budget: float = 1.0) -> list[int]:
    """Partition `len(weights)` slots into consecutive block spans from `spans`, picking the shortest
    span whose cumulative weight meets `budget` (or `max(spans)` if budget isn't met; stops at the
    tail rather than emitting an under-budget stub)."""
    cand = sorted(int(s) for s in spans)
    if not cand:
        raise ValueError("spans must be non-empty")
    w = np.asarray(weights, float)
    n = len(w)
    cs = np.concatenate([[0.0], np.cumsum(w)])
    out: list[int] = []
    pos = 0
    while n - pos >= cand[0]:
        chosen = None
        met = False
        for s in cand:
            if pos + s > n:
                break
            chosen = s
            if cs[pos + s] - cs[pos] >= budget:
                met = True
                break
        if chosen is None:
            break
        if not met and chosen < cand[-1]:
            break
        out.append(chosen)
        pos += chosen
    return out


class HissFec:
    """Implements nascosto.contracts.HissTransport, and FecTransport for Mode H's 48-bit slots.

    encode_hiss and encode_slots of the same payload are the same blocks at the same time. Send
    either or both, and give the receiver what there is: decode_hiss(hiss_slots, voiced_slots)."""

    def __init__(self, cfg: HissConfig | None = None):
        self.cfg = cfg or HissConfig()

    # ---------------------------------------------------------------------------- transmit
    def hiss_capacity_bytes(self, n_slots: int) -> int:
        """Payload bytes that fit in n_slots slots (fixed-span mode)."""
        return n_slots // self.cfg.span * self.cfg.block_bytes

    def adaptive_capacity_bytes(self, weights: np.ndarray) -> int:
        """Payload bytes that fit in `len(weights)` slots under energy-adaptive span planning."""
        return len(plan_spans(weights, self.cfg.active_spans, self.cfg.energy_budget)) * self.cfg.block_bytes

    def capacity_bytes(self, voiced_mask: Sequence[bool], bits_per_slot: int = WM_MAX_BITS) -> int:
        """The same for Mode H. How much of it is voiced doesn't change the size, only the odds."""
        return self.hiss_capacity_bytes(len(voiced_mask))

    def _encode_block(self, chunk: bytes, span: int) -> np.ndarray:
        """[span, COLS] bits for one block of up to block_bytes."""
        cfg = self.cfg
        info = _frame(chunk, cfg)[None, :]
        coded = polar.encode(info, cfg.coded_bits, cfg.design_db)[0]
        bits = coded[_coded_index(span, cfg.coded_bits)] ^ _whitening(span, _span_seed(span, cfg.adaptive))
        return bits.reshape(span, COLS)

    def _grid(self, payload: bytes, n_slots: int) -> np.ndarray:
        """[slots used, COLS] bits (fixed-span mode)."""
        cfg = self.cfg
        if len(payload) > self.hiss_capacity_bytes(n_slots):
            raise PayloadTooLong(f"{len(payload)} bytes offered, {self.hiss_capacity_bytes(n_slots)} fit in {n_slots} slots")
        if not payload:
            return np.zeros((0, COLS), np.uint8)
        info = np.stack([_frame(payload[i:i + cfg.block_bytes], cfg) for i in range(0, len(payload), cfg.block_bytes)])
        bits = polar.encode(info, cfg.coded_bits, cfg.design_db)[:, _coded_index(cfg.span, cfg.coded_bits)] ^ _whitening(
            cfg.span, _span_seed(cfg.span, cfg.adaptive)
        )
        return bits.reshape(-1, COLS)

    def _grid_adaptive(self, payload: bytes, weights: np.ndarray) -> tuple[np.ndarray, list[int]]:
        """([slots used, COLS] bits, spans used) for energy-adaptive mode."""
        cfg = self.cfg
        spans = plan_spans(weights, cfg.active_spans, cfg.energy_budget)
        cap = len(spans) * cfg.block_bytes
        if len(payload) > cap:
            raise PayloadTooLong(f"{len(payload)} bytes offered, {cap} fit in {len(weights)} slots ({len(spans)} blocks)")
        if not payload:
            return np.zeros((0, COLS), np.uint8), []
        n_blocks = -(-len(payload) // cfg.block_bytes)
        used = spans[:n_blocks]
        parts = [
            self._encode_block(payload[k * cfg.block_bytes:(k + 1) * cfg.block_bytes], s)
            for k, s in enumerate(used)
        ]
        return np.concatenate(parts, axis=0), used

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

    def encode_hiss_adaptive(self, payload: bytes, weights: np.ndarray) -> tuple[list[HissSlotTx], list[int]]:
        """Encode payload onto hiss slots using energy-adaptive block spans."""
        grid, used = self._grid_adaptive(payload, weights)
        return [HissSlotTx(j, tuple(b)) for j, b in enumerate(grid[:, :HISS_SLOT_BITS].tolist())], used

    def encode_both_adaptive(self, payload: bytes, voiced_mask: Sequence[bool],
                             weights: np.ndarray) -> tuple[list[HissSlotTx], list[WmSlotTx], list[int]]:
        """Encode payload onto both hiss and Mode H slots using energy-adaptive block spans."""
        grid, used = self._grid_adaptive(payload, weights)
        hiss = [HissSlotTx(j, tuple(b)) for j, b in enumerate(grid[:, :HISS_SLOT_BITS].tolist())]
        mb = grid[:, HISS_SLOT_BITS:].tolist()
        modeh = [WmSlotTx(j, True, WM_MAX_BITS, tuple(mb[j])) if v and j < len(mb) else WmSlotTx(j, bool(v), 0)
                 for j, v in enumerate(voiced_mask)]
        return hiss, modeh, used

    # ----------------------------------------------------------------------------- receive
    def decode_hiss(self, slots: Sequence[HissSlotRx], voiced: Sequence[WmSlotRx] = (),
                    pattern_row: int | None = None) -> list[DecodedBlock]:
        """Every block found, in order. voiced: Mode H's slots, if they were read too, numbered like the
        hiss's. pattern_row: the sender's number, modulo 64, of the slot the receiver calls 0. C5 knows it
        (last_hiss["pattern_row"]). It saves work and finds a few more blocks at the start; without it
        every slot is tried. A block missed between two found ones is reported with crc_ok False and an
        empty payload."""
        dec = HissDecoder(self.cfg, pattern_row)
        out = dec.push(slots, voiced)
        if self.cfg.adaptive:
            out += dec.flush()
        return out

    def decode_slots(self, slots: Sequence[WmSlotRx]) -> list[DecodedBlock]:
        """The same with Mode H alone."""
        dec = HissDecoder(self.cfg)
        out = dec.push((), slots)
        if self.cfg.adaptive:
            out += dec.flush()
        return out


class HissDecoder:
    """The receiver, a few slots at a time. push() returns the blocks that ended in what was pushed.

    Whoever reads the hiss finds the sender's slot number modulo 64, since the hiss's known pattern repeats
    after that many slots. Given that as pattern_row, blocks can only start at a few places: every 64 slots, or
    32 for a span like 96 (or adaptive spans). Without it, or with Mode H alone, a block can start at any slot."""

    def __init__(self, cfg: HissConfig | None = None, pattern_row: int | None = None):
        self.cfg = cfg or HissConfig()
        blind = pattern_row is None
        self.margin = self.cfg.blind_margin if blind else self.cfg.margin
        if blind:
            self.step = 1
        else:
            self.step = gcd(*self.cfg.active_spans, PERIOD)
        self.row = 0 if blind else pattern_row % self.step
        self.start: int | None = None       # slot of the first row kept, the next place to try
        self.llr = np.zeros((0, COLS), np.float32)
        self.last: tuple[int, int] | None = None    # (start_slot, block_idx) of last block found
        self.last_end: int | None = None            # end_slot (inclusive) of last block found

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
        hiss_group = [s for s in slots if s.slot_idx >= self.start]
        if hiss_group:
            self.llr[[s.slot_idx - self.start for s in hiss_group], 0:HISS_SLOT_BITS] = (
                np.array([s.llr for s in hiss_group], np.float32) * (1.0 / HISS_LLR_PER_NAT)
            )
        voiced_group = [s for s in voiced if s.n_bits and s.slot_idx >= self.start]
        if voiced_group:
            arr = np.array([s.llr for s in voiced_group], np.float32) * (self.cfg.voiced_trust / WM_LLR_PER_NAT)
            if self.cfg.voiced_cap > 0:
                cap = np.float32(self.cfg.voiced_cap)
                arr = cap * np.tanh(arr / cap)
            self.llr[[s.slot_idx - self.start for s in voiced_group], HISS_SLOT_BITS:COLS] = arr
        return self._search_adaptive(flush=False) if self.cfg.adaptive else self._search()

    def flush(self) -> list[DecodedBlock]:
        """Finish scanning any remaining buffered slots (used at end-of-stream in adaptive mode)."""
        return self._search_adaptive(flush=True) if self.cfg.adaptive else []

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

    def _gather_span(self, a: int, span: int) -> np.ndarray:
        cfg = self.cfg
        index = _coded_index(span, cfg.coded_bits)
        sign = 1.0 - 2.0 * _whitening(span, _span_seed(span, cfg.adaptive))
        return np.bincount(index, self.llr[a:a + span].ravel() * sign, cfg.coded_bits).astype(np.float32)

    def _search_adaptive(self, flush: bool = False) -> list[DecodedBlock]:
        spans = self.cfg.active_spans
        min_span, max_span = spans[0], spans[-1]
        out: list[DecodedBlock] = []
        a = 0
        n = len(self.llr)
        while a + min_span <= n:
            if not flush and a + max_span > n:
                break
            slot = self.start + a
            if self.last_end is not None and slot <= self.last_end:
                a += self.step
                continue
            avail = [s for s in spans if a + s <= n]
            soft = np.stack([self._gather_span(a, s) for s in avail])
            heard = np.any(soft, axis=1)
            best = None
            if heard.any():
                idx_heard = np.flatnonzero(heard)
                for j, payload, margin, quality in self._decode(idx_heard, soft[heard]):
                    s = avail[int(j)]
                    is_next = self.last_end is not None and slot == self.last_end + 1
                    thresh = self.cfg.next_margin if is_next else self.margin
                    if margin >= thresh and (best is None or margin > best[2]):
                        best = (s, payload, margin, quality)
            if best is not None:
                s, payload, margin, quality = best
                if self.last is not None:
                    _, prev_idx = self.last
                    idx = prev_idx + 1
                else:
                    idx = 0
                self.last = (slot, idx)
                self.last_end = slot + s - 1
                q_int = int(round(255 * min(max(quality, 0.0), 1.0)))
                out.append(DecodedBlock(idx, slot, slot + s - 1, payload, True, q_int))
                a += s
            else:
                a += self.step
        if a > 0:
            self.llr, self.start = self.llr[a:], self.start + a
        return out

    def _gather(self, at: np.ndarray) -> np.ndarray:
        """(batch, coded_bits) soft values of the blocks at these rows, every copy added up."""
        cfg = self.cfg
        index = _coded_index(cfg.span, cfg.coded_bits)
        sign = 1.0 - 2.0 * _whitening(cfg.span, _span_seed(cfg.span, cfg.adaptive))
        return np.stack([np.bincount(index, self.llr[a:a + cfg.span].ravel() * sign, cfg.coded_bits) for a in at])

    def _decode(self, at: np.ndarray, soft: np.ndarray):
        """(row, payload, margin, quality) of the blocks whose CRC passes, by row."""
        if not len(at):
            return
        cfg = self.cfg
        guess = polar.decode(soft, cfg.n_info, cfg.list_size, cfg.kernel, cfg.alpha, cfg.design_db)
        ok, pad = _unframe(guess.reshape(-1, cfg.n_info), cfg)
        ok, pad = ok.reshape(len(at), -1), pad.reshape(len(at), -1)
        r = np.flatnonzero(ok.any(1))
        if not len(r):
            return
        best = ok[r].argmax(1)                                      # the likeliest that passes
        info = guess[r, best]
        coded = polar.encode(info, cfg.coded_bits, cfg.design_db)
        margin = framing.surprise(soft[r], coded, cfg.n_info)
        quality = (soft[r] * (2.0 * coded - 1)).sum(1) / np.maximum(np.abs(soft[r]).sum(1), 1e-9)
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
        self.last_end = slot + span - 1
        out.append(DecodedBlock(index, slot, slot + span - 1, payload, True, int(round(255 * min(max(quality, 0.0), 1.0)))))
        return out
