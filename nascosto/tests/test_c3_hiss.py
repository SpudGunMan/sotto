"""C3's hiss: the frozen pattern, how loud it is, streaming, and reading it back. SPDX-License-Identifier: MIT"""
from __future__ import annotations

import hashlib

import numpy as np
import pytest

from nascosto.c3_wm_tx import PitchPhaseEmbedder, StreamingEmbedder, hiss, measure
from nascosto.c3_wm_tx.hiss_reader import random_slots, read, slots as rx_slots
from nascosto.c3_wm_tx.layout import BITS_V2
from nascosto.c4_channel import HfSsbChannel
from nascosto.contracts import ChannelConfig, HissSlotTx

SLOT = 512
BAND = hiss.Loudness.BAND
FIRST_TURNS = [3, 1, 0, 1, 2, 3, 2, 2]
TURNS_SHA = "3559808108afe2a5"


def speechlike(seconds: float = 8.0, f0: float = 120.0) -> np.ndarray:
    """Syllables of a voice, loud and soft, with a pause of 0.6 s every 2 s."""
    n = int(16000 * seconds)
    t = np.arange(n) / 16000
    x = sum(k ** -0.8 * np.cos(2 * np.pi * k * f0 * t + k * k) for k in range(1, 28))
    loud = np.repeat(np.random.default_rng(3).choice([0.2, 0.5, 1.0], n // 3200 + 1), 3200)[:n]
    loud = loud * (0.55 - 0.45 * np.cos(2 * np.pi * 5 * t)) * (t % 2 < 1.4)
    k = np.hanning(481)
    return 0.05 * x * np.convolve(loud, k / k.sum(), "same")


def random_bits(x: np.ndarray, seed: int = 1) -> list[HissSlotTx]:
    return random_slots(len(x) // SLOT, seed)


def alone(x: np.ndarray, bits: list[HissSlotTx]) -> np.ndarray:
    """What the hiss adds, with no other marks."""
    return PitchPhaseEmbedder().embed(x, [], hiss=bits).astype(float) - x


def rms(x: np.ndarray) -> float:
    return float(np.sqrt(np.mean(np.convolve(x, BAND, "same") ** 2)))


def test_the_pattern_is_frozen():
    """HISS.md version 1. A change here is a new version: old receivers can't read it."""
    assert hiss.HISS_VERSION == 1 and hiss.BITS == 120 and hiss.PERIOD == 64
    assert hiss.TURNS[0, :8].tolist() == FIRST_TURNS
    assert hashlib.sha256(hiss.TURNS.astype(np.uint8).tobytes()).hexdigest()[:16] == TURNS_SHA
    assert hiss.START[:5].tolist() == [0, 316, 120, 436, 240]
    assert np.all(hiss.KNOWN.sum(1) == 15)
    assert np.flatnonzero(hiss.KNOWN[0])[:2].tolist() == [0, 5] and np.flatnonzero(hiss.KNOWN[1])[0] == 3
    s = hiss.symbols(0, np.ones(120))
    assert np.allclose(np.abs(s), 1) and np.isclose(s[0], 1j ** hiss.TURNS[0, 0])
    assert np.isclose(s[1], np.exp(0.25j * np.pi) * 1j ** hiss.TURNS[0, 1])


def test_symbols_join_without_a_beat():
    """Neighbouring symbols of a tone overlap at constant power, so nothing pulses at the slot rate."""
    w = np.zeros(4 * SLOT + hiss.RAMP)
    for j in range(4):
        w[j * SLOT:j * SLOT + hiss.SYMBOL] += hiss.WINDOW ** 2
    assert np.allclose(w[hiss.RAMP:4 * SLOT], 1)
    x = speechlike(12.0) * 0 + 0.1 * np.cos(2 * np.pi * 1000 * np.arange(192000) / 16000)     # steady level
    e = np.convolve(alone(x, random_bits(x))[32000:160000], BAND, "same")
    e = (e[:len(e) // 16 * 16] ** 2).reshape(-1, 16).mean(1)
    s = np.abs(np.fft.rfft((e - e.mean()) * np.hanning(len(e)))) ** 2
    f = np.fft.rfftfreq(len(e), 1e-3)
    near = np.abs(f - 31.25)
    assert s[near < 0.3].mean() < 4 * s[(near > 1) & (near < 6)].mean()


def test_off_means_untouched():
    x = speechlike(3.0)
    slots = measure.bits_for(len(x) // SLOT, BITS_V2, 1)
    a = PitchPhaseEmbedder().embed(x, slots)
    assert np.array_equal(a, PitchPhaseEmbedder().embed(x, slots, hiss=[]))
    with pytest.raises(ValueError):
        PitchPhaseEmbedder().embed(x, slots, hiss=[HissSlotTx(0, (1,) * 48)])


def test_only_the_slots_named_get_hiss():
    """Any order, voiced or not; the rest stay clean but for the ramps of their neighbours' symbols."""
    x = speechlike(4.0)
    b = random_bits(x)
    w = alone(x, [b[61], b[60]])
    assert np.abs(w[:60 * SLOT]).max() < 1e-6 and np.abs(w[62 * SLOT + SLOT + hiss.RAMP:]).max() < 1e-6
    assert rms(w[60 * SLOT:62 * SLOT]) > 0


def test_it_follows_the_voice():
    x = speechlike(10.0)
    w = alone(x, random_bits(x))
    lx, lw = (np.sqrt(np.convolve(np.convolve(v, BAND, "same") ** 2, np.ones(640) / 640, "same")) for v in (x, w))
    mean = rms(x[32000:])
    db = 20 * np.log10(lx / mean + 1e-9)
    body = np.arange(len(x)) > 48000
    under = 20 * np.log10(lx / (lw + 1e-12) + 1e-12)
    assert 6 < np.median(under[body & (db > 3)]) < 14                   # up with loud speech
    soft = body & (db > -14) & (db < -9)
    assert np.median(under[soft]) > np.median(under[body & (db > 3)]) + 3        # further down under quiet speech
    t = np.arange(len(x)) / 16000 % 2
    pause = body & (t > 1.65) & (t < 1.8)
    assert -20 < 20 * np.log10(np.sqrt(np.mean(w[pause] ** 2)) / mean) < -13     # soft in the pauses


def test_nothing_low_under_speech():
    """No hiss beside a voice's low harmonics: a man sounded doubled when there was."""
    x = np.tile(speechlike(1.4), 5)
    w = alone(x, random_bits(x))[32000:]
    s = np.abs(np.fft.rfft(w)) ** 2
    f = np.fft.rfftfreq(len(w), 1 / 16000)
    assert s[(f > 350) & (f < 950)].mean() < 0.02 * s[(f > 1350) & (f < 2600)].mean()


def test_loudness_scales_and_silence_stays_silent():
    x = speechlike(5.0)
    b = random_bits(x)
    a, c = alone(x, b), alone(0.1 * x, b)
    assert np.isclose(rms(c), 0.1 * rms(a), rtol=0.02)
    assert np.abs(alone(np.zeros(32000), random_bits(np.zeros(32000)))).max() < 1e-6


def test_streams_in_any_blocks_within_the_same_delay():
    x = speechlike(4.0)
    n = len(x) // SLOT
    bits, slots = random_bits(x), {s.slot_idx: s for s in measure.bits_for(n, BITS_V2, 1)}
    whole = PitchPhaseEmbedder().embed(x, list(slots.values()), hiss=bits)
    e = StreamingEmbedder(slots.get, {h.slot_idx: h for h in bits}.get)
    out, rng, i = [], np.random.default_rng(0), 0
    while i < len(x):
        k = int(rng.integers(1, 1500))
        out.append(e.push(x[i:i + k]))
        i += k
        assert min(i, len(x)) - sum(map(len, out)) <= e.DELAY
        assert e.hiss.sum.shape[1] < 6 * SLOT and e.hiss.gains.shape[1] < 1000
    y = np.concatenate(out + [e.flush()])
    assert len(y) == len(x) and np.allclose(y, whole, atol=1e-6)


@pytest.mark.parametrize("cfo", [0.0, -37.0])
def test_reads_back_off_tune_through_crystal_filters(cfo):
    """At 0 dB, with Mode H in the same audio, the known cells find the tuning, and soft values added over
    repeats of a bit come out right. The reader is told no pitch."""
    x = speechlike(12.0)
    n = len(x) // SLOT
    word = np.random.default_rng(5).integers(0, 2, 60)               # 60 bits, each on ~750 cells
    where = np.random.default_rng(6).integers(0, 60, (n, 120))
    y = PitchPhaseEmbedder().embed(x, measure.bits_for(n, BITS_V2, 1), hiss=[HissSlotTx(j, tuple(v)) for j, v in enumerate(word[where].tolist())])
    ch = HfSsbChannel()
    r = ch.apply(y, ChannelConfig(snr_db=0.0, cfo_hz=cfo, filter_preset="ssb_crystal8", seed=4))
    sigma = np.sqrt(ch.last_info["noise_band_power"] * 8000 / 2400)
    rx = rx_slots(*read(r, sigma), r, sigma)
    for s in rx:
        s.validate()
    assert abs(rx[0].df_hz - cfo) < 0.3
    soft = np.array([s.llr for s in rx])
    got = np.bincount(where[:len(soft)].ravel(), soft.ravel(), 60)
    assert np.array_equal(got > 0, word > 0)
