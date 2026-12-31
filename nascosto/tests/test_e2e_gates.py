"""The whole pipeline, C1 to C6. SPDX-License-Identifier: MIT

What CI runs is short: one clip through the whole chain, and the glue between C2's blocks and C6. It needs no
recognizer. The M1 to M4 sweep takes three quarters of an hour and two downloaded models, so it runs by hand
(python -m nascosto.pipeline.sweep) and leaves its result in pipeline/measured.json. Set NASCOSTO_SWEEP to a
folder with a finished points.jsonl to hold M1 to M4 against it here."""
from __future__ import annotations

import json
import os
import random

import numpy as np
import pytest

from nascosto.c1_phoneme import reference_events
from nascosto.c1_phoneme import symbols as S
from nascosto.c2_fec import plan_spans
from nascosto.c4_channel import HfSsbChannel
from nascosto.c5_wm_rx import WmReceiver
from nascosto.c7_eval import runner as C7
from nascosto.contracts import N_RK_BANDS, AnalogCue, ChannelConfig, DecodedBlock
from nascosto.pipeline import (
    PipelineConfig,
    Receiver,
    Run,
    Transmitter,
    receive,
    runs_from_blocks,
    timed_events,
    transmit,
)
from nascosto.pipeline.link import Heard, fit_budget

pytest.importorskip("pystoi")
CLIP = "libri_3536_f"
SECONDS = 6


@pytest.fixture(scope="module")
def pcm():
    return dict(C7.load_corpus())[CLIP][:SECONDS * 16000]


@pytest.fixture(scope="module")
def events():
    """Four seconds of words over six of voice: slow enough that no block is a close call."""
    return [e for e in reference_events()[CLIP] if e.start_ms + e.dur_ms <= 4000]


@pytest.fixture(scope="module")
def sent(pcm, events):
    return Transmitter().send(pcm, events=events)


def _cues(n):
    return [AnalogCue(i, 120.0, 0.0, 0.9, 40.0, 5.0, (0.0,) * N_RK_BANDS, (5.0,) * N_RK_BANDS) for i in range(n)]


def _block(i, start, end, payload):
    return DecodedBlock(i, start, end, payload, True, 255)


def _phones(ev):
    return [e.ph_id for e in ev if e.ph_id in S.PHONES]


def test_a_good_signal_brings_every_packet_through(pcm, sent):
    assert sent.n_sent == len(sent.packets) >= 1
    assert len(sent.pcm) == len(pcm)
    z = HfSsbChannel().apply(sent.pcm, ChannelConfig(snr_db=9.0, cfo_hz=50.0, filter_preset="ssb_crystal8", seed=1))
    got = Receiver().receive(np.asarray(z, np.float32))
    assert got.heard.locked and abs(got.heard.df_hz - 50.0) < 1.5
    runs = runs_from_blocks(got.heard.blocks)
    assert [p for r in runs for p in r.packets] == sent.packets
    assert _phones(got.events) == _phones(Transmitter().codec.unpack(b"".join(sent.packets)))
    assert len(got.pcm) == len(pcm) and np.isfinite(got.pcm).all() and np.std(got.pcm) > 0


def test_plain_speech_gives_no_phonemes(pcm):
    z = HfSsbChannel().apply(pcm, ChannelConfig(snr_db=6.0, cfo_hz=-30.0, filter_preset="ssb_crystal8", seed=2))
    got = Receiver().receive(np.asarray(z, np.float32))
    assert got.events == [] and len(got.pcm) == len(pcm) and np.isfinite(got.pcm).all()


def test_a_lost_block_splits_the_run():
    a, b, c = b"a" * 16, b"b" * 16, b"c" * 16
    runs = runs_from_blocks([_block(0, 0, 63, a), _block(1, 64, 159, b), _block(2, 224, 287, c)])
    assert runs == [Run(0, [a, b]), Run(224, [c])]
    assert runs_from_blocks([DecodedBlock(0, 0, 63, b"", False, 0)]) == []


def test_words_do_not_spread_over_a_gap():
    """Losing a packet leaves a hole for C6 to fill with the analog voice, and moves nobody else's words."""
    codec = PipelineConfig(one_stream=False, whole_only=False).codec()
    ev = reference_events()[CLIP]
    packets, n10 = codec.packets(ev), 1200
    assert len(packets) >= 4
    starts = [codec.unpack(p)[1].start_ms for p in packets]
    runs = [Run(0, packets[:1]), Run(200, packets[2:])]
    out = timed_events(runs, codec, _cues(n10), n10)
    assert _phones(out) == _phones([e for r in runs for e in codec.unpack(b"".join(r.packets))])
    hole = [e for e in out if starts[1] + 700 < e.start_ms < starts[2] - 100]
    assert hole == []
    assert all(e.start_ms + e.dur_ms <= 10 * n10 + 50 for e in out)


def test_fit_budget_uses_the_slowest_rate_that_fits():
    w = np.full(375, 0.04)
    spans = PipelineConfig().spans
    for n in (1, 3, 5, 8):
        b = fit_budget(w, spans, n)
        assert len(plan_spans(w, spans, b)) >= n
        assert len(plan_spans(w, spans, b * 1.05)) < n or n == 1


def test_more_packets_than_room_are_dropped_from_the_end(pcm):
    rng = np.random.default_rng(3)
    packets = [rng.bytes(16) for _ in range(40)]
    s = Transmitter().send(pcm, packets=packets)
    assert 0 < s.n_sent < 40 and s.n_sent == len(s.spans)
    assert sum(s.spans) <= len(pcm) // 512


def _heard(pcm, cues, sent, lost=()):
    """The message as a receiver would have it, with some of its packets lost."""
    at = np.cumsum([0] + sent.spans)
    blocks = [DecodedBlock(k, int(a), int(b) - 1, p, True, 255) for k, (p, a, b) in enumerate(zip(sent.packets, at, at[1:]))
              if k not in lost]
    return Heard(pcm, cues, blocks, [], [], True, 0.0, 0, not lost)


def test_only_a_whole_message_is_spoken():
    pcm, events = dict(C7.load_corpus())[CLIP], reference_events()[CLIP]
    sent = Transmitter(cfg=PipelineConfig(block_sizes=(16,))).send(pcm, events=events)
    assert sent.n_sent == len(sent.packets) >= 3
    # noisy enough that C6 wants the synthetic voice
    pcm = np.asarray(HfSsbChannel().apply(pcm, ChannelConfig(snr_db=0.0, seed=5)), np.float32)
    cues = WmReceiver().demodulate(pcm)[1]
    got = Receiver().speak(_heard(pcm, cues, sent))
    codec = PipelineConfig().codec()
    assert _phones(got.events) == _phones(codec.unpack(codec.pack(events)))
    assert not np.array_equal(got.pcm, pcm)
    for lost in ((0,), (1,), (len(sent.packets) - 1,)):
        got = Receiver().speak(_heard(pcm, cues, sent, lost))
        assert got.events == [] and np.array_equal(got.pcm, pcm)


@pytest.mark.parametrize("snr", [0.0, 18.0])
def test_another_voice_speaks_every_whole_message(snr):
    """At any level. It gets the audio, the phonemes with rough times, and the tuning error; and nothing when a packet is lost."""
    pcm, events = dict(C7.load_corpus())[CLIP], reference_events()[CLIP]
    sent = Transmitter(cfg=PipelineConfig(block_sizes=(16,))).send(pcm, events=events)
    pcm = np.asarray(HfSsbChannel().apply(pcm, ChannelConfig(snr_db=snr, seed=5)), np.float32)
    cues = WmReceiver().demodulate(pcm)[1]
    asked = []

    class Voice:
        def speak(self, pcm, events, df_hz):
            asked.append((len(pcm), len(events), df_hz))
            return np.full(len(pcm), 0.5, np.float32)

    rx = Receiver(voice=Voice())
    got = rx.speak(_heard(pcm, cues, sent))
    assert asked == [(len(pcm), len(got.events), 0.0)]
    assert got.spoken and np.all(got.pcm == 0.5) and np.all(got.synth == 0.5)
    got = rx.speak(_heard(pcm, cues, sent, (0,)))
    assert len(asked) == 1 and np.array_equal(got.pcm, pcm)


def test_a_strong_signal_stays_plain_and_a_weak_one_is_spoken_to_the_end():
    pcm, events = dict(C7.load_corpus())[CLIP], reference_events()[CLIP]
    sent = Transmitter().send(pcm, events=events)
    for snr, spoken in ((18.0, False), (0.0, True)):
        z = np.asarray(HfSsbChannel().apply(pcm, ChannelConfig(snr_db=snr, seed=5)), np.float32)
        got = Receiver().speak(_heard(z, WmReceiver().demodulate(z)[1], sent))
        assert got.spoken is spoken and got.events
        assert np.array_equal(got.pcm, z) is not spoken


def _read_twice(message: int, seed: int) -> tuple[float, float]:
    """Bits of information in the soft values of the bits C5 wasn't told: read alone, and again when told a third."""
    pcm = dict(C7.load_corpus())[CLIP]
    # the receiver's business, so on the signal its limits were set with: a compressed voice leaves the second reading less
    sent = Transmitter(cfg=PipelineConfig(prep=None)).send(pcm, events=[], packets=[random.Random(message).randbytes(48)])
    bits = 2.0 * np.array([s.bits for s in sent.hiss]) - 1
    z = HfSsbChannel().apply(sent.pcm, ChannelConfig(snr_db=6.0, filter_preset="ssb_crystal8", fading_profile="watterson_good",
                                                     seed=seed))
    c5 = WmReceiver()
    c5.demodulate_hiss(np.asarray(z, np.float32))
    n = min(len(bits), len(c5.last_hiss["soft"]))
    known = np.zeros(c5.last_hiss["soft"].shape)
    known[:n, ::3] = bits[:n, ::3]

    def information():
        right = c5.last_hiss["soft"][:n] * bits[:n]
        return float(np.sum((1 - np.log2(1 + np.exp(-right)))[known[:n] == 0]))

    before = information()
    slots = c5.reread_hiss(known)
    assert [s.slot_idx for s in slots] == list(range(len(known)))
    return before, information()


def test_what_is_decoded_helps_to_read_the_rest():
    """Told a third of the bits, C5 reads the others better through a fading channel. By 4% on average and from -4 to +10%
    in one recording, so over six, with messages of their own: what C1 makes of the words mustn't change this."""
    before, after = np.sum([_read_twice(message, seed) for message in (1, 2) for seed in (3, 4, 5)], axis=0)
    assert before > 2600 and after > 1.03 * before, (before, after)


def test_one_stream_takes_fewer_packets():
    events = reference_events()[CLIP]
    alone = PipelineConfig(one_stream=False, anchor_interval_ms=650).packets(events)
    assert len(PipelineConfig().packets(events)) < len(alone)
    with pytest.raises(ValueError):
        PipelineConfig(whole_only=False)


def test_mode_h_alone_sends_no_hiss(pcm, events):
    s = Transmitter(cfg=PipelineConfig(carriers="modeh")).send(pcm, events=events)
    assert not s.hiss and any(m.n_bits for m in s.modeh)


def test_measured_results_are_whole():
    """pipeline/measured.json is what README.md quotes. It says which gates were met; it needn't say all were."""
    path = os.path.join(os.path.dirname(__file__), "..", "pipeline", "measured.json")
    with open(path) as f:
        m = json.load(f)
    assert set(m["gates"]) == {"M1 both", "M1 modeh", "M2", "M3", "M4"}
    assert all(g["status"] in ("pass", "fail") for g in m["gates"].values())
    assert len(m["clips"]) == 8


@pytest.mark.skipif("NASCOSTO_SWEEP" not in os.environ, reason="set NASCOSTO_SWEEP to a finished sweep's folder")
@pytest.mark.parametrize("gate", ["M1 modeh", "M2", "M3", "M4"])
def test_milestone(gate):
    from nascosto.pipeline import sweep
    g = sweep.summarize(sweep.load_rows(os.path.join(os.environ["NASCOSTO_SWEEP"], "points.jsonl")))["gates"][gate]
    assert g["status"] == "pass", f"{gate}: " + "; ".join(g["notes"])


def test_the_synthesizer_alone(pcm, events):
    """A strong signal is boosted by leaving it as it is; synth=True still gives the synthetic voice."""
    z = HfSsbChannel().apply(transmit(pcm, events=events).marked,
                             ChannelConfig(snr_db=15.0, filter_preset="ssb_crystal8", seed=4)).astype(np.float32)
    rx = receive(z, synth=True)
    assert rx.info["whole"] and not rx.info["spoken"]
    assert np.array_equal(rx.boosted, z)
    assert len(rx.synth) == len(z) and rx.synth.dtype == np.float32
    assert np.std(rx.synth) > 0.01 and abs(np.corrcoef(rx.synth, z)[0, 1]) < 0.3


def test_transmit_and_receive_with_a_late_start(pcm, events):
    """The two calls other programs use. The recording starts 0.7 s before the message."""
    tx = transmit(pcm, events=events)
    assert tx.marked.dtype == np.float32 and len(tx.marked) == len(pcm)
    assert tx.info["blocks"] >= 1 and tx.info["blocks_dropped"] == 0
    late = np.concatenate([np.zeros(11200, np.float32), tx.marked])
    z = HfSsbChannel().apply(late, ChannelConfig(snr_db=9.0, cfo_hz=-20.0, filter_preset="ssb_crystal8", seed=4))
    rx = receive(z)
    assert b"".join(b.payload for b in rx.blocks) == tx.payload
    assert abs(rx.info["starts_at_s"] - 0.7) < 0.02 and rx.info["gaps"] == 0
    assert rx.info["whole"]
    first = min(e.start_ms for e in rx.events if e.ph_id in S.PHONES)
    said = min(e.start_ms for e in events if e.ph_id in S.PHONES)
    assert abs(first - 700 - said) < 150
    assert len(rx.boosted) == len(z) and rx.boosted.dtype == np.float32
    assert (rx.synth is not None) == rx.info["spoken"]
