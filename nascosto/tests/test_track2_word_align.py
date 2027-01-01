"""Track 2 unit tests: C1 WordCodec (words + phoneme-escape + sparse anchors)
and C6 production anchor-constrained, cue-weighted RX aligner.

SPDX-License-Identifier: MIT
"""
from __future__ import annotations

import os
import random

import numpy as np
import pytest
from scipy.signal import butter, sosfiltfilt

from nascosto.c1_phoneme import (
    ANCHOR_CONF_Q8,
    UNTIMED_CONF_Q8,
    CorruptPayload,
    TimedWord,
    WordCodec,
    reference_events,
)
from nascosto.c1_phoneme import symbols as S
from nascosto.c1_phoneme.coder import TOTAL
from nascosto.c1_phoneme.word_codec import _events_to_timed_words, sound_of, word_tables
from nascosto.c6_synth import C6Config, HybridSynth
from nascosto.c6_synth import align as AL
from nascosto.c6_synth import analysis as A
from nascosto.c6_synth import cues as C
from nascosto.contracts import PhonemeEvent

pystoi = pytest.importorskip("pystoi")

CLIPS = reference_events()
SAMPLES = os.path.join(os.path.dirname(__file__), "..", "..", "docs", "samples", "v38")


def _channel(x, snr_db, seed=7):
    sos = butter(8, [300, 2700], btype="band", fs=16000, output="sos")
    y = sosfiltfilt(sos, x)
    n = sosfiltfilt(sos, np.random.default_rng(seed).standard_normal(len(x)))
    return (y + n * np.sqrt(np.mean(y ** 2) / np.mean(n ** 2) / 10 ** (snr_db / 10))).astype(np.float32)


# ------------------------------------------------------------------ C1 WordCodec tests

def test_word_codec_empty_and_validation():
    wc = WordCodec()
    assert wc.pack([]) == b""
    assert wc.pack_words([]) == b""
    assert wc.unpack(b"") == []
    with pytest.raises(CorruptPayload):
        wc.unpack(b"\0" * 16)
    with pytest.raises(ValueError):
        WordCodec(packet_bytes=4)
    with pytest.raises(ValueError):
        WordCodec(anchor_grid_ms=2)


def test_word_codec_roundtrip_prose_ham_callsigns_numbers_and_oov():
    phrases = [
        "The dog chased the ball across the yard, and nobody tried to stop it.",
        "W1AW, this is KD7ABC. You are five nine in Seattle.",
        "CQ CQ CQ, this is AG7EW calling CQ and standing by.",
        "The net meets at 1930 on 3.985 megahertz, lower sideband.",
        "N0QZX, please move up five to 14.250 and call again, over.",
        "Dorriforth met Syrtis near Tilney and Tilney again with xyzzyplugh.",
    ]
    for packet_bytes in (None, 16):
        wc = WordCodec(packet_bytes=packet_bytes, anchor_interval_ms=650, anchor_grid_ms=30, espeak=True)
        for text in phrases:
            payload = wc.pack_text(text)
            assert len(payload) > 0
            if packet_bytes is not None:
                assert len(payload) % packet_bytes == 0
            events = wc.unpack(payload)
            assert len(events) >= 4
            assert events[0].ph_id == S.BOS and events[-1].ph_id == S.EOS
            for e in events:
                e.validate()
            # Must contain word spaces, stress marks, and both anchor & untimed tags
            ph_ids = [e.ph_id for e in events]
            assert S.SPACE in ph_ids
            assert any(p in S.STRESS for p in ph_ids)
            assert any(e.conf_q8 == ANCHOR_CONF_Q8 for e in events)
            assert any(e.conf_q8 == UNTIMED_CONF_Q8 for e in events)
            assert all(b.start_ms >= a.start_ms for a, b in zip(events, events[1:]))


def test_word_codec_espeak_and_fallback_spelling():
    text = "The civilian specialists in other fields were flying to Lower Syrtis."
    wc_es = WordCodec(espeak=True)
    wc_fb = WordCodec(espeak=False)
    ev_es = wc_es.unpack(wc_es.pack_text(text))
    ev_fb = wc_fb.unpack(wc_fb.pack_text(text))
    assert len(ev_es) > 20 and len(ev_fb) > 20
    # Both produce valid SottoTTS phone streams with folded phones matching closely
    p_es = S.fold(S.to_phones([e.ph_id for e in ev_es]))
    p_fb = S.fold(S.to_phones([e.ph_id for e in ev_fb]))
    assert S.edits(p_es, p_fb) / max(1, len(p_es)) < 0.15
    # Cross-compatibility: pack with espeak=True, unpack with espeak=False (and vice versa)
    for pkt_b in (None, 16):
        a = WordCodec(packet_bytes=pkt_b, espeak=True)
        b = WordCodec(packet_bytes=pkt_b, espeak=False)
        ev_ab = b.unpack(a.pack_text(text))
        ev_ba = a.unpack(b.pack_text(text))
        assert len(ev_ab) > 20 and len(ev_ba) > 20


def test_align_to_cues_edge_cases():
    from nascosto.contracts import AnalogCue
    wc = WordCodec(packet_bytes=16, anchor_interval_ms=650, anchor_grid_ms=30, espeak=False)
    ev = wc.unpack(wc.pack_text("hi there"))
    cues_unv = [AnalogCue(i, 0.0, 0.0, 0.0, -60.0, -30.0, (0.0,) * 20, (-20.0,) * 20) for i in range(60)]
    assert AL.align_to_cues([], cues_unv, 60) == []
    assert AL.align_to_cues(ev, cues_unv, 0) == ev
    out_unv = AL.align_to_cues(ev, cues_unv, 60)
    assert len(out_unv) == len(ev)
    assert [e.ph_id for e in out_unv] == [e.ph_id for e in ev]
    out_short = AL.align_to_cues(ev, cues_unv[:2], 2)
    assert len(out_short) == len(ev)


def test_word_codec_phoneme_escape_lossless_for_arbitrary_oov():
    """Explicit raw phoneme-escaped chunks roundtrip with exact SottoTTS token ids."""
    raw_ph = (S.ID["k"], S.STRESS1, S.ID["æ"], S.ID["t"], S.ID["ʃ"])
    words = [
        TimedWord("this", 100, 300),
        TimedWord("is", 300, 450),
        TimedWord("", 450, 900, ph_ids=raw_ph),
        TimedWord("", 950, 1400, ph_ids=raw_ph),  # exercises OOV recency cache
        TimedWord("over", 1450, 1900),
    ]
    wc = WordCodec(packet_bytes=None, anchor_interval_ms=650, anchor_grid_ms=20, espeak=True)
    payload = wc.pack_words(words, end_ms=2000)
    ev = wc.unpack(payload)
    ids = [e.ph_id for e in ev]
    # Exact raw_ph sequence must appear twice in the unpacked event stream
    seq = list(raw_ph)
    hits = sum(ids[i:i + len(seq)] == seq for i in range(len(ids) - len(seq) + 1))
    assert hits >= 2


def test_word_codec_sparse_anchor_accuracy():
    """Anchored word start times survive quantization within <= anchor_grid_ms // 2 + 5 ms."""
    words = [
        TimedWord("the", 200, 350),
        TimedWord("quick", 350, 620),
        TimedWord("brown", 650, 950),
        TimedWord("fox", 1000, 1300),
        TimedWord("jumps", 1500, 1850),   # 200 ms pause before "jumps"
        TimedWord("over", 1900, 2200),
        TimedWord("the", 2220, 2350),
        TimedWord("lazy", 2400, 2800),
        TimedWord("dog", 2850, 3200),
    ]
    wc = WordCodec(packet_bytes=None, anchor_interval_ms=650, anchor_grid_ms=30, espeak=True)
    ev = wc.unpack(wc.pack_words(words, end_ms=3300))
    anchors = [e for e in ev if e.conf_q8 == ANCHOR_CONF_Q8 and e.ph_id in S.PHONES]
    assert len(anchors) >= 3
    # First phone anchor matches 200 ms within half a 30 ms grid step
    assert abs(anchors[0].start_ms - 200) <= 15
    # Every interior anchor corresponds closely to one of the true word start times
    true_starts = [w.start_ms for w in words]
    for a in anchors:
        assert min(abs(a.start_ms - ts) for ts in true_starts) <= 20


@pytest.mark.parametrize("lost", [(0,), (2,), (1, 2), "last"])
def test_word_codec_16byte_packet_loss_resilience(lost):
    wc = WordCodec(packet_bytes=16, anchor_interval_ms=650, anchor_grid_ms=30, espeak=True)
    ev_ref = CLIPS["libri_777_m"]
    pkts = wc.packets(ev_ref)
    assert len(pkts) >= 4
    assert all(len(p) == 16 for p in pkts)

    lost_idx = (len(pkts) - 1,) if lost == "last" else lost
    zeroed = b"".join(bytes(16) if k in lost_idx else p for k, p in enumerate(pkts))
    none_list = [None if k in lost_idx else p for k, p in enumerate(pkts)]

    for back in (wc.unpack(zeroed), wc.unpack_packets(none_list)):
        assert len(back) > 0
        for e in back:
            e.validate()
        assert all(b.start_ms >= a.start_ms for a, b in zip(back, back[1:]))


def test_word_codec_garbage_never_hangs_or_crashes():
    rng = random.Random(42)
    for _ in range(60):
        junk = bytes(rng.randrange(256) for _ in range(rng.randrange(1, 48)))
        for wc in (WordCodec(), WordCodec(packet_bytes=16)):
            try:
                for e in wc.unpack(junk):
                    e.validate()
            except CorruptPayload:
                pass


# ------------------------------------------------------------------ C6 RX Aligner tests

def test_c6_auto_rx_align_preserves_fully_timed_events():
    """Fully-timed events (conf_q8 == 255 everywhere) are NOT altered by rx_align='auto'."""
    ev = CLIPS["libri_251_m"]
    assert not AL.is_sparse_anchored(ev)
    sf = pytest.importorskip("soundfile")
    x, _ = sf.read(os.path.join(SAMPLES, "librispeech_251_m__original16.flac"), dtype="float32")
    z = _channel(x, 0.0, seed=7)
    an = A.analyse_clean(x)
    f0, vp = C.degrade_pitch(an["f0"], an["voiced_prob"], seed=1)
    cs = C.extract(z, f0, vp)

    y_auto = HybridSynth(C6Config(rx_align="auto")).reconstruct(ev, cs, z)
    y_off = HybridSynth(C6Config(rx_align="off")).reconstruct(ev, cs, z)
    assert np.allclose(y_auto, y_off, atol=1e-6)


def test_c6_cue_weighted_aligner_pins_anchors_and_beats_raw_ssb():
    """WordCodec + sparse anchors + C6 cue-weighted aligner strictly beats raw SSB at 0 and -3 dB."""
    sf = pytest.importorskip("soundfile")
    wc = WordCodec(packet_bytes=16, anchor_interval_ms=650, anchor_grid_ms=30, espeak=True)

    for snr in (0.0, -3.0):
        raw_scores, aligned_scores, unaligned_scores = [], [], []
        for cid, fname in (
            ("libri_251_m", "librispeech_251_m__original16.flac"),
            ("libri_3536_f", "librispeech_3536_f__original16.flac"),
        ):
            x, _ = sf.read(os.path.join(SAMPLES, fname), dtype="float32")
            z = _channel(x, snr, seed=7)
            an = A.analyse_clean(x)
            f0, vp = C.degrade_pitch(an["f0"], an["voiced_prob"], seed=1)
            cs = C.extract(z, f0, vp)

            payload = wc.pack(CLIPS[cid])
            ev_sparse = wc.unpack(payload)
            assert AL.is_sparse_anchored(ev_sparse)

            # Verify anchor pinning accuracy
            ev_aligned = AL.align_to_cues(ev_sparse, cs, A.n_frames(len(z)))
            assert len(ev_aligned) == len(ev_sparse)
            assert [e.ph_id for e in ev_aligned] == [e.ph_id for e in ev_sparse]
            for a, b in zip(ev_sparse, ev_aligned):
                if a.conf_q8 == ANCHOR_CONF_Q8 and a.ph_id in S.PHONES:
                    assert abs(a.start_ms - b.start_ms) <= 20

            y_aligned = HybridSynth(C6Config(rx_align="auto")).reconstruct(ev_sparse, cs, z)
            y_unaligned = HybridSynth(C6Config(rx_align="off")).reconstruct(ev_sparse, cs, z)
            raw_scores.append(float(pystoi.stoi(x, z, 16000)))
            aligned_scores.append(float(pystoi.stoi(x, y_aligned, 16000)))
            unaligned_scores.append(float(pystoi.stoi(x, y_unaligned, 16000)))

        assert np.mean(aligned_scores) > np.mean(raw_scores), (
            f"{snr} dB: aligned {np.mean(aligned_scores):.3f} did not beat raw {np.mean(raw_scores):.3f}"
        )
        assert np.mean(aligned_scores) > np.mean(unaligned_scores) + 0.08


# --------------------------------------------------------------------- the word predictor

def test_every_word_can_be_coded_after_any_other():
    wt = word_tables()
    rng = random.Random(3)
    for _ in range(40):
        before, last = (rng.choice((-1, rng.randrange(wt.n_vocab))) for _ in range(2))
        bucket = rng.randrange((wt.n_vocab + 255) // 256)
        for cum, freq in (wt.table(before, last), wt.table(before, last, bucket)):
            assert int(freq.min()) >= 1 and int(freq.sum()) == TOTAL
            assert np.array_equal(cum, np.cumsum(freq) - freq)


@pytest.mark.parametrize("seed", range(6))
def test_any_words_survive(seed):
    rng = random.Random(seed)
    wt = word_tables()
    said = rng.sample(sorted(wt.vocab), 12) + ["qwyzzik"]
    rng.shuffle(said)
    wc = WordCodec(packet_bytes=None, anchor_interval_ms=None)
    data = wc.pack_words([TimedWord(w, 300 * i, 300 * i + 300) for i, w in enumerate(said)])
    got = [w[0] for w in wc._read_units(data)[2]]
    assert got == [w if w in wt.vocab else None for w in said]      # None: spelled in phonemes


def test_a_rare_word_is_found_by_its_sound_and_costs_half_as_much_as_its_phonemes():
    wt, wc = word_tables(), WordCodec(packet_bytes=None, anchor_interval_ms=None, espeak=False)
    assert wt.vocab["tilney"] >= wt.first_rare
    events = wc.unpack(wc.pack_text("what did miss tilney say"))
    assert [w.text for w in _events_to_timed_words(events)[0]] == ["what", "did", "miss", "tilney", "say"]
    assert wt.bits(-1, -1, wt.vocab["tilney"]) < 28


def test_the_sounds_in_the_file_are_the_ones_made_here():
    """If the speller changes, tools/train_word_tables.py has to pack the table again, or rare words aren't found."""
    wt = word_tables()
    for k in range(0, len(wt.vocab_list) - wt.first_rare, 1500):
        w = wt.vocab_list[wt.first_rare + k]
        assert w in wt.rare_words(sound_of(w)), w


def test_it_leans_on_the_table_that_foresees_the_message():
    wt = word_tables()
    ends = []
    for text in ("the old man looked up at her with a countenance of great sorrow and replied that he knew not",
                 "so what i want you guys to do is just go ahead and click on the link in the video okay"):
        lean, a, b = 1 << 15, -1, wt.start
        for w in text.split():
            lean = wt.learn(a, b, wt.vocab[w], lean)
            a, b = b, wt.vocab[w]
        ends.append(lean)
    assert ends[1] < 1 << 14 and ends[0] > 3 << 14


def test_the_two_words_before_make_a_word_cheaper():
    wt = word_tables()
    v = wt.vocab
    assert wt.bits(v["one"], v["of"], v["the"]) < wt.bits(-1, -1, v["the"])
    assert wt.bits(v["cq"], v["cq"], v["cq"]) < 4


def test_of_words_that_sound_alike_the_likeliest_is_sent():
    for text, sent in (("i will right a letter", "write"), ("turn write at the corner", "right")):
        ev = [e for e in WordCodec(espeak=False).unpack(WordCodec(espeak=False).pack_text(text))]
        assert sent in [w.text for w in _events_to_timed_words(ev)[0]]
