"""C3 phase embedder: layout, streaming, transparency and loopback gates. SPDX-License-Identifier: MIT

The layout and streaming tests need numpy only. The corpus gates need a FLAC reader (soundfile or
ffmpeg), and the PESQ and STOI ones need pesq and pystoi; without them they are skipped.
"""
from __future__ import annotations

from concurrent.futures import ProcessPoolExecutor
import os

import numpy as np
import pytest

from nascosto.c3_wm_tx import (BANDS, BITS_V2, PitchPhaseEmbedder, StreamingEmbedder, TrebleLift, carriers,
                                measure)
from nascosto.c3_wm_tx.layout import angles_v2, bits_v2, harmonics_v2, soft_v2
from nascosto.c3_wm_tx.lift import gain_db
from nascosto.c3_wm_tx.loopback import read
from nascosto.contracts import PhaseEmbedder, WmSlotTx

SLOT = 512


def random_slots(n: int, n_bits: int, seed: int = 1) -> list[WmSlotTx]:
    b = np.random.default_rng(seed).integers(0, 2, (n, 4))
    return [WmSlotTx(j, True, n_bits, tuple(int(v) for v in b[j, :n_bits])) for j in range(n)]


def vowel(f0: float, seconds: float = 1.6, seed: int = 0) -> np.ndarray:
    """A steady voice with a slow pitch wobble, every harmonic at its own phase."""
    n = int(16000 * seconds)
    t = np.arange(n) / 16000
    phi = 2 * np.pi * np.cumsum(f0 * (1 + 0.01 * np.sin(2 * np.pi * 2.5 * t))) / 16000
    rng = np.random.default_rng(seed)
    x = sum(k ** -0.8 * np.cos(k * phi + rng.uniform(0, 2 * np.pi))
            for k in range(1, int(3400 / f0) + 1))
    return 0.2 * x / np.max(np.abs(x))


# ---- the layout ----

def test_layout_table():
    assert carriers(100.0, 4) == [(k, ((k - 1) // 2) % 4) for k in range(5, 27, 2)]
    assert carriers(200.0, 4) == [(3, 1), (5, 2), (7, 3), (9, 0), (11, 1), (13, 2)]
    assert carriers(200.0, 2) == [(5, 0), (7, 1), (9, 0)]
    for n_bits, (lo, hi) in BANDS.items():
        for f in np.arange(65.0, 420.0, 3.7):
            for k, b in carriers(f, n_bits):
                assert k % 2 == 1 and k >= 3 and lo <= k * f <= hi and 0 <= b < n_bits
    # every bit has a carrier up to the pitches MODULATION.md gives
    assert {b for _, b in carriers(288.0, 4)} == {0, 1, 2, 3}
    assert {b for _, b in carriers(290.0, 4)} == {1, 2, 3}


@pytest.mark.parametrize("n_bits", [4, 2])
def test_bit_sets_second_difference_phase(n_bits):
    """D_k is 0 for bit 0 and 180 degrees for bit 1, measured without any of C3's own code: a DFT
    at the known harmonics of a voice whose pitch doesn't move."""
    n, f0 = SLOT * 50, 125.0                     # 4 whole periods in a slot
    t = np.arange(n) / 16000
    rng = np.random.default_rng(3)
    ph = rng.uniform(0, 2 * np.pi, 27)
    x = 0.02 * sum(np.cos(2 * np.pi * k * f0 * t + ph[k]) for k in range(1, 27))
    slots = random_slots(50, n_bits)
    e = PitchPhaseEmbedder()
    y = e.embed(x, slots)
    marked = e.marked()
    assert sum(marked) > 40
    for j in np.flatnonzero(marked)[1:-1]:
        mid = slice(j * SLOT + 192, j * SLOT + 320)                    # one period, slot middle
        z = [np.sum(y[mid] * np.exp(-2j * np.pi * k * f0 * t[mid])) for k in range(27)]
        for k, b in carriers(f0, n_bits):
            c = np.cos(np.angle(z[k + 1] * z[k - 1] / z[k] ** 2))
            assert c * (1 - 2 * slots[j].bits[b]) > 0.7, (j, k)


def test_even_harmonics_are_left_alone():
    n, f0 = SLOT * 40, 125.0
    t = np.arange(n) / 16000
    x = 0.02 * sum(np.cos(2 * np.pi * k * f0 * t + k * k) for k in range(1, 27))
    y = PitchPhaseEmbedder().embed(x, random_slots(40, 4))
    s = slice(4096, 4096 + 8192)
    for k in range(2, 27, 2):
        e = np.exp(-2j * np.pi * k * f0 * t[s])
        a, b = np.sum(x[s] * e), np.sum(y[s] * e)
        assert abs(b / a - 1) < 0.05, k


# ---- the contract ----

def test_satisfies_protocol():
    e = PitchPhaseEmbedder()
    assert isinstance(e, PhaseEmbedder)
    x = vowel(140.0)
    y = e.embed(x.astype(np.float32), random_slots(len(x) // SLOT, 4))
    assert y.dtype == np.float32 and y.shape == x.shape and np.isfinite(y).all()
    with pytest.raises(ValueError):
        e.embed(x, [], sr=8000)


@pytest.mark.parametrize("n", [0, 1, 100, 511, 512, 513, 5000])
def test_any_length(n):
    x = vowel(140.0)[:n]
    e = PitchPhaseEmbedder()
    assert len(e.embed(x, random_slots(20, 4))) == n
    assert len(e.marked()) == len(e.voiced_mask(x)) == n // SLOT


def test_unmarked_audio_passes_untouched():
    rng = np.random.default_rng(0)
    noise = 0.1 * rng.standard_normal(16000)
    voice = vowel(140.0)
    n = len(voice) // SLOT
    e = PitchPhaseEmbedder()
    for x, slots in (
        (np.zeros(16000), random_slots(31, 4)),
        (noise, random_slots(31, 4)),
        (voice, []),
        (voice, [WmSlotTx(j, False, 0) for j in range(n)]),
        (voice, [WmSlotTx(j, False, 4, (1, 0, 1, 0)) for j in range(n)]),
    ):
        assert np.array_equal(e.embed(x, slots), x.astype(np.float32))
        assert not any(e.marked())


def test_mask_is_what_gets_marked():
    x = np.concatenate([np.zeros(4000), vowel(110.0, 0.8), np.zeros(6000), vowel(210.0, 0.8)])
    e = PitchPhaseEmbedder()
    mask = e.voiced_mask(x)
    e.embed(x, random_slots(len(x) // SLOT, 4))
    assert e.marked() == mask
    assert 0.4 < np.mean(mask) < 0.75


# ---- streaming ----

def test_streaming_matches_whole_clip_within_the_stated_delay():
    x = np.concatenate([np.zeros(3000), vowel(120.0, 1.0), vowel(230.0, 1.0), np.zeros(3000)])
    slots = {s.slot_idx: s for s in random_slots(len(x) // SLOT + 1, 4)}
    whole = PitchPhaseEmbedder().embed(x, list(slots.values()))
    for block in (37, 160, 512, 4000):
        st = StreamingEmbedder(slots.get)
        out, got = [], 0
        for i in range(0, len(x), block):
            out.append(st.push(x[i:i + block]))
            got += len(out[-1])
            assert got >= min(i + block, len(x)) - st.DELAY
        out.append(st.flush())
        y = np.concatenate(out)
        assert len(y) == len(x)
        assert np.max(np.abs(y - whole)) < 1e-6, block


def test_streaming_state_stays_small():
    st = StreamingEmbedder(lambda j: WmSlotTx(j, True, 4, (1, 0, 1, 1)))
    x = vowel(130.0, 2.0)
    sizes = []
    for _ in range(6):
        st.push(x)
        sizes.append(len(st.x) + len(st.x8) + len(st.phi) + len(st.path.f) + len(st.path.f0))
    assert max(sizes) < 20000 and st.phi_next < 200.0


@pytest.mark.parametrize("f0", [85.0, 125.0, 200.0, 270.0])
@pytest.mark.parametrize("n_bits", [4, 2])
def test_synthetic_loopback(f0, n_bits):
    x = vowel(f0)
    slots = random_slots(len(x) // SLOT, n_bits)
    e = PitchPhaseEmbedder()
    y = e.embed(x, slots)
    wrong = total = 0
    for s, r, m in zip(slots, read(y, n_bits), e.marked()):
        r.validate()
        if m and r.n_bits:
            total += n_bits
            wrong += sum((v > 0) != b for v, b in zip(r.llr, s.bits))
    assert total > 0.8 * n_bits * len(slots)
    assert wrong <= 0.02 * total


# ---- the C3 gate over the eight corpus clips ----

@pytest.fixture(scope="module", params=[4, 2], ids=["mode_a", "mode_b"])
def gate(request, corpus_manifest):
    base = os.path.join(os.path.dirname(__file__), "..", "data")
    try:
        clips = [(c["id"], measure.load(os.path.join(base, c["path"])))
                 for c in corpus_manifest["clips"]]
    except (ImportError, OSError) as e:
        pytest.skip(f"no FLAC reader: {e}")
    with ProcessPoolExecutor() as pool:
        return list(pool.map(measure.clip, *zip(*clips), [request.param] * len(clips)))


def test_gate_loopback_bit_errors(gate):
    assert sum(r["wrong"] for r in gate) <= 0.02 * sum(r["read"] for r in gate)
    assert sum(r["read"] for r in gate) >= 0.9 * sum(r["sent"] for r in gate)


def test_gate_papr_and_level(gate):
    assert max(r["papr_delta_db"] for r in gate) <= 0.5
    assert max(abs(r["rms_delta_db"]) for r in gate) <= 0.2


def test_gate_pesq(gate):
    pytest.importorskip("pesq")
    assert np.mean([r["pesq_nb_drop"] for r in gate]) <= 0.25


def test_gate_stoi(gate):
    pytest.importorskip("pystoi")
    assert max(r["stoi_drop"] for r in gate) <= 0.015


# ---- layout version 2 (Mode H) ----

def test_v2_bits_and_angles_round_trip():
    rng = np.random.default_rng(0)
    for f0 in np.arange(65.0, 420.0, 1.3):
        bits = rng.integers(0, 2, BITS_V2)
        refs, data = harmonics_v2(f0)
        assert len(refs) == 2 and len(data) >= 3
        assert refs[0] * f0 >= 600 > (refs[0] - 1) * f0 and data[-1] * f0 <= 2700
        a = angles_v2(f0, bits)
        ks = refs + data
        assert sorted(a) == ks
        # any carrier phase, and a pulse phase the reader has already taken off
        u = soft_v2(ks, np.array([np.exp(1j * (a[k] + 0.7)) for k in ks]), refs)
        for k in data:
            i, q = bits_v2(k)
            assert u[k].real * (2 * bits[i] - 1) > 0.7
            assert u[k].imag * (2 * bits[q] - 1) > 0.7


def test_v2_sets_the_stated_phases_and_leaves_the_lows_alone():
    """Measured with a DFT on a voice whose pitch doesn't move: the phase between neighbours, once
    the two references have given the pulse phase."""
    n, f0 = SLOT * 50, 125.0
    t = np.arange(n) / 16000
    ph = np.random.default_rng(3).uniform(0, 2 * np.pi, 27)
    x = 0.02 * sum(np.cos(2 * np.pi * k * f0 * t + ph[k]) for k in range(1, 27))
    slots = measure.bits_for(50, BITS_V2, 1)
    e = PitchPhaseEmbedder()
    y = e.embed(x, slots)
    refs, data = harmonics_v2(f0)
    assert sum(e.marked()) > 40
    for j in np.flatnonzero(e.marked())[1:-1]:
        mid = slice(j * SLOT + 192, j * SLOT + 320)
        z = np.array([np.sum(y[mid] * np.exp(-2j * np.pi * k * f0 * t[mid])) for k in range(27)])
        z /= np.abs(z) + 1e-9
        step = z[refs[1]] * np.conj(z[refs[0]])
        z *= np.conj(step) ** np.arange(27)
        for k, u in soft_v2(refs + data, z[refs + data], refs).items():
            i, q = bits_v2(k)
            assert u.real * (2 * slots[j].bits[i] - 1) > 0.3, (j, k)
            assert u.imag * (2 * slots[j].bits[q] - 1) > 0.3, (j, k)
    s = slice(4096, 4096 + 8192)
    for k in range(1, refs[0]):
        w = np.exp(-2j * np.pi * k * f0 * t[s])
        assert abs(np.sum(y[s] * w) / np.sum(x[s] * w) - 1) < 0.05, k


# 190 and not 200 Hz: there the wobble moves harmonic 3 across 600 Hz, and the two ends may disagree on it
@pytest.mark.parametrize("f0", [85.0, 125.0, 190.0, 270.0])
def test_v2_synthetic_loopback(f0):
    x = vowel(f0)
    slots = measure.bits_for(len(x) // SLOT, BITS_V2, 1)
    e = PitchPhaseEmbedder()
    y = e.embed(x, slots)
    data = harmonics_v2(f0)[1][:-1]                  # the last one comes and goes with the wobble
    wrong = total = 0
    for s, r, m in zip(slots, read(y, BITS_V2), e.marked()):
        s.validate(), r.validate()
        if m and r.n_bits:
            for i in (i for k in data for i in bits_v2(k)):
                total += 1
                wrong += r.llr[i] == 0 or (r.llr[i] > 0) != s.bits[i]
    assert total > 1.6 * len(data) * len(slots)
    assert wrong <= 0.02 * total


def test_v2_streams_and_mixes_with_unmarked_slots():
    x = np.concatenate([np.zeros(3000), vowel(120.0, 1.0), vowel(230.0, 1.0)])
    slots = {s.slot_idx: s for s in measure.bits_for(len(x) // SLOT + 1, BITS_V2, 1)
             if s.slot_idx % 7}
    whole = PitchPhaseEmbedder().embed(x, list(slots.values()))
    st = StreamingEmbedder(slots.get)
    y = np.concatenate([st.push(x[i:i + 160]) for i in range(0, len(x), 160)] + [st.flush()])
    assert len(y) == len(x) and np.max(np.abs(y - whole)) < 1e-6


def test_treble_lift():
    x = np.random.default_rng(0).standard_normal(4000)
    whole = TrebleLift().push(x)
    lift = TrebleLift()
    assert np.allclose(np.concatenate([lift.push(x[i:i + 7]) for i in range(0, 4000, 7)]), whole)
    g = gain_db(np.array([300.0, 550.0, 2600.0]))
    assert g[2] - g[0] > 9 and abs(g[1] + 3) < 0.5
    t = np.arange(4000) / 16000
    tone = np.sin(2 * np.pi * 2600.0 * t)
    assert abs(20 * np.log10(np.std(TrebleLift().push(tone)[100:]) / np.std(tone)) - g[2]) < 0.1
