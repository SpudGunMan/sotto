"""Studio codecs: the pipeline adapter (against a stand-in module) and the stand-in chain through the
loopback's HF channel. SPDX-License-Identifier: MIT"""
from __future__ import annotations

import sys
import types

import numpy as np
import pytest

from nascosto.studio import codec as K
from nascosto.studio.config import CodecSettings, Settings
from nascosto.studio.session import Session
from nascosto.studio.take import Take

SR = 16000


@pytest.fixture
def fake_pipeline(monkeypatch):
    """A nascosto.pipeline with the agreed transmit/receive shape, recording its calls."""
    from dataclasses import dataclass, field

    mod = types.ModuleType("nascosto.pipeline")
    calls = {}

    @dataclass
    class PipelineConfig:
        carriers: str = "both"
        packet_bytes: int = 16

        def codec(self):
            from nascosto.c1_phoneme import WordCodec
            return WordCodec(packet_bytes=self.packet_bytes)

    @dataclass
    class Marked:
        marked: np.ndarray
        payload: bytes
        events: list
        info: dict = field(default_factory=dict)

    @dataclass
    class Boosted:
        boosted: np.ndarray
        blocks: list
        events: list
        cues: list
        info: dict = field(default_factory=dict)
        synth: np.ndarray | None = None

    def transmit(pcm, sr=SR, *, frontend=None, events=None, cfg=None):
        calls["transmit"] = dict(sr=sr, frontend=frontend, events=events, cfg=cfg)
        payload = cfg.codec().packets(events)[0] if events else b""
        return Marked(np.asarray(pcm, np.float32) * 0.5, payload, list(events or []),
                      {"mode": cfg.carriers, "blocks": 1, "blocks_dropped": 2, "bit_rate": 9.5})

    def receive(audio, sr=SR, *, cfg=None, starts_at_s=0.0, synth=False, voice=None):
        calls["receive"] = dict(sr=sr, cfg=cfg, starts_at_s=starts_at_s, voice=voice)
        return Boosted(np.asarray(audio, np.float32) * 2, [], [], [], {"blocks_ok": 0, "locked": False},
                       np.asarray(audio, np.float32) * 3 if synth else None)

    mod.PipelineConfig = PipelineConfig
    mod.transmit = transmit
    mod.receive = receive
    monkeypatch.setitem(sys.modules, "nascosto.pipeline", mod)
    import nascosto
    monkeypatch.setattr(nascosto, "pipeline", mod, raising=False)
    return calls


def speechlike(seconds=6.0):
    t = np.arange(int(seconds * SR)) / SR
    env = (np.sin(2 * np.pi * 2.0 * t) > 0).astype(np.float32)
    return (0.3 * env * np.sin(2 * np.pi * 150 * t)).astype(np.float32)


def test_pipeline_adapter(fake_pipeline):
    assert K.pipeline_available()
    cs = CodecSettings(kind="auto", phonemes="text", text="hello world this is a test")
    c = K.make_codec(cs)
    assert isinstance(c, K.PipelineCodec)
    r = c.encode(speechlike())
    assert fake_pipeline["transmit"]["events"]          # typed words became events
    assert fake_pipeline["transmit"]["frontend"] is None
    assert r.info["codec"] == "pipeline" and r.info["blocks"] == 1
    assert "didn't fit" in r.info["warning"]
    assert "world this is a test" in r.info["words_sent"]     # homophones may come back respelled
    d = c.decode(speechlike(), starts_at_s=1.25)
    assert fake_pipeline["receive"]["starts_at_s"] == 1.25
    assert d.boosted is not None and d.info["blocks_ok"] == 0
    assert np.allclose(d.synth, speechlike() * 3)


def test_compression_can_be_switched_off():
    assert K.make_codec(CodecSettings(kind="auto", text="hello")).cfg.prep is not None
    assert K.make_codec(CodecSettings(kind="auto", text="hello", prep=False)).cfg.prep is None


def test_neural_voice_speaks_once_it_is_here(fake_pipeline, monkeypatch):
    from nascosto import c6_neural
    from nascosto.studio import voice as V
    cs = CodecSettings(kind="auto", text="hello")
    c = K.make_codec(cs)
    assert c.voice() is None and c.decode(speechlike()).info["voice"] == "synthesizer"
    assert fake_pipeline["receive"].get("voice") is None

    monkeypatch.setattr(V, "ready", lambda: True)
    monkeypatch.setattr(V, "voice_dir", lambda: "/voice")
    monkeypatch.setattr(c6_neural, "NeuralVoice", lambda folder: ["loaded", folder])
    c = K.make_codec(cs)
    assert c.decode(speechlike()).info["voice"] == "neural"
    first = fake_pipeline["receive"]["voice"]
    c.decode(speechlike())
    assert first == ["loaded", "/voice"] and fake_pipeline["receive"]["voice"] is first      # loaded once
    assert K.make_codec(CodecSettings(kind="auto", text="hello", neural=False)).voice() is None


def test_auto_takes_standin_for_the_pattern(fake_pipeline):
    assert isinstance(K.make_codec(CodecSettings(kind="auto", phonemes="pattern")), K.StandInCodec)
    with pytest.raises(K.CodecError):
        K.PipelineCodec(phonemes="pattern")


def test_pipeline_needs_words_or_model(fake_pipeline):
    c = K.PipelineCodec(phonemes="text", text="")
    with pytest.raises(K.CodecError, match="type what was said"):
        c.encode(speechlike())
    c = K.PipelineCodec(phonemes="c1", c1_model_dir="")
    with pytest.raises(K.CodecError, match="Get the recognizer"):
        c.encode(speechlike())


def test_text_events_and_words():
    from nascosto.c1_phoneme import WordCodec
    wc = WordCodec(packet_bytes=8)
    ev = K.text_events("cq cq this is a test", speechlike(), wc)
    assert ev and all(0 <= e.ph_id < 64 for e in ev)
    tws, end = K.text_timed_words("CAPITAL LETTERS", speechlike())
    assert [w.text for w in tws] == ["capital", "letters"]
    pk = wc.packets_words(tws, end_ms=end)
    assert "capital letters" in K.packet_words(wc, pk)
    assert K.packet_words(wc, [None]) == "…"


def test_standin_refuses_a_short_take():
    c = K.StandInCodec(phonemes="pattern", synth=False)
    with pytest.raises(K.CodecError, match="one block needs"):
        c.encode(speechlike(2.0))


def test_standin_round_trip_through_loopback_channel():
    """A corpus clip, the test pattern, sent through the loopback at 6 dB: every block arrives,
    numbered from where the message starts. About 25 s (C5 is the slow part)."""
    from nascosto.studio.audio import LoopbackBackend, corpus_clips
    clips = dict(corpus_clips())
    if "libri_251_m" not in clips:
        pytest.skip("corpus clip missing")
    s = Settings()
    s.audio.backend = "loopback"
    s.audio.tx_out = "loopback:tx"
    s.audio.rx_in = "loopback:rx"
    s.codec.kind = "standin"
    s.codec.phonemes = "pattern"
    s.codec.synth = False
    s.channel.snr_db = 6.0
    s.channel.cfo_hz = 20.0
    sess = Session(s, realtime=False)
    sess.set_backend(LoopbackBackend(sess.channel_config, realtime=False))
    sess.set_take("recorded", Take.load(clips["libri_251_m"]))
    enc = sess.encode()
    assert enc.info["packets_sent"] == 2
    assert enc.info["peak"] <= 1.0
    rep = sess.send()
    assert abs(rep.rx_starts_at_s - 0.25) < 0.1
    dec = sess.decode()
    assert dec.info["blocks_ok"] == 2
    assert dec.info["pattern_ok"] == 2
    assert abs(dec.info["df_hz"] - 20.0) < 2.0
