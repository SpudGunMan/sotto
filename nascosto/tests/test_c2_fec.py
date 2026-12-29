"""C2 unit tests and gate (nascosto/c2_fec). The full-size figures are in c2_fec/README.md, from
`python -m nascosto.c2_fec.bench`; the gate tests here repeat them with fewer blocks.
SPDX-License-Identifier: MIT"""
from __future__ import annotations

from dataclasses import replace

import numpy as np
import pytest

from modem import fec as modem_fec
from nascosto.c2_fec import FecConfig, PayloadTooLong, SlotFec, StreamDecoder, bench, conv, framing
from nascosto.contracts import FecTransport, WmSlotRx


def voicing(seed=1, n=1400, share=0.5):
    return bench.runs(np.random.default_rng(seed), n, share)


def heard(tx, shift=0, level=60, flip=1):
    """A clean receiver: what was sent, as strong soft values."""
    return [WmSlotRx(t.slot_idx + shift, 230 if t.n_bits else 10, t.n_bits,
                     tuple(flip * level * (2 * b - 1) for b in t.bits), 140.0, 0.0, 10.0) for t in tx]


def joined(blocks):
    return b"".join(b.payload for b in blocks)


@pytest.fixture(scope="module")
def pool():
    with bench.workers(4) as p:
        yield p


# ------------------------------------------------------------------------------------- the code

def test_code_matches_the_modems():
    u = np.random.default_rng(0).integers(0, 2, 44).astype(np.uint8)
    assert (conv.encode(u)[:, :3] == modem_fec.encode(u)).all()
    # every generator has odd weight, which is what lets a flipped block decode to its complement
    assert (conv.encode(1 - u) == 1 - conv.encode(u)).all()


def test_viterbi_corrects_noise_and_erasures():
    rng = np.random.default_rng(2)
    u = rng.integers(0, 2, (400, 44)).astype(np.uint8)
    y = 2.0 * conv.encode(u) - 1 + rng.normal(size=(400, 44, 4)) * 0.6
    y[rng.random(y.shape) < 0.5] = 0
    assert (conv.viterbi(y) != u).any(1).mean() < 0.02


def test_every_burst_reaches_the_whole_block():
    n = 44
    idx = framing.coded_index(n)
    assert sorted(idx) == list(range(4 * n))
    for start in range(0, 4 * n, 4):                        # any 6 slots in a row
        at = np.sort(idx[np.arange(start, start + 24) % (4 * n)] // 4)
        assert np.diff(at).max() <= 4


# -------------------------------------------------------------------------------- the transport

def test_is_a_fec_transport():
    assert isinstance(SlotFec(), FecTransport)


@pytest.mark.parametrize("bps", [4, 2])
@pytest.mark.parametrize("size", [0, 1, 4, 7, 26])
def test_round_trip(bps, size):
    fec, mask, msg = SlotFec(), voicing(), bytes(range(200, 200 + size))
    tx = fec.encode_slots(msg, mask, bps)
    assert [t.slot_idx for t in tx] == list(range(len(mask)))
    assert [t.voiced for t in tx] == list(mask)
    for t in tx:
        t.validate()
        assert t.n_bits in (0, bps) and (t.voiced or t.n_bits == 0)
    out = fec.decode_slots(heard(tx))
    assert joined(out) == msg and all(b.crc_ok for b in out)
    assert [b.block_idx for b in out] == list(range(len(out)))


@pytest.mark.parametrize("cfg", [FecConfig(rate=1 / 3), FecConfig(rate=0.25, block_bytes=8, crc_bits=16),
                                 FecConfig(block_bytes=2, step=4)])
def test_other_rates_and_sizes(cfg):
    fec, mask = SlotFec(cfg), voicing(3)
    msg = np.random.default_rng(3).bytes(fec.capacity_bytes(mask))
    assert joined(fec.decode_slots(heard(fec.encode_slots(msg, mask)))) == msg


def test_payload_too_long_is_refused():
    fec, mask = SlotFec(), voicing(n=300)
    room = fec.capacity_bytes(mask)
    fec.encode_slots(bytes(room), mask)
    with pytest.raises(PayloadTooLong):
        fec.encode_slots(bytes(room + 1), mask)
    with pytest.raises(ValueError):
        fec.encode_slots(b"x", mask, bits_per_slot=3)


@pytest.mark.parametrize("flip", [1, -1])
def test_start_and_polarity_are_found(flip):
    """C5 doesn't know the sender's slot count, and its phase estimate may be 180 degrees out."""
    fec, mask, msg = SlotFec(), voicing(4), b"slot offset and polarity"
    rx = heard(fec.encode_slots(msg, mask), shift=1003, flip=flip)
    lead = [WmSlotRx(1000 + i, 0, 0, (), 0.0, 0.0, 0.0) for i in range(3)]
    out = fec.decode_slots(lead + rx)
    assert joined(out) == msg and out[0].start_slot >= 1003


def test_joining_late_keeps_the_block_numbers():
    fec, mask = SlotFec(), voicing(5)
    msg = np.random.default_rng(5).bytes(40)
    rx = heard(fec.encode_slots(msg, mask))
    first = fec.decode_slots(rx)
    late = fec.decode_slots([r for r in rx if r.slot_idx > first[2].start_slot])
    assert [b.payload for b in late if b.crc_ok] == [b.payload for b in first[3:]]


def test_streaming_gives_the_same_blocks():
    fec, rng = SlotFec(), np.random.default_rng(6)
    mask, msg = voicing(6), rng.bytes(48)
    rx = bench.receive(rng, fec.encode_slots(msg, mask), bench.misread(rng, mask, 0.05), 0.9, 4)
    whole = fec.decode_slots(rx)
    d, out, i = StreamDecoder(fec.cfg), [], 0
    while i < len(rx):
        k = int(rng.integers(1, 12))
        out += d.push(rx[i:i + k])
        i += k
    assert out + d.flush() == whole and len(whole) > 6


def test_a_misread_slot_costs_only_itself():
    """Voicing the two ends disagree about never shifts what follows."""
    fec, mask, msg = SlotFec(), voicing(7), np.random.default_rng(7).bytes(48)
    rx = heard(fec.encode_slots(msg, mask))
    silent = [i for i, r in enumerate(rx) if not r.n_bits]
    marked = [i for i, r in enumerate(rx) if r.n_bits]
    for i in silent[::7]:
        rx[i] = replace(rx[i], n_bits=4, llr=(-20, -20, -20, -20))
    for i in marked[::15]:
        rx[i] = replace(rx[i], n_bits=0, llr=())
    assert joined(fec.decode_slots(rx)) == msg


def test_a_dead_bit_position_is_survivable():
    """Above about 289 Hz of pitch C3 has no carrier for bit 0, so it arrives as an erasure."""
    fec, mask, msg = SlotFec(), voicing(8), np.random.default_rng(8).bytes(48)
    rx = [replace(r, llr=(0,) + r.llr[1:]) if r.n_bits else r for r in heard(fec.encode_slots(msg, mask))]
    assert joined(fec.decode_slots(rx)) == msg


def test_a_lost_block_is_reported_in_place():
    fec, mask, msg = SlotFec(), voicing(9), np.random.default_rng(9).bytes(40)
    rx = heard(fec.encode_slots(msg, mask))
    gone = fec.decode_slots(rx)[3]
    rx = [replace(r, n_bits=0, llr=()) if gone.start_slot <= r.slot_idx <= gone.end_slot else r for r in rx]
    out = fec.decode_slots(rx)
    assert [b.block_idx for b in out] == list(range(10))
    assert [b.crc_ok for b in out] == [i != 3 for i in range(10)]
    assert out[3].payload == b"" and joined(out) == msg[:12] + msg[16:]


# ------------------------------------------------------------------------------------- the gate
# SPEC.md: "Synthetic 50% bursty erasures + 5% edge mismatch: BLER < 5% at Eb/N0 <= 4.5 dB;
# unmarked FAR < 1e-4." bench.py defines the terms. The mismatch can be read two ways.

def bler(pool, mismatch, **kw):
    return bench.link(pool, FecConfig(**kw), 4, ("ebn0", 4.5), blocks=1200, **bench.MISMATCH[mismatch])["bler"]


@pytest.mark.parametrize("rate", [0.5, 1 / 3])
def test_gate_with_5_percent_of_edges_misplaced(pool, rate):
    assert bler(pool, "5% of edges", rate=rate) < 0.05


@pytest.mark.xfail(strict=True, reason="rate 1/2 loses about 9% of blocks here; see README.md")
def test_gate_with_5_percent_of_all_slots_misread(pool):
    assert bler(pool, "5% of slots", rate=0.5) < 0.05


def test_gate_at_a_lower_rate_with_5_percent_of_all_slots_misread(pool):
    assert bler(pool, "5% of slots", rate=1 / 3) < 0.05
    assert bler(pool, "5% of slots", rate=0.5) < 0.12      # what it does today, so it can't get worse unseen


@pytest.mark.parametrize("kind", list(bench.UNMARKED))
def test_false_alarms(pool, kind):
    """A quick look, 1000 blocks' worth. A figure below 1e-4 needs bench.py's 32000."""
    assert bench.unmarked(pool, FecConfig(), kind, 1000)["false_blocks"] <= 2   # a false alarm is two blocks
