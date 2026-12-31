"""C2 on the hiss and Mode H (nascosto/c2_fec/hiss_fec.py). Figures over real speech are in c2_fec/README.md, from
`python -m nascosto.c2_fec.hiss_check`. SPDX-License-Identifier: MIT"""
from __future__ import annotations

import hashlib

import numpy as np
import pytest

from nascosto.c2_fec import HissConfig, HissDecoder, HissFec, PayloadTooLong, framing, hiss_fec, polar
from nascosto.contracts import FecTransport, HissSlotRx, HissTransport, WmSlotRx

MASK = np.random.default_rng(5).random(1000).repeat(5)[:1000] < 0.5


def message(n, seed=3):
    return np.random.default_rng(seed).bytes(n)


def hiss_rx(tx, nats=3.0, noise=0.0, shift=0, rng=None):
    """Received hiss slots: LLRs whose mean is nats, with that much noise on top.
    The same noise in every test, whichever ran before it."""
    rng = rng or np.random.default_rng(1)
    x = nats * (2 * np.array([t.bits for t in tx]).reshape(-1, 120) - 1) + noise * rng.normal(size=(len(tx), 120))
    q = np.clip(np.round(64 * x), -127, 127).astype(int)
    return [HissSlotRx(t.slot_idx + shift, tuple(v), 0.0, 0.0) for t, v in zip(tx, q.tolist())]


def weak(tx, nats, **kw):
    """The same, as a channel with honest LLRs gives them: variance twice the mean."""
    return hiss_rx(tx, nats, (2 * nats) ** 0.5, **kw)


def wm_rx(tx, nats=3.0, noise=0.0, shift=0, rng=None):
    rng = rng or np.random.default_rng(2)
    out = []
    for t in tx:
        x = nats * (2 * np.array(t.bits) - 1) + noise * rng.normal(size=t.n_bits)
        q = np.clip(np.round(16 * x), -127, 127).astype(int)
        out.append(WmSlotRx(t.slot_idx + shift, 230 if t.n_bits else 10, t.n_bits, tuple(q.tolist()), 140.0, 0.0, 0.0))
    return out


def joined(blocks):
    return b"".join(b.payload for b in blocks if b.crc_ok)


# ------------------------------------------------------------------------------------- the code

def test_polar_decodes_what_it_encodes():
    u = np.random.default_rng(0).integers(0, 2, (40, 80)).astype(np.uint8)
    x = polar.encode(u, 512)
    assert (polar.decode(2.0 * x - 1, 80, 8)[:, 0] == u).all()
    y = 2.0 * x - 1
    y[:, ::3] = 0                                           # a third never heard
    assert (polar.decode(y, 80, 8)[:, 0] == u).all()


def test_polar_beats_the_convolutional_code():
    """At Eb/N0 1.5 dB over the payload, conv.py loses about a quarter of such blocks."""
    rng, cfg = np.random.default_rng(1), HissConfig()
    info = np.stack([hiss_fec._frame(rng.bytes(8), cfg) for _ in range(300)])
    es = 64 * 10 ** 0.15 / 512
    y = 4 * es * (2.0 * polar.encode(info, 512) - 1) + rng.normal(size=(300, 512)) * (8 * es) ** 0.5
    guess = polar.decode(y, cfg.n_info)
    assert 1 - (guess == info[:, None]).all(2).any(1).mean() < 0.05


def test_the_layout_is_frozen():
    """What goes on the air. A change here is a new version: old receivers can't read it."""
    fec = HissFec()
    bits = np.array([s.bits for s in fec.encode_hiss(bytes(range(1, 17)), 256)])
    wm = np.array([s.bits for s in fec.encode_slots(bytes(range(1, 17)), [True] * 256)])
    assert bits.shape == (256, 120) and wm.shape == (256, 48)
    sha = hashlib.sha256(np.packbits(np.concatenate([bits, wm], 1)).tobytes()).hexdigest()[:16]
    assert sha == "0d9a75b54644b9d0"


def test_every_coded_bit_gets_its_share():
    for cols in (slice(0, 120), slice(120, 168), slice(40, 120)):       # hiss, Mode H, the hiss under speech
        got = np.bincount(hiss_fec._coded_index(128).reshape(128, 168)[:, cols].ravel(), minlength=512)
        assert got.min() >= 0.8 * got.mean()


# -------------------------------------------------------------------------------- the transport

def test_is_a_transport():
    assert isinstance(HissFec(), HissTransport) and isinstance(HissFec(), FecTransport)


@pytest.mark.parametrize("cfg", [HissConfig(), HissConfig(block_bytes=4, span=64), HissConfig(block_bytes=16, span=96)])
@pytest.mark.parametrize("size", [0, 1, 8, 23])
def test_round_trip(cfg, size):
    fec, msg = HissFec(cfg), message(size)
    tx = fec.encode_hiss(msg, 1000)
    for t in tx:
        t.validate()
    assert [t.slot_idx for t in tx] == list(range(-(-size // cfg.block_bytes) * cfg.span))
    out = fec.decode_hiss(hiss_rx(tx), pattern_row=0)
    assert out == fec.decode_hiss(hiss_rx(tx))
    assert joined(out) == msg and [b.block_idx for b in out] == list(range(len(out)))
    assert all((b.start_slot, b.end_slot) == (k * cfg.span, (k + 1) * cfg.span - 1) for k, b in enumerate(out))


def test_mode_h_alone():
    """No known pattern says where a block starts, and half the slots are unvoiced."""
    fec, msg = HissFec(HissConfig(span=192)), message(40)
    tx = fec.encode_slots(msg, MASK)
    assert [t.voiced for t in tx] == MASK.tolist() and len(tx) == len(MASK)
    for t in tx:
        t.validate()
    out = fec.decode_slots(wm_rx(tx, 0.3, 0.6 ** 0.5, shift=37)[11:])
    assert joined(out) == msg[8:] and out[0].start_slot == 37 + 192     # the first block's start was missed


def test_the_two_carriers_add_up():
    fec, msg = HissFec(), message(56)
    h, w = weak(fec.encode_hiss(msg, 1000), 0.0145), wm_rx(fec.encode_slots(msg, MASK), 0.07, 0.14 ** 0.5)
    both = joined(fec.decode_hiss(h, w))
    assert both == msg
    assert len(joined(fec.decode_hiss(h))) < len(msg) and len(joined(fec.decode_slots(w))) < len(msg)


def test_capacity():
    fec = HissFec()
    assert fec.hiss_capacity_bytes(127) == 0 and fec.hiss_capacity_bytes(300) == 16 == fec.capacity_bytes(MASK[:300])
    fec.encode_hiss(bytes(16), 300)
    with pytest.raises(PayloadTooLong):
        fec.encode_hiss(bytes(17), 300)
    with pytest.raises(PayloadTooLong):
        fec.encode_slots(bytes(17), MASK[:300])
    with pytest.raises(ValueError):
        fec.encode_slots(b"x", MASK, 4)
    for bad in (dict(span=100), dict(block_bytes=0), dict(crc_bits=10)):
        with pytest.raises(ValueError):
            HissConfig(**bad)


def test_joining_late_and_losing_blocks():
    """The receiver counts slots from where it started, 5 into the message, as C5 does. A block lost in between
    is reported."""
    fec, msg = HissFec(), message(56)
    rx = [s for s in weak(fec.encode_hiss(msg, 1000), 0.03, shift=-5) if s.slot_idx >= 0 and not 390 <= s.slot_idx < 500]
    for row in (5, 69, None):
        out = fec.decode_hiss(rx, pattern_row=row)
        assert [b.crc_ok for b in out] == [True, True, False, True, True, True]
        assert joined(out) == msg[8:24] + msg[32:]
        assert [(b.block_idx, b.start_slot) for b in out] == [(k, 128 * k - 5) for k in range(1, 7)]
    assert not fec.decode_hiss(rx, pattern_row=6)           # the wrong row finds nothing


@pytest.mark.parametrize("cfg", [HissConfig(), HissConfig(span=96)])
def test_streaming_gives_the_same(cfg):
    fec, msg = HissFec(cfg), message(40)
    h, w = weak(fec.encode_hiss(msg, 1000), 0.04), wm_rx(fec.encode_slots(msg, MASK), 0.05, 0.1 ** 0.5)[:5 * cfg.span]
    d, out, most = HissDecoder(cfg, 0), [], 0
    for i in range(0, len(h), 7):
        new = d.push(h[i:i + 7], w[i:i + 7])
        assert all(b.end_slot < i + 7 for b in new)         # as soon as its last slot is in
        out += new
        most = max(most, len(d.llr))
    assert out == fec.decode_hiss(h, w, 0) and joined(out) == msg
    assert most <= cfg.span + 64 + 7                        # old slots are dropped


def test_noise_gives_no_blocks():
    """2,000 blocks' worth of noise: about 1 CRC pass, and none believed."""
    d, rng, passes = HissDecoder(pattern_row=0), np.random.default_rng(8), []
    for _ in range(4):
        passes += [x[2] for x in d._decode(np.arange(1000), rng.normal(size=(1000, 512)))]
    assert len(passes) < 12 and not any(m >= d.cfg.margin for m in passes)


def test_half_a_block_off_is_noise():
    """The copies of a coded bit line up again 64 slots later, but the whitening doesn't."""
    fec, d = HissFec(), HissDecoder()
    d.llr = 2.0 * fec._grid(message(16), 256).astype(np.float32) - 1
    on, off = d._gather(np.array([0, 64]))
    assert np.abs(on).mean() > 5 * np.abs(off).mean()


def test_framing():
    cfg = HissConfig()
    info = np.stack([hiss_fec._frame(message(k), cfg) for k in range(1, 9)])
    ok, pad = hiss_fec._unframe(info, cfg)
    assert ok.all() and pad.tolist() == list(range(7, -1, -1))
    info[:, 3] ^= 1
    assert not hiss_fec._unframe(info, cfg)[0].any()
    assert framing.surprise(np.ones((1, 512)), np.ones((1, 512)), 80)[0] > 300
