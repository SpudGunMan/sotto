"""Unit and false-alarm tests for interleaved multi-block polar FEC (c2_fec/interleave.py).
SPDX-License-Identifier: MIT"""
from __future__ import annotations

from dataclasses import replace

import numpy as np
import pytest

from nascosto.c2_fec import (
    Group,
    InterleaveConfig,
    InterleavedFec,
    group_spans,
    interleave as I,
)
from nascosto.contracts import HISS_LLR_PER_NAT, HissSlotRx, WmSlotRx
from nascosto.pipeline.link import Run, runs_from_blocks


def _to_rx_slots(bits: np.ndarray, sigma_hiss: float, sigma_mh: float, rng: np.random.Generator,
                 shift: int = 0, voiced_mask: np.ndarray | None = None):
    """Turn encoded [n, 168] bits into noisy HissSlotRx + WmSlotRx shifted by `shift` slots."""
    n = len(bits)
    # Hiss LLRs: signal + noise, true LLR = 2 * y / sigma^2
    s_h = 2.0 * bits[:, :120] - 1.0
    y_h = s_h + rng.normal(0.0, sigma_hiss, s_h.shape)
    L_h = 2.0 * y_h / (sigma_hiss ** 2)
    q_h = np.clip(np.round(L_h * HISS_LLR_PER_NAT), -127, 127).astype(int)
    hiss = [HissSlotRx(shift + j, tuple(v), 0.0, 0.0) for j, v in enumerate(q_h.tolist())]

    s_m = 2.0 * bits[:, 120:] - 1.0
    y_m = s_m + rng.normal(0.0, sigma_mh, s_m.shape)
    L_m = 2.0 * y_m / (sigma_mh ** 2)
    q_m = np.clip(np.round(L_m * 16), -127, 127).astype(int)
    vm = np.ones(n, bool) if voiced_mask is None else np.asarray(voiced_mask, bool)
    modeh = [
        WmSlotRx(shift + j, 255, 48, tuple(v), 140.0, 0.0, 0.0) if vm[j] else WmSlotRx(shift + j, 0, 0, (), 0.0, 0.0, 0.0)
        for j, v in enumerate(q_m.tolist())
    ]
    return hiss, modeh


def test_plan_invariants_and_long_clips():
    cfg = InterleaveConfig(min_block_info=2.8)
    # Long 20 s clip (~625 slots), uneven speech energy
    rng = np.random.default_rng(1)
    w = rng.uniform(0.02, 0.08, 625).astype(np.float32)
    groups = I.plan(w, 9, cfg)
    assert groups
    assert groups[0].start_slot == 0
    for a, b in zip(groups, groups[1:]):
        assert a.start_slot + a.span == b.start_slot
    assert sum(g.span for g in groups) == 625 // 32 * 32
    n_sent = sum(g.n_blocks for g in groups)
    assert 1 <= n_sent <= 9
    sp = group_spans(groups)
    assert len(sp) == n_sent and sum(sp) == sum(g.span for g in groups)
    assert all(s >= cfg.min_slots_per_block for s in sp)
    # Empty / degenerate inputs
    assert I.plan(np.zeros(0), 5, cfg) == []
    assert I.plan(w, 0, cfg) == []
    assert I.plan(w[:16], 2, cfg) == []


def test_roundtrip_interleaved_hiss_and_modeh_with_late_start():
    rng = np.random.default_rng(7)
    cfg = InterleaveConfig(min_block_info=2.0, list_size=32)
    fec = InterleavedFec(cfg)
    n_slots = 352
    w = np.full(n_slots, 0.05, np.float32)
    vm = np.ones(n_slots, bool)
    packets = [rng.bytes(16) for _ in range(6)]
    h_tx, m_tx, groups = fec.encode_both(packets, vm, w)
    assert sum(g.n_blocks for g in groups) == 6
    grid = I.encode(packets, groups, n_slots, cfg)

    # Prepend 22 leading silence/noise slots so sender slot 0 sits at receiver slot 22
    lead = 22
    full = np.vstack([np.zeros((lead, I.COLS), np.uint8), grid])
    h_rx, m_rx = _to_rx_slots(full, sigma_hiss=5.0, sigma_mh=3.0, rng=rng)
    # Zero out the leading slots so they look like pure noise
    for j in range(lead):
        noise_h = tuple(rng.integers(-4, 5, 120).tolist())
        h_rx[j] = HissSlotRx(j, noise_h, 0.0, -3.0)
        m_rx[j] = WmSlotRx(j, 0, 0, (), 0.0, 0.0, -3.0)
    pattern_row = (-lead) % 64
    blocks = fec.decode_hiss(h_rx, m_rx, pattern_row=pattern_row)
    assert [b.payload for b in blocks] == packets
    runs = runs_from_blocks(blocks)
    assert len(runs) == 1 and runs[0].packets == packets
    assert runs[0].start_slot == lead


def test_lost_block_inside_interleaved_group_splits_run():
    rng = np.random.default_rng(11)
    cfg = InterleaveConfig(min_block_info=0.0, list_size=32)
    fec = InterleavedFec(cfg)
    grp = [Group(0, 192, 4)]
    packets = [bytes([i] * 16) for i in range(4)]
    grid = I.encode(packets, grp, 192, cfg)
    # Erase block 1's places completely so only blocks 0, 2, 3 decode
    block_map, _ = I._layout(192, 4, cfg.coded_bits)
    h_rx, m_rx = _to_rx_slots(grid, sigma_hiss=3.5, sigma_mh=2.5, rng=rng)
    bmat = block_map.reshape(192, I.COLS)
    h_mod = []
    for j, s in enumerate(h_rx):
        arr = np.array(s.llr, int)
        arr[bmat[j, :120] == 1] = 0
        h_mod.append(HissSlotRx(j, tuple(arr.tolist()), 0.0, 0.0))
    m_mod = []
    for j, s in enumerate(m_rx):
        arr = np.array(s.llr, int)
        arr[bmat[j, 120:] == 1] = 0
        m_mod.append(WmSlotRx(j, 255, 48, tuple(arr.tolist()), 140.0, 0.0, 0.0))
    blocks = fec.decode_hiss(h_mod, m_mod, pattern_row=0)
    assert [b.payload for b in blocks] == [packets[0], packets[2], packets[3]]
    runs = runs_from_blocks(blocks)
    assert runs == [
        Run(0, [packets[0]]),
        Run(96, [packets[2], packets[3]]),
    ]


def test_short_last_packet_roundtrips():
    rng = np.random.default_rng(19)
    cfg = InterleaveConfig(min_block_info=0.0, list_size=32)
    fec = InterleavedFec(cfg)
    grp = [Group(0, 128, 2)]
    packets = [rng.bytes(16), b"short7!"]
    grid = I.encode(packets, grp, 128, cfg)
    h_rx, m_rx = _to_rx_slots(grid, sigma_hiss=3.5, sigma_mh=2.5, rng=rng)
    blocks = fec.decode_hiss(h_rx, m_rx, pattern_row=0)
    assert [b.payload for b in blocks] == packets


def test_mode_h_alone_arbitrary_slot_offset():
    rng = np.random.default_rng(23)
    cfg = InterleaveConfig(min_block_info=0.0, list_size=32, group_sizes=(1, 2), spans=(64, 128))
    fec = InterleavedFec(cfg)
    grp = [Group(0, 64, 1)]
    packets = [rng.bytes(16)]
    grid = I.encode(packets, grp, 64, cfg)
    # Non-multiple-of-32 lead (5 slots) to verify blind Mode H search (pattern_row=None)
    lead = 5
    full = np.vstack([np.zeros((lead, I.COLS), np.uint8), grid])
    _, m_rx = _to_rx_slots(full, sigma_hiss=10.0, sigma_mh=1.2, rng=rng)
    for j in range(lead):
        m_rx[j] = WmSlotRx(j, 0, 0, (), 0.0, 0.0, -3.0)
    blocks = fec.decode_slots(m_rx)
    assert len(blocks) == 1
    assert blocks[0].payload == packets[0]
    assert blocks[0].start_slot == lead


def test_no_false_alarms_on_noise_and_unmarked_speech():
    """Verify InterleavedFec produces zero false blocks on white-noise LLRs and unmarked speech LLRs."""
    rng = np.random.default_rng(42)
    cfg = InterleaveConfig(list_size=32)
    # 1. Realistic hiss-like + Mode-H-like random noise LLRs across 12 clips x 384 slots
    for trial in range(12):
        llr = np.zeros((384, I.COLS), np.float32)
        llr[:, :120] = rng.normal(0.0, 0.25, (384, 120))
        llr[:, 120:] = cfg.voiced_cap * np.tanh(rng.normal(0.0, 0.6, (384, 48)) / cfg.voiced_cap)
        # Try with known pattern_row (hiss locked) and with stronger LLR scale (worst-case probe trigger)
        found = I.decode(llr, pattern_row=trial % 64, cfg=cfg)
        assert found == [], f"false alarm on noise trial {trial}: {found}"

    # 2. High-variance / bursty unmarked-speech-like LLRs (triggers polar probing aggressively)
    for trial in range(6):
        llr = np.zeros((256, I.COLS), np.float32)
        burst = (rng.random((256, 1)) < 0.35).astype(np.float32)
        llr[:, :120] = rng.normal(0.0, 0.45, (256, 120)) * (0.3 + 1.5 * burst)
        # Natural unmarked speech leans slightly negative on Mode H; whitening must break it up
        llr[:, 120:] = cfg.voiced_cap * np.tanh((rng.normal(-0.3, 0.9, (256, 48)) * burst) / cfg.voiced_cap)
        found = I.decode(llr, pattern_row=0, cfg=cfg)
        assert found == [], f"false alarm on bursty unmarked speech trial {trial}: {found}"


def _found(rng, lost=(), whole=True):
    """Three groups of packets through the coder, and what is found with some groups wiped out."""
    cfg = InterleaveConfig(min_block_info=0.0)
    groups = [Group(0, 64, 2), Group(64, 64, 2), Group(128, 64, 1)]
    packets = [rng.bytes(16) for _ in range(5)]
    llr = 3.0 * (2.0 * I.encode(packets, groups, 192, cfg, whole=whole) - 1).astype(np.float32)
    for k in lost:
        llr[64 * k:64 * (k + 1)] = 0
    return packets, I.decode(llr, pattern_row=0, cfg=cfg)


def test_a_whole_message_is_known_from_its_first_and_last_packet():
    rng = np.random.default_rng(7)
    packets, found = _found(rng)
    assert [f.payload for f in found] == packets and I.whole(found)
    for k in range(3):
        _, found = _found(rng, lost=(k,))
        assert found and not I.whole(found), f"group {k} is missing"
    _, found = _found(rng, whole=False)         # the sender held packets back
    assert len(found) == 5 and not I.whole(found)
    assert not I.whole([])


def test_a_second_try_keeps_what_was_found_and_adds_the_rest():
    rng = np.random.default_rng(11)
    cfg = InterleaveConfig(min_block_info=0.0)
    fec = InterleavedFec(cfg)
    groups = [Group(0, 96, 3), Group(96, 64, 1)]
    packets = [rng.bytes(16) for _ in range(4)]
    grid = I.encode(packets, groups, 160, cfg)
    block = I._layout(96, 3, cfg.coded_bits)[0].reshape(96, -1)
    h_rx, m_rx = _to_rx_slots(grid, sigma_hiss=0.5, sigma_mh=0.5, rng=rng)
    # wipe out the second block of the first group, and all of the second group
    bad_h = [replace(s, llr=tuple(0 if j >= 96 or block[j, c] == 1 else v for c, v in enumerate(s.llr))) for j, s in enumerate(h_rx)]
    bad_m = [replace(s, llr=tuple(0 if j >= 96 or block[j, 120 + c] == 1 else v for c, v in enumerate(s.llr)))
             for j, s in enumerate(m_rx)]
    assert [b.payload for b in fec.decode_hiss(bad_h, bad_m, 0)] == [packets[0], packets[2]]
    assert not fec.last_whole
    sent = fec.sent_bits(160)
    assert np.array_equal(sent != 0, np.concatenate([block != 1, np.zeros((64, I.COLS), bool)]))
    assert np.array_equal((sent > 0)[sent != 0], (grid > 0)[sent != 0])
    assert [b.payload for b in fec.decode_again(h_rx, m_rx, 0)] == packets
    assert fec.last_whole


def test_repeats_tell_what_was_sent_before_any_block_is_decoded():
    rng = np.random.default_rng(12)
    cfg = InterleaveConfig(min_block_info=0.0)
    packets = [rng.bytes(48)]
    grid = I.encode(packets, [Group(0, 320, 1)], 320, cfg)
    h_rx, m_rx = _to_rx_slots(grid, sigma_hiss=3.0, sigma_mh=3.0, rng=rng)
    fec = InterleavedFec(cfg)
    expected = fec.expected_bits(h_rx, m_rx, 0)[:, :I.HISS_COLS]
    sent, own = 2.0 * grid[:, :I.HISS_COLS] - 1, np.array([s.llr for s in h_rx], float)
    assert np.abs(expected).max() <= 1.0
    alone = float(np.mean(np.sign(own) == sent))
    together = float(np.mean(np.sign(expected) == sent))
    assert together > alone + 0.15, (alone, together)
    # each bit is judged by its repeats alone: its own noise has no say
    assert abs(np.corrcoef((expected * sent).ravel(), (own * sent).ravel())[0, 1]) < 0.02
    # once the block is decoded the bits are sure, and nothing comes out of noise
    assert [b.payload for b in fec.decode_hiss(h_rx, m_rx, 0)] == packets
    assert np.array_equal(fec.expected_bits(h_rx, m_rx, 0)[:, :I.HISS_COLS], sent)
    h_no, m_no = _to_rx_slots(np.zeros_like(grid), sigma_hiss=1e3, sigma_mh=1e3, rng=rng)
    assert not np.any(InterleavedFec(cfg).expected_bits(h_no, m_no, 0))


def test_a_message_is_cut_to_waste_little():
    cfg = InterleaveConfig()
    for n in (1, 8, 23, 48, 64, 65, 97, 200):
        packets = I.cut(bytes(range(n)), cfg)
        size = I.size_of(packets, cfg)
        assert b"".join(packets) == bytes(range(n))
        cost = len(packets) * cfg.info_bits(size)
        assert cost == min(-(-n // b) * cfg.info_bits(b) for b in cfg.block_sizes)
    assert len(I.cut(bytes(64), cfg)) == 1


@pytest.mark.parametrize("n_bytes, n_slots", ((8, 40), (47, 375), (100, 940)))
def test_messages_of_any_length_come_through_and_their_size_is_found(n_bytes, n_slots):
    rng = np.random.default_rng(n_bytes)
    cfg = InterleaveConfig()
    packets = I.cut(rng.bytes(n_bytes), cfg)
    groups = I.plan(np.ones(n_slots), len(packets), cfg)
    assert sum(g.n_blocks for g in groups) == len(packets)          # even where they can't fill the clip
    grid = I.encode(packets, groups, n_slots, cfg)
    y = 2.0 * grid - 1.0 + rng.normal(0, 2.4, grid.shape)
    found = I.decode(2 * y / 2.4 ** 2, 0, cfg)
    assert [f.payload for f in found] == packets and I.whole(found)


def test_one_long_block_beats_short_ones():
    """The same 48 bytes at the same noise, 6 times each way."""
    def arrived(sizes):
        cfg = InterleaveConfig(block_sizes=sizes, list_size=32)
        n = 0
        for seed in range(6):
            rng = np.random.default_rng(seed)
            packets = I.cut(rng.bytes(48), cfg)
            grid = I.encode(packets, [Group(0, 96, len(packets))], 96, cfg)
            y = 2.0 * grid - 1.0 + rng.normal(0, 4.7, grid.shape)
            n += I.whole(I.decode(2 * y / 4.7 ** 2, 0, cfg))
        return n
    assert arrived((48,)) > arrived((16,))
