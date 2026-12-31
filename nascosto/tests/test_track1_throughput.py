"""Track 1 unit tests: C5 Hiss->Mode H lock coupling, pilot subtraction, Polar N=1024/2048 + boxplus/GA,
Mode H soft clipping, and energy-adaptive 16-byte block spans.

SPDX-License-Identifier: MIT
"""
from __future__ import annotations

import numpy as np
import pytest

from nascosto.c2_fec import (
    DEFAULT_ADAPTIVE_SPANS,
    HissConfig,
    HissDecoder,
    HissFec,
    PayloadTooLong,
    framing,
    hiss_fec,
    plan_spans,
    polar,
    slot_weights,
)
from nascosto.c3_wm_tx import hiss_reader as HR
from nascosto.c3_wm_tx.layout import BITS_V2
from nascosto.c5_wm_rx import WmReceiver, bench as B
from nascosto.c5_wm_rx.hissrx import (
    KNOWN,
    PERIOD,
    PN,
    analytic,
    bend_phase,
    cells,
    has_hiss_lock,
    reconstruct_pilots,
    subtract_pilots,
)
from nascosto.contracts import ChannelConfig, HissSlotRx, WmSlotRx


def _hiss_rx(tx, nats=2.0, noise=0.0, shift=0, rng=None):
    rng = rng or np.random.default_rng(11)
    x = nats * (2 * np.array([t.bits for t in tx]).reshape(-1, 120) - 1) + noise * rng.normal(size=(len(tx), 120))
    q = np.clip(np.round(64 * x), -127, 127).astype(int)
    return [HissSlotRx(t.slot_idx + shift, tuple(v), 0.0, 0.0) for t, v in zip(tx, q.tolist())]


def _wm_rx(tx, nats=2.0, noise=0.0, shift=0, rng=None):
    rng = rng or np.random.default_rng(12)
    out = []
    for t in tx:
        x = nats * (2 * np.array(t.bits) - 1) + noise * rng.normal(size=t.n_bits)
        q = np.clip(np.round(16 * x), -127, 127).astype(int)
        out.append(WmSlotRx(t.slot_idx + shift, 230 if t.n_bits else 10, t.n_bits, tuple(q.tolist()), 140.0, 0.0, 0.0))
    return out


# ---------------------------------------------------------------------------- Polar N=1024/2048 + kernels + GA

@pytest.mark.parametrize("n", [512, 1024, 2048])
@pytest.mark.parametrize("kernel", ["minsum", "scaled", "boxplus"])
def test_polar_lengths_and_kernels_roundtrip(n, kernel):
    rng = np.random.default_rng(42 + n)
    k = 144                                                         # 16 bytes + 16-bit CRC
    u = rng.integers(0, 2, (12, k)).astype(np.uint8)
    x = polar.encode(u, n)
    assert x.shape == (12, n)
    soft = 3.0 * (2.0 * x - 1)
    soft[:, ::3] = 0.0                                              # 1/3 erasures (coprime with radix 2)
    out = polar.decode(soft, k, width=16, kernel=kernel)
    assert (out[:, 0] == u).all()


def test_polar_ga_construction_monotonic_and_decodes():
    # _phi must be strictly decreasing over _GRID so _phi_inv is well-behaved
    assert np.all(np.diff(polar._PHI_GRID) <= 0)
    rng = np.random.default_rng(7)
    u = rng.integers(0, 2, (16, 144)).astype(np.uint8)
    for design_db in (-12.0, -8.0, -4.0):
        x = polar.encode(u, 1024, design_db=design_db)
        out = polar.decode(2.5 * (2.0 * x - 1), 144, width=16, kernel="boxplus", design_db=design_db)
        assert (out[:, 0] == u).all()


def test_polar_1024_boxplus_beats_512_minsum_awgn():
    rng = np.random.default_rng(99)
    cfg16 = HissConfig(block_bytes=16, crc_bits=16)
    trials = 120
    info = np.stack([hiss_fec._frame(rng.bytes(16), cfg16) for _ in range(trials)])
    ebn0 = 1.0
    errs = {}
    for name, n, kern in (("512_minsum", 512, "minsum"), ("1024_boxplus", 1024, "boxplus")):
        mu = 4 * 10 ** (ebn0 / 10) * 128 / n
        x = polar.encode(info, n)
        y = mu * (2.0 * x - 1) + rng.normal(size=x.shape) * np.sqrt(2 * mu)
        g = polar.decode(y, cfg16.n_info, width=32, kernel=kern)
        ok, _ = hiss_fec._unframe(g.reshape(-1, cfg16.n_info), cfg16)
        ok = ok.reshape(trials, -1)
        got = g[np.arange(trials), ok.argmax(1)]
        errs[name] = int(trials - (ok.any(1) & (got == info).all(1)).sum())
    assert errs["1024_boxplus"] <= errs["512_minsum"], errs


# ---------------------------------------------------------------------------- Mode H soft clipping

def test_mode_h_soft_clipping_protects_against_outliers():
    """Corrupted Mode H outlier slots (e.g. theta slip) must not overpower clean hiss copies when
    voiced_cap > 0, whereas unclipped Mode H breaks the block."""
    rng = np.random.default_rng(5)
    msg = rng.bytes(16)
    cfg_clip = HissConfig(block_bytes=16, span=128, coded_bits=1024, kernel="boxplus", voiced_cap=0.5)
    cfg_noclip = HissConfig(block_bytes=16, span=128, coded_bits=1024, kernel="boxplus", voiced_cap=0.0)
    fec = HissFec(cfg_clip)
    h_tx = fec.encode_hiss(msg, 128)
    # Weak but decodable hiss (~0.10 nat per bit * 15 copies = ~1.5 nat per coded bit)
    h_rx = _hiss_rx(h_tx, nats=0.14, noise=0.35, rng=np.random.default_rng(6))
    # 16 corrupted Mode H slots with strong (+-7.9 nat) wrong LLRs (simulating theta slips / unmarked voicing)
    bad_wm = []
    for j in range(16):
        bad_bits = rng.choice([-127, 127], size=BITS_V2).tolist()
        bad_wm.append(WmSlotRx(j * 8, 220, BITS_V2, tuple(bad_bits), 140.0, 0.0, 0.0))

    dec_clip = HissFec(cfg_clip).decode_hiss(h_rx, bad_wm, pattern_row=0)
    dec_noclip = HissFec(cfg_noclip).decode_hiss(h_rx, bad_wm, pattern_row=0)
    assert any(b.crc_ok and b.payload == msg for b in dec_clip)
    assert not any(b.crc_ok and b.payload == msg for b in dec_noclip)


# ---------------------------------------------------------------------------- Energy-adaptive spans

def test_plan_spans_adapts_to_energy():
    # Loud stretch (weight 0.02/slot -> hits budget 1.0 in 64 slots) followed by quiet stretch (0.005/slot -> 256 slots)
    w = np.concatenate([np.full(128, 0.02), np.full(256, 0.005)])
    spans = plan_spans(w, DEFAULT_ADAPTIVE_SPANS, budget=1.0)
    assert spans[:2] == [64, 64]
    assert spans[2] in (192, 256)


def test_adaptive_16b_roundtrip_streaming_and_late_join():
    rng = np.random.default_rng(21)
    cfg = HissConfig(
        block_bytes=16,
        crc_bits=16,
        coded_bits=1024,
        list_size=32,
        kernel="boxplus",
        spans=DEFAULT_ADAPTIVE_SPANS,
        energy_budget=1.0,
        margin=2.5,
        next_margin=-4.0,
    )
    fec = HissFec(cfg)
    # Mix of loud and quiet regions so multiple distinct spans are chosen
    w = np.concatenate([np.full(64, 0.03), np.full(160, 0.007), np.full(96, 0.012), np.full(256, 0.004)])
    cap = fec.adaptive_capacity_bytes(w)
    assert cap >= 48
    msg = rng.bytes(cap - 5)                                        # non-multiple of 16 tests padding too
    mask = (rng.random(len(w)) < 0.5).tolist()
    h_tx, m_tx, used = fec.encode_both_adaptive(msg, mask, w)
    assert len(set(used)) >= 2                                      # actually adapted spans!
    h_rx = _hiss_rx(h_tx, nats=0.35, noise=0.7, rng=np.random.default_rng(22))
    m_rx = _wm_rx(m_tx, nats=0.35, noise=0.7, rng=np.random.default_rng(23))

    # Full decode
    out = fec.decode_hiss(h_rx, m_rx, pattern_row=0)
    assert all(b.crc_ok for b in out)
    assert b"".join(b.payload for b in out) == msg
    assert [b.end_slot - b.start_slot + 1 for b in out] == used

    # Streaming decode in small chunks
    dec = HissDecoder(cfg, pattern_row=0)
    streamed = []
    for i in range(0, len(h_rx), 17):
        streamed += dec.push(h_rx[i:i + 17], m_rx[i:i + 17])
    streamed += dec.flush()
    assert b"".join(b.payload for b in streamed if b.crc_ok) == msg

    # Late join: drop first 10 slots (cuts block 0), remaining blocks still recover with pattern_row=10
    h_late = [HissSlotRx(s.slot_idx - 10, s.llr, s.df_hz, s.snr_db) for s in h_rx if s.slot_idx >= 10]
    m_late = [WmSlotRx(s.slot_idx - 10, s.voiced_prob_q8, s.n_bits, s.llr, s.f0_hz, s.df_hz, s.snr_db)
              for s in m_rx if s.slot_idx >= 10]
    late_out = fec.decode_hiss(h_late, m_late, pattern_row=10)
    assert b"".join(b.payload for b in late_out if b.crc_ok) == msg[16:]

    with pytest.raises(PayloadTooLong):
        fec.encode_hiss_adaptive(rng.bytes(cap + 1), w)


def test_adaptive_spans_orthogonal_and_zero_false_alarms():
    rng = np.random.default_rng(33)
    cfg = HissConfig(
        block_bytes=16,
        crc_bits=16,
        coded_bits=1024,
        list_size=32,
        kernel="boxplus",
        spans=DEFAULT_ADAPTIVE_SPANS,
        margin=2.5,
        next_margin=-4.0,
    )
    # 1. Whitening seeds for different spans are orthogonal (no prefix collision)
    w64 = hiss_fec._whitening(64, hiss_fec._span_seed(64, True))
    w128 = hiss_fec._whitening(128, hiss_fec._span_seed(128, True))[:len(w64)]
    agree = float(np.mean(w64 == w128))
    assert 0.45 <= agree <= 0.55, agree

    # 2. Pure white noise produces 0 false alarms across 400 trials
    dec = HissDecoder(cfg, pattern_row=0)
    soft = rng.normal(size=(400, 1024)).astype(np.float32)
    believed = [m for _, _, m, _ in dec._decode(np.arange(400), soft) if m >= cfg.margin]
    assert len(believed) == 0, believed


# ---------------------------------------------------------------------------- C5 Hiss -> Mode H coupling & pilot subtraction

def test_c5_hiss_coupling_and_pilot_subtraction():
    x = B.load_clip("libri_3081_f")[:16000 * 6]
    tx_h = HR.random_slots(len(x) // 512, 3)
    y, sent = B.mark_v2(x, 3, hiss=tx_h)
    ych, _ = B.channel(
        y,
        ChannelConfig(snr_db=3.0, cfo_hz=20.0, filter_preset="ssb_crystal8", fading_profile="none", seed=11),
    )
    ych = ych[600:]
    rx = WmReceiver()
    h_slots, m_slots, cues = rx.demodulate_both(ych)
    info = rx.last_hiss

    # Preserved hiss lock metadata
    for k in ("start", "pattern_row", "df", "sigma", "trust", "tau", "delay", "h", "g", "u"):
        assert k in info, k
    assert has_hiss_lock(info)
    assert rx.last["info"].get("hiss_coupled") is True
    # Exact slot grid alignment and df reuse
    assert rx.last["info"]["offset"] == info["start"]
    assert abs(rx.last["df"] - info["df"]) < 1e-9
    assert len(h_slots) > 0 and len(m_slots) > 0 and len(cues) > 0

    # Pilot subtraction significantly reduces known pilot correlation
    y_sub = subtract_pilots(ych, info)
    n = len(info["g"])
    rows = (info["pattern_row"] + np.arange(n)) % PERIOD
    known = KNOWN[rows]
    rot = np.conj(PN[rows]) * info["h"] * np.conj(info["u"] / (np.abs(info["u"]) + 1e-20))[:, None]
    c_before = cells(analytic(ych), info["df"], info["start"], n) * rot
    c_after = cells(analytic(y_sub), info["df"], info["start"], n) * rot
    assert abs(c_after.real[known].mean()) < 0.25 * abs(c_before.real[known].mean())

    # Unmarked speech: subtract_pilots is a no-op when no lock
    assert np.array_equal(subtract_pilots(x[:1000], {"acq_peak": 1.2, "trust": 0.01}), x[:1000])
    assert not has_hiss_lock({"acq_peak": 2.7, "trust": 1.5, "df": 0.0, "start": 0})
    assert not has_hiss_lock({"acq_peak": 4.0, "trust": 0.5})       # missing df/start
    assert np.all(reconstruct_pilots(1000, {"trust": 0.0}) == 0.0)
    # slot_weights sanity on real speech
    sw = slot_weights(x)
    assert len(sw) == len(x) // 512 and float(sw.mean()) > 0


def test_polar_boxplus_extreme_llr_stability_and_stride_coprime():
    for n in (64, 128, 256, 512, 1024, 2048):
        assert np.gcd(polar.stride(n), n) == 1
    for val in (0.0, 1e-12, 50.0, 1e6, 1e35):
        soft = np.full((2, 1024), val, dtype=np.float32)
        soft[1, ::2] = -val
        soft[0, ::5] = 0.0
        out = polar.decode(soft, 144, width=8, kernel="boxplus")
        assert out.shape == (2, 8, 144)
        assert np.all((out == 0) | (out == 1))

