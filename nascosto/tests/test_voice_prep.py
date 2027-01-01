"""The voice compressed and levelled before marking (pipeline/voice_prep.py). SPDX-License-Identifier: MIT"""
from __future__ import annotations

import numpy as np
import pytest

from nascosto.c3_wm_tx import TrebleLift
from nascosto.c7_eval import runner as C7
from nascosto.pipeline import PipelineConfig, transmit
from nascosto.pipeline.linkbench import events
from nascosto.pipeline.voice_prep import PrepConfig, envelope, gain_db, prepare

SR = 16000


def crest_db(x) -> float:
    """The transmitter's peak power over its mean power."""
    e = envelope(x)
    return 20 * np.log10(e.max()) - 10 * np.log10(np.mean(e ** 2))


@pytest.fixture(scope="module")
def corpus():
    return {c: TrebleLift().push(x) for c, x in C7.load_corpus()}


def test_peaks_come_down(corpus):
    before = [crest_db(x) for x in corpus.values()]
    after = [crest_db(prepare(x)) for x in corpus.values()]
    assert max(after) < 13.5 and np.mean(after) < np.mean(before) - 8


def test_same_result_from_a_quiet_microphone(corpus):
    x = corpus["libri_251_m"]
    assert np.allclose(prepare(x), prepare(x * 0.01), atol=2e-3)


def test_loud_and_quiet_speech_come_closer(corpus):
    x = corpus["libri_251_m"].copy()
    x[len(x) // 2:] *= 0.25                              # turned away from the microphone halfway: 12 dB
    y = prepare(x)
    p = [np.mean(envelope(h) ** 2) for h in np.array_split(y, 2)]
    assert abs(10 * np.log10(p[0] / p[1])) < 5


def test_what_is_not_sent_takes_no_room(corpus):
    """What the transmitter won't send must not use up the sound card's range."""
    for x in corpus.values():
        y = prepare(x)
        assert np.abs(y).max() < 2 * envelope(y).max()


def test_pauses_are_not_brought_up():
    rng = np.random.default_rng(1)
    t = np.arange(6 * SR) / SR
    talk = (t % 3 < 1.5)
    x = talk * 0.3 * np.sin(2 * np.pi * 700 * t) * (1 + np.sin(2 * np.pi * 4 * t)) / 2 + rng.normal(0, 0.0005, len(t))
    g = gain_db(x)
    ms = np.arange(len(g)) / 1000 % 3
    assert g[(ms > 2.0) & (ms < 2.5)].max() < g[ms < 1.5].max() + 1      # no more than the speech beside it got


def test_gain_is_smooth(corpus):
    """A jump in gain is a click, and spreads into the marks."""
    for x in corpus.values():
        assert np.abs(np.diff(gain_db(x))).max() < 4     # dB in a millisecond


@pytest.mark.parametrize("x", (np.zeros(0), np.zeros(SR), np.zeros(400), np.full(SR, 1e-7)))
def test_silence_and_scraps(x):
    y = prepare(x)
    assert len(y) == len(x) and np.isfinite(y).all() and np.max(np.abs(y), initial=0) < 0.01


def test_transmit_uses_it(corpus):
    pcm = dict(C7.load_corpus())["libri_251_m"]
    ev = events("libri_251_m")
    on = transmit(pcm * 0.02, events=ev)
    off = transmit(pcm, events=ev, cfg=PipelineConfig(prep=None))
    assert np.abs(on.marked).max() == pytest.approx(PrepConfig().peak, abs=1e-3)      # from a quiet recording too
    assert crest_db(on.marked) < crest_db(off.marked) - 3
    assert on.payload == off.payload
