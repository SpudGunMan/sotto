"""The neural voice's own parts, and, when $NASCOSTO_VOICE has the networks, the voice. SPDX-License-Identifier: MIT"""
import numpy as np
import pytest

from nascosto.c1_phoneme import reference_events
from nascosto.c1_phoneme import symbols as S
from nascosto.c6_neural import NeuralVoice, find_voice
from nascosto.c6_neural.features import FPS, HI, HOP, LO, features, tuned
from nascosto.c6_neural.place import SILENCE, frames, phones, place
from nascosto.c6_neural.voice import N_FFT, overlap_add
from nascosto.contracts import PhonemeEvent


def _said():
    ids = [S.BOS, S.ID["h"], S.STRESS1, S.ID["i"], S.LONG, S.SPACE, S.ID["m"], S.ID["æ"], S.ID["n"], S.EOS]
    return phones([PhonemeEvent(i, 100 * k, 100, 255) for k, i in enumerate(ids)])


def test_marks_belong_to_their_phonemes():
    said = _said()
    assert [S.PHONEME_SYMBOLS[p.ph_id] for p in said] == list("himæn")
    assert [p.stress1 for p in said] == [0, 1, 0, 0, 0]
    assert [p.long for p in said] == [0, 1, 0, 0, 0]
    assert [p.new_word for p in said] == [1, 0, 1, 0, 0]
    assert said[1].end_ms == 500


def test_tuning_and_spectrum_put_a_tone_where_it_is():
    t = np.arange(32000) / 16000
    x = tuned(np.sin(2 * np.pi * 1050 * t) + 0.01 * np.sin(2 * np.pi * 500 * t), 50.0)
    f = features(x)
    assert f.shape == (1 + len(x) // HOP, 145)
    peak = f[20:-20, :HI - LO].argmax(1) + LO
    assert np.all(np.abs(peak * 12000 / 512 - 1000) < 24)


@pytest.mark.parametrize("near_ms", [None, 300.0])
def test_place_finds_phonemes_and_pauses_in_noisy_odds(near_ms):
    said = _said()
    true = [(30, 38), (38, 60), (75, 82), (82, 95), (95, 104)]
    spot = np.full(150, len(said))
    for k, (a, b) in enumerate(true):
        spot[a:b] = k
    rng = np.random.default_rng(1)
    odds = rng.normal(0, 1.5, (150, len(said) + 1))
    odds[np.arange(150), spot] += 4
    odds -= np.log(np.exp(odds).sum(1, keepdims=True))
    got = place(odds, np.log([b - a for a, b in true]), said, near_ms)
    assert np.abs(got - np.array(true)).max() <= 2
    ids, flags = frames(said, got, 150)
    assert ids[10] == SILENCE and ids[68] == SILENCE
    assert ids[50] == S.ID["i"] and flags[50, 0] == 1 and flags[50, 2] == 1


def test_place_copes_with_more_phonemes_than_time():
    said = _said()
    got = place(np.zeros((6, len(said) + 1)), np.full(len(said), 2.0), said)
    assert got[0, 0] >= 0 and got[-1, 1] <= 6 and np.all(np.diff(got[:, 0]) >= 0)


def test_overlap_add_undoes_a_spectrum():
    x = np.random.default_rng(0).normal(size=256 * 40)
    w = 0.5 - 0.5 * np.cos(2 * np.pi * np.arange(N_FFT) / N_FFT)
    p = np.pad(x, N_FFT // 2, mode="reflect")
    f = np.lib.stride_tricks.sliding_window_view(p, N_FFT)[::256] * w
    assert np.allclose(overlap_add(np.fft.rfft(f, axis=1).T)[:len(x)], x)


def test_a_folder_without_the_networks_says_so(tmp_path):
    pytest.importorskip("onnxruntime")
    assert find_voice(str(tmp_path)) is None
    with pytest.raises(FileNotFoundError, match="mel.onnx"):
        NeuralVoice(str(tmp_path))


@pytest.mark.skipif(find_voice() is None, reason="needs the networks in $NASCOSTO_VOICE")
def test_a_weak_signal_becomes_clear():
    """The words given, 0 dB and 50 Hz off: STOI over the gate of M3, which C6's own synthesizer misses."""
    from pystoi import stoi

    from nascosto.c4_channel import HfSsbChannel
    from nascosto.c7_eval import runner as C7
    from nascosto.contracts import ChannelConfig
    clip = "libri_251_m"
    pcm = np.asarray(dict(C7.load_corpus())[clip], float)
    y = HfSsbChannel().apply(pcm, ChannelConfig(snr_db=0.0, cfo_hz=50.0, filter_preset="ssb_crystal8", seed=3))
    out = NeuralVoice(find_voice()).speak(y, reference_events()[clip], 50.0)
    assert len(out) == len(pcm) and np.abs(out).max() <= 0.99
    assert stoi(pcm, out, 16000) > 0.72
    assert FPS == 93.75
