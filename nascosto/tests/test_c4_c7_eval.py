"""Unit gates for C4 (HF SSB channel simulator) and C7 (evaluation suite). SPDX-License-Identifier: MIT

C4 gate (SPEC.md section 4): SNR within +-0.2 dB, CFO within +-0.1 Hz, 100% deterministic per seed.
"""
from __future__ import annotations

import numpy as np
import pytest

from nascosto.c4_channel import (
    FADING_PROFILES,
    FILTER_PRESETS,
    WATTERSON_PROFILES,
    HfSsbChannel,
    analytic,
    band_power,
    get_filter,
)
from nascosto.c4_channel.fading import apply_watterson, gaussian_tap
from nascosto.contracts import ChannelConfig, ChannelSim

SR = 16000


def _tone(f_hz: float, dur_s: float = 4.0, amp: float = 0.3) -> np.ndarray:
    t = np.arange(int(dur_s * SR)) / SR
    return (amp * np.sin(2 * np.pi * f_hz * t)).astype(np.float32)


def _est_offset(y: np.ndarray, f_hz: float) -> float:
    """Frequency offset of a tone at f_hz, from the phase slope of its analytic signal."""
    t = np.arange(len(y)) / SR
    cut = slice(SR // 2, len(y) - SR // 2)
    z = analytic(np.asarray(y, float))[cut] * np.exp(-2j * np.pi * f_hz * t[cut])
    return float(np.polyfit(t[cut], np.unwrap(np.angle(z)), 1)[0] / (2 * np.pi))


# ---------------------------------------------------------------- C4

def test_c4_implements_protocol_and_keeps_shape(synthetic_vowel_pcm):
    ch = HfSsbChannel()
    assert isinstance(ch, ChannelSim)
    for flt in FILTER_PRESETS:
        for fad in FADING_PROFILES:
            cfg = ChannelConfig(snr_db=6.0, cfo_hz=-30.0, filter_preset=flt, fading_profile=fad,
                                agc_clip_db=6.0, seed=1)
            y = ch.apply(synthetic_vowel_pcm, cfg)
            assert y.dtype == np.float32
            assert y.shape == synthetic_vowel_pcm.shape
            assert np.isfinite(y).all()


def test_c4_clean_default_is_identity(synthetic_vowel_pcm):
    y = HfSsbChannel().apply(synthetic_vowel_pcm, ChannelConfig())
    assert np.array_equal(y, synthetic_vowel_pcm)


@pytest.mark.parametrize("flt", FILTER_PRESETS)
@pytest.mark.parametrize("snr_db", [-6.0, 0.0, 3.0, 20.0])
@pytest.mark.parametrize("snr_ref", ["mean", "active"])
def test_c4_snr_calibrated_in_2k4_band(synthetic_vowel_pcm, flt, snr_db, snr_ref):
    ch = HfSsbChannel(snr_ref=snr_ref)
    cfg = ChannelConfig(snr_db=snr_db, filter_preset=flt, seed=7)
    parts = ch.apply_parts(synthetic_vowel_pcm, cfg)
    s = parts["info"]["signal_band_power"]
    n = band_power(parts["noise"], SR)
    assert abs(10 * np.log10(s / n) - snr_db) <= 0.2
    # After the RX filter both parts see the same passband, so the in-band ratio holds there too.
    s_rx = band_power(parts["rx_signal"], SR)
    n_rx = band_power(parts["rx_noise"], SR)
    if snr_ref == "mean":
        assert abs(10 * np.log10(s_rx / n_rx) - snr_db) <= 0.5


def test_c4_snr_on_speech_and_fading(synthetic_vowel_pcm):
    x = np.tile(synthetic_vowel_pcm, 3)
    ch = HfSsbChannel()
    for fad in FADING_PROFILES:
        parts = ch.apply_parts(x, ChannelConfig(snr_db=0.0, cfo_hz=40.0,
                                                filter_preset="ssb_crystal8",
                                                fading_profile=fad, seed=3))
        n = band_power(parts["noise"], SR)
        assert abs(10 * np.log10(parts["info"]["signal_band_power"] / n)) <= 0.2


@pytest.mark.parametrize("cfo", [-80.0, -50.0, -12.34, 0.05, 1.0, 50.0, 80.0])
@pytest.mark.parametrize("flt", FILTER_PRESETS)
def test_c4_cfo_exact(cfo, flt):
    y = HfSsbChannel().apply(_tone(1000.0), ChannelConfig(cfo_hz=cfo, filter_preset=flt, seed=5))
    assert abs(_est_offset(y, 1000.0) - cfo) <= 0.1


def test_c4_cfo_moves_every_harmonic_by_the_same_hz(synthetic_vowel_pcm):
    """SSB tuning error shifts all partials by +df (inharmonic), it does not scale them."""
    y = HfSsbChannel().apply(synthetic_vowel_pcm, ChannelConfig(cfo_hz=50.0, seed=2))
    spec = np.abs(np.fft.rfft(y * np.hanning(len(y))))
    f = np.fft.rfftfreq(len(y), 1 / SR)
    for k in (3, 5, 9, 15):
        lo = (f > k * 140 + 25) & (f < k * 140 + 75)
        assert abs(f[lo][np.argmax(spec[lo])] - (k * 140 + 50.0)) <= 1.0


def test_c4_deterministic_per_seed(synthetic_vowel_pcm):
    ch = HfSsbChannel()
    cfg = ChannelConfig(snr_db=3.0, cfo_hz=-47.5, filter_preset="ssb_crystal8",
                        fading_profile="watterson_mod", agc_clip_db=3.0, seed=1234)
    a = ch.apply(synthetic_vowel_pcm, cfg)
    b = HfSsbChannel().apply(synthetic_vowel_pcm, cfg)
    assert np.array_equal(a, b)
    c = ch.apply(synthetic_vowel_pcm, ChannelConfig(**{**cfg.__dict__, "seed": 1235}))
    assert not np.array_equal(a, c)


def test_c4_filters_pass_300_2700_and_reject_outside():
    f_in = np.array([300.0, 500.0, 1500.0, 2600.0, 2700.0])
    for name in ("ssb_dsp", "ssb_crystal8"):
        flt = get_filter(name, SR)
        mag = 20 * np.log10(np.abs(flt.response(f_in)))
        assert (mag > -1.3).all(), (name, mag)
        mag_out = 20 * np.log10(np.abs(flt.response(np.array([0.0, 3000.0]))))
        assert (mag_out < -30.0).all(), (name, mag_out)


def test_c4_filter_group_delay_shapes():
    f = np.linspace(500.0, 2600.0, 64)
    dsp = get_filter("ssb_dsp", SR).group_delay_s(f) * SR
    assert np.ptp(dsp) < 1e-6                      # linear phase: flat group delay
    xtal = get_filter("ssb_crystal8", SR)
    gd = xtal.group_delay_s(f) * SR
    assert np.ptp(gd) > 5.0                        # crystal: real phase bend in the band
    edge = xtal.group_delay_s(np.array([300.0, 2700.0])) * SR
    assert (edge > gd.max()).all()                 # peaking at the band edges


def test_c4_bulk_delay_removed_keeps_alignment(synthetic_vowel_pcm):
    x = synthetic_vowel_pcm.astype(float)
    # The crystal's group delay peaks at the band edges, so the vowel's strong low harmonics
    # pull its correlation peak a few samples off the 500-2600 Hz mean the channel removes.
    for name, tol in (("ssb_dsp", 0), ("ssb_crystal8", 6)):
        y = HfSsbChannel().apply(x, ChannelConfig(filter_preset=name)).astype(float)
        xc = np.correlate(y[2000:-2000], x[2000 - 40:-2000 + 40], mode="valid")
        lag = int(np.argmax(xc)) - 40
        assert abs(lag) <= tol, (name, lag)


def test_c4_watterson_paths_and_delay():
    rng = np.random.default_rng(0)
    for name, prof in WATTERSON_PROFILES.items():
        n = SR // 4
        imp = np.zeros(n, complex)
        imp[100] = 1.0
        y, g = apply_watterson(imp, SR, prof, rng)
        d = int(round(prof.delay_s * SR))
        assert abs(y[100] - g[0, 100]) < 1e-6
        assert abs(y[100 + d] - g[1, 100 + d]) < 1e-6
        others = np.delete(np.abs(y), [100, 100 + d])
        assert others.max() < 1e-6, name


@pytest.mark.parametrize("name", list(WATTERSON_PROFILES))
def test_c4_watterson_doppler_spread_and_power(name):
    prof = WATTERSON_PROFILES[name]
    fs = 50
    rng = np.random.default_rng(11)
    # Long draw at a low rate: unit mean power and a Gaussian spectrum with 2*sigma = spread.
    n = int(fs * 40.0 / prof.spread_hz * 20)
    g = gaussian_tap(n, fs, prof.spread_hz, rng)
    assert abs(np.mean(np.abs(g) ** 2) - 1.0) < 0.15
    p = np.abs(np.fft.fft(g * np.hanning(n))) ** 2
    f = np.fft.fftfreq(n, 1 / fs)
    sigma = np.sqrt(np.sum(f ** 2 * p) / np.sum(p))
    assert abs(2 * sigma / prof.spread_hz - 1.0) < 0.1


def test_c4_agc_limits_peaks(synthetic_vowel_pcm):
    x = synthetic_vowel_pcm * 5.0
    y = HfSsbChannel().apply(x, ChannelConfig(snr_db=10.0, agc_clip_db=3.0, seed=1))
    lim = 0.1 * 10 ** (3.0 / 20)
    assert np.max(np.abs(y)) <= lim + 1e-6
    rms = np.sqrt(np.mean(y[SR // 4:].astype(float) ** 2))
    assert 0.05 < rms < 0.15


def test_c4_rejects_unknown_presets(synthetic_vowel_pcm):
    ch = HfSsbChannel()
    with pytest.raises(ValueError):
        ch.apply(synthetic_vowel_pcm, ChannelConfig(filter_preset="nope"))
    with pytest.raises(ValueError):
        ch.apply(synthetic_vowel_pcm, ChannelConfig(fading_profile="nope"))


# ---------------------------------------------------------------- C7

import json  # noqa: E402
import os  # noqa: E402

from nascosto.c7_eval import (  # noqa: E402
    GATE_NAMES,
    Pipeline,
    SpeechQualityEvaluator,
    SweepSpec,
    assert_gates,
    check_gates,
    dumps_report,
    run,
)
from nascosto.c7_eval import metrics as M  # noqa: E402
from nascosto.contracts import (  # noqa: E402
    AnalogCue,
    DecodedBlock,
    PhonemeEvent,
    QualityEvaluator,
    WmSlotRx,
    WmSlotTx,
)


def _speechlike(dur_s: float = 3.0, f0: float = 130.0, seed: int = 0) -> np.ndarray:
    """Harmonic 'syllables' at 4 Hz with silences: something STOI and PESQ can score."""
    rng = np.random.default_rng(seed)
    t = np.arange(int(dur_s * SR)) / SR
    pitch = f0 * (1 + 0.08 * np.sin(2 * np.pi * 0.7 * t))
    ph = 2 * np.pi * np.cumsum(pitch) / SR
    y = sum((1.0 / k) * np.sin(k * ph + rng.uniform(0, 6.28)) for k in range(1, 25))
    env = np.clip(np.sin(2 * np.pi * 2.0 * t), 0, None) ** 1.5
    y = y * env * (1 + 0.5 * np.sin(2 * np.pi * 5 * t))
    return (0.25 * y / np.max(np.abs(y))).astype(np.float32)


def test_c7_edit_distance_wer_per():
    assert M.edit_distance("kitten", "sitting") == 3
    assert M.wer("The cat, sat.", "the cat sat") == 0.0
    assert M.wer("a b c d", "a x c") == 0.5
    assert M.wer("", "") == 0.0
    ev = [PhonemeEvent(i, 10 * j, 10) for j, i in enumerate([0, 5, 6, 7, 1])]
    hyp = [PhonemeEvent(i, 10 * j, 10) for j, i in enumerate([5, 9, 7])]
    assert M.per(ev, hyp) == pytest.approx(1 / 3)


def test_c7_slot_ber_and_bler():
    tx = [WmSlotTx(0, True, 4, (1, 0, 1, 1)), WmSlotTx(1, False, 0, ()),
          WmSlotTx(2, True, 4, (0, 0, 1, 0))]
    rx = [WmSlotRx(0, 255, 4, (50, -20, -3, 0), 140.0, 50.0, 3.0),
          WmSlotRx(2, 255, 2, (-9, 9), 140.0, 50.5, 3.0)]
    b = M.slot_ber(tx, rx)
    assert b["bits_sent"] == 8
    assert b["bits_decided"] == 5
    assert b["bit_errors"] == 2          # slot 0 bit 2, slot 2 bit 1
    assert b["ber"] == pytest.approx(0.4)
    assert b["erasure_rate"] == pytest.approx(3 / 8)
    blocks = [DecodedBlock(0, 0, 3, b"\x01", True, 200), DecodedBlock(1, 3, 6, b"\x07", True, 200),
              DecodedBlock(2, 6, 9, b"\x03", False, 10)]
    assert M.block_error_rate(blocks, 4) == pytest.approx(0.5)
    assert M.block_error_rate(blocks, 4, [b"\x01", b"\x02", b"\x03", b"\x04"]) == pytest.approx(0.75)
    assert M.block_error_rate([], 0) is None


def test_c7_snr_threshold_crossing():
    snrs = [-6, -3, 0, 3, 6]
    r = M.snr_at_threshold(snrs, [0.9, 0.6, 0.3, 0.1, 0.05], 0.15, higher_is_better=False)
    assert r == {"snr_db": pytest.approx(2.25), "bound": "exact"}
    assert M.snr_at_threshold(snrs, [0.1] * 5, 0.15, False)["bound"] == "below_grid"
    assert M.snr_at_threshold(snrs, [0.5] * 5, 0.15, False)["bound"] == "above_grid"
    s = M.snr_at_threshold(snrs, [0.3, 0.5, 0.65, 0.8, 0.9], 0.70, higher_is_better=True)
    assert s["snr_db"] == pytest.approx(1.0) and s["bound"] == "exact"
    # a dip above the threshold region doesn't fool it: the lowest connected region counts
    d = M.snr_at_threshold(snrs, [0.1, 0.5, 0.1, 0.1, 0.1], 0.15, False)
    assert d["snr_db"] == pytest.approx(-3 + 0.35 / 0.4 * 3)


def test_c7_pitch_and_gpe():
    t = np.arange(SR) / SR
    y = np.sin(2 * np.pi * 150 * t) + 0.5 * np.sin(2 * np.pi * 300 * t)
    f0, v = M.yin_f0(y, SR)
    assert v.mean() > 0.9
    assert np.median(f0[v]) == pytest.approx(150.0, abs=0.5)
    est = f0.copy()
    est[:10] *= 2.0                    # octave errors in 10 frames
    assert M.gross_pitch_error(f0, est) == pytest.approx(v[:10].sum() / v.sum(), abs=1e-9)
    mask = M.slot_voicing(v, 512, n_slots=len(y) // 512)
    assert len(mask) == 31 and all(mask[1:-1])


def test_c7_papr_and_alignment():
    tone = _tone(800.0, 1.0, 0.5).astype(float)
    assert M.papr_db(tone) < 1.0          # SSB envelope is flat (bar the block-edge ripple)
    assert M.papr_db(tone, envelope=False) == pytest.approx(3.01, abs=0.05)
    x = _speechlike()
    shifted = HfSsbChannel().apply(np.concatenate([np.zeros(37, np.float32), x]),
                                   ChannelConfig(cfo_hz=60.0, seed=1))
    _, _, lag = M.align(x, shifted, 400, SR)
    assert abs(lag - 37) <= 4             # envelope alignment: a few samples, plenty for STOI


def test_c7_stoi_pesq_sanity():
    pytest.importorskip("pystoi")
    pytest.importorskip("pesq")
    x = _speechlike()
    assert M.stoi(x, x, SR) == pytest.approx(1.0, abs=1e-6)
    assert M.pesq_score(x, x, SR) > 4.4
    ch = HfSsbChannel()
    s_hi = M.stoi(x, ch.apply(x, ChannelConfig(snr_db=12.0, seed=1)), SR)
    s_lo = M.stoi(x, ch.apply(x, ChannelConfig(snr_db=-6.0, seed=1)), SR)
    assert s_lo < s_hi < 1.0


class _FakeAsr:
    """Transcribes by similarity to a fixed clean signal: every 0.1 of lost correlation costs a word."""
    name = "fake"

    def __init__(self, ref):
        self.ref = np.asarray(ref, float)

    def transcribe(self, pcm16k):
        y = np.asarray(pcm16k, float)[:len(self.ref)]
        c = float(np.corrcoef(self.ref[:len(y)], y)[0, 1]) if np.std(y) > 0 else 0.0
        words = "one two three four five six seven eight nine ten".split()
        bad = int(np.clip(round((1 - c) * 10), 0, 10))
        return " ".join(words[:10 - bad] + ["x"] * bad)


def test_c7_evaluator_protocol_and_fields():
    pytest.importorskip("pystoi")
    pytest.importorskip("pesq")
    x = _speechlike()
    ev = SpeechQualityEvaluator(asr=_FakeAsr(x))
    assert isinstance(ev, QualityEvaluator)
    cfg = ChannelConfig(snr_db=0.0, cfo_hz=50.0, seed=2)
    raw = HfSsbChannel().apply(x, cfg)
    marked = x * 0.999
    cues = [AnalogCue(i, 130.0 if i % 2 else 0.0, 49.0, 0.9 if i % 2 else 0.1, 50.0, 0.0,
                      (0.0,) * 20, (0.0,) * 20) for i in range(len(x) // 160)]
    m = ev.evaluate("synth", x, raw, marked, x, cfg, SR, cues=cues,
                    ref_events=[PhonemeEvent(5, 0, 50)], tx_events=[PhonemeEvent(6, 0, 50)])
    assert m.clip_id == "synth" and m.channel == cfg
    assert m.stoi_boosted == pytest.approx(1.0, abs=1e-6)
    assert m.stoi_raw < m.stoi_marked
    assert m.wer_boosted == 0.0 and m.wer_raw > 0.0
    assert m.extra["delta_stoi"] < 0.01 and m.extra["delta_pesq"] < 0.1
    assert m.extra["delta_wer"] == 0.0
    assert m.papr_delta_db == pytest.approx(0.0, abs=1e-6)
    assert m.cfo_err_hz == pytest.approx(1.0)
    assert m.per_tx == 1.0
    assert m.pitch_gpe is not None and m.pitch_gpe < 0.5
    json.dumps(m.to_dict(), default=float)


def _report_stub(points, conds, gains=None, far=None):
    return {"points": points, "conditions": conds, "snr_gain": gains or {}, "far": far or {}}


def _pt(cond, snr, cfo, flt="ssb_crystal8", fad="none", **metrics):
    extra = metrics.pop("extra", {})
    return {"condition": cond, "channel": {"snr_db": snr, "cfo_hz": cfo, "filter_preset": flt,
                                           "fading_profile": fad},
            "metrics": {**metrics, "extra": extra}}


def test_c7_gates_pass_fail_skip():
    empty = check_gates(_report_stub([], {}))
    assert set(empty) == set(GATE_NAMES)
    assert all(g["status"] == "skipped" for g in empty.values())

    m1 = [_pt("c", 100.0, 0.0, stoi_marked=0.99, papr_delta_db=0.2,
              extra={"delta_stoi": 0.01, "delta_pesq": 0.1, "delta_wer": 0.0})]
    assert check_gates(_report_stub(m1, {}))["M1"]["status"] == "pass"
    m1[0]["metrics"]["papr_delta_db"] = 0.9
    g = check_gates(_report_stub(m1, {}))["M1"]
    assert g["status"] == "fail" and "delta_papr_db" in g["notes"][0]

    m2 = [_pt("x", 0.0, 50.0, cfo_err_hz=1.0, post_fec_bler=0.05),
          _pt("y", 0.0, -50.0, cfo_err_hz=1.2, post_fec_bler=0.08)]
    far = {"false_accepts": 0, "trials": 20000, "rate": 0.0}
    assert check_gates(_report_stub(m2, {}, far=far))["M2"]["status"] == "pass"
    assert check_gates(_report_stub(m2, {}))["M2"]["status"] == "skipped"

    conds = {"a": {"filter_preset": "ssb_crystal8", "fading_profile": "none", "cfo_hz": 50.0},
             "f": {"filter_preset": "ssb_crystal8", "fading_profile": "watterson_good",
                   "cfo_hz": 50.0}}
    pts = [_pt("a", 0.0, 50.0, stoi_boosted=0.75), _pt("f", 3.0, 50.0, fad="watterson_good",
                                                       wer_boosted=0.12)]
    gains = {"a": {"wer15": {"gain_db": 4.5}}}
    rep = _report_stub(pts, conds, gains)
    res = check_gates(rep)
    assert res["M3"]["status"] == "pass" and res["M4"]["status"] == "pass"
    gains["a"]["wer15"]["gain_db"] = 3.5
    res = check_gates(rep)
    assert res["M3"]["status"] == "fail" and res["M4"]["status"] == "pass"
    rep["gates"] = res
    with pytest.raises(AssertionError, match="M3 fail"):
        assert_gates(rep, ["M3", "M4"])
    assert_gates(rep, ["M4"])
    with pytest.raises(AssertionError):
        assert_gates(rep, ["M1"])
    assert_gates(rep, ["M1", "M4"], allow_skipped=True)


# Fake C1/C2/C3/C5/C6 that exercise the runner's glue through the frozen protocols.

PILOT_HZ = 6000.0


class _Frontend:
    def extract(self, pcm, sr=16000):
        return [PhonemeEvent(10 + i % 40, 100 * i, 90) for i in range(len(pcm) // 1600)]

    def pack(self, events):
        return bytes(e.ph_id for e in events)

    def unpack(self, payload):
        return [PhonemeEvent(b, 100 * i, 90) for i, b in enumerate(payload) if b < 64]


class _Fec:
    """One payload byte + 4-bit XOR check per block = 12 bits = three 4-bit voiced slots."""

    def encode_slots(self, payload, voiced_mask, bits_per_slot=4):
        bits = []
        for byte in payload:
            nib = [(byte >> 4) & 15, byte & 15]
            for v in nib + [nib[0] ^ nib[1]]:
                bits += [(v >> k) & 1 for k in (3, 2, 1, 0)]
        out = []
        pos = 0
        for i, v in enumerate(voiced_mask):
            if v and pos < len(bits):
                out.append(WmSlotTx(i, True, 4, tuple(bits[pos:pos + 4])))
                pos += 4
            else:
                out.append(WmSlotTx(i, False, 0, ()))
        return out

    def decode_slots(self, slots):
        llrs = [x for s in slots for x in s.llr]
        blocks = []
        for b in range(len(llrs) // 12):
            seg = llrs[12 * b:12 * b + 12]
            bits = [int(x > 0) for x in seg]
            nib = [int("".join(map(str, bits[k:k + 4])), 2) for k in (0, 4, 8)]
            ok = all(x != 0 for x in seg) and nib[2] == nib[0] ^ nib[1]
            blocks.append(DecodedBlock(b, 3 * b, 3 * b + 3, bytes([nib[0] << 4 | nib[1]]), ok, 200))
        return blocks


class _Embedder:
    def embed(self, pcm, slots, sr=16000):
        t = np.arange(len(pcm)) / sr
        return (pcm + 0.02 * np.sin(2 * np.pi * PILOT_HZ * t)).astype(np.float32)


class _Demod:
    """Sees the pilot -> returns the transmitted bits (sign errors grow as SNR drops)."""

    def __init__(self, fec_slots):
        self.fec_slots = fec_slots

    def demodulate(self, pcm_rx, sr=16000, bits_per_slot=4):
        spec = np.abs(np.fft.rfft(pcm_rx))
        f = np.fft.rfftfreq(len(pcm_rx), 1 / sr)
        near = (f > PILOT_HZ - 150) & (f < PILOT_HZ + 150)      # the pilot moves with the CFO
        marked = spec[near].max() > 8 * np.median(spec[(f > 5000) & (f < 7000)])
        rng = np.random.default_rng(len(pcm_rx))
        slots = []
        for s in self.fec_slots():
            if s.n_bits == 0:
                slots.append(WmSlotRx(s.slot_idx, 0, 0, (), 0.0, 0.0, 0.0))
                continue
            if marked:
                llr = tuple(60 if b else -60 for b in s.bits)
            else:
                llr = tuple(int(v) for v in rng.choice([-60, 60], 4))
            slots.append(WmSlotRx(s.slot_idx, 230, 4, llr, 130.0, 50.4, 0.0))
        cues = [AnalogCue(i, 130.0, 50.4, 0.9, 50.0, 0.0, (0.0,) * 20, (0.0,) * 20)
                for i in range(len(pcm_rx) // 160)]
        return slots, cues


class _Synth:
    def __init__(self, clean):
        self.clean = clean

    def reconstruct(self, events, cues, pcm_rx, sr=16000, block_ok_mask=None):
        assert len(events) > 0 and block_ok_mask is not None
        c = self.clean[:len(pcm_rx)]
        return (0.95 * c + 0.05 * np.asarray(pcm_rx)).astype(np.float32)


def _fake_pipeline(clean):
    fec = _Fec()
    holder = {}
    orig = fec.encode_slots

    def enc(payload, mask, bps=4):
        holder["slots"] = orig(payload, mask, bps)
        return holder["slots"]

    fec.encode_slots = enc
    return Pipeline(frontend=_Frontend(), fec=fec, embedder=_Embedder(),
                    demod=_Demod(lambda: holder["slots"]), synth=_Synth(clean))


def test_c7_runner_end_to_end_with_fake_components(tmp_path):
    pytest.importorskip("pystoi")
    pytest.importorskip("pesq")
    pytest.importorskip("soundfile")
    x = _speechlike(3.0)
    spec = SweepSpec(name="fake", snrs=(-6.0, 0.0, 6.0, 100.0), cfos=(50.0,), filters=("none",),
                     listen_snrs=(0.0,))
    out = str(tmp_path / "rep")
    rep = run(spec, _fake_pipeline(x), corpus=[("synth", x)], out_dir=out, listen_clips=1)
    assert rep["n_errors"] == 0, [p["errors"] for p in rep["points"]]
    assert len(rep["points"]) == 4
    cond = "none|none|cfo+50"
    cur = rep["curves"][cond]
    assert cur["snr_db"] == [-6.0, 0.0, 6.0, 100.0]
    assert all(b > r for b, r in zip(cur["stoi_boosted"][:3], cur["stoi_raw"][:3]))
    g = rep["snr_gain"][cond]["stoi70"]
    assert g["boosted"]["bound"] == "below_grid"
    p0 = [p for p in rep["points"] if p["channel"]["snr_db"] == 0.0][0]
    assert p0["metrics"]["raw_slot_ber"] == 0.0
    assert p0["metrics"]["post_fec_bler"] == 0.0
    assert p0["metrics"]["cfo_err_hz"] == pytest.approx(0.4)
    assert p0["legacy"]["stoi"] is not None
    assert rep["far"]["trials"] > 0 and rep["far"]["rate"] is not None
    assert rep["gates"]["M2"]["values"]["post_fec_bler"] is None   # no crystal point in this sweep
    files = rep["listening"][0]["files"]
    assert set(files) == {"original", "raw", "legacy_marked", "boosted"}
    for f in files.values():
        assert os.path.isfile(os.path.join(out, f))
    page = open(os.path.join(out, "index.html")).read()
    assert "<svg" in page and "Nascosto boosted" in page and "<audio" in page
    # deterministic: a second run writes the same bytes
    out2 = str(tmp_path / "rep2")
    rep2 = run(spec, _fake_pipeline(x), corpus=[("synth", x)], out_dir=out2, listen_clips=1)
    assert dumps_report(rep) == dumps_report(rep2)
    assert open(os.path.join(out, "report.json")).read() == open(os.path.join(out2, "report.json")).read()


def test_c7_runner_raw_baseline_only_reports_skips():
    pytest.importorskip("pystoi")
    x = _speechlike(2.0)
    rep = run(SweepSpec(name="raw", snrs=(0.0, 100.0)), corpus=[("synth", x)])
    assert rep["n_errors"] == 0
    assert rep["points"][0]["metrics"]["stoi_boosted"] is None
    assert {g["status"] for g in rep["gates"].values()} == {"skipped"}


def test_c7_cli_smoke_on_real_corpus(tmp_path):
    pytest.importorskip("pystoi")
    pytest.importorskip("soundfile")
    from nascosto.c7_eval.__main__ import main
    out = str(tmp_path / "smoke")
    assert main(["--sweep", "smoke", "--out", out, "--max-clips", "1", "--max-seconds", "2",
                 "-q", "--no-audio"]) == 0
    rep = json.load(open(os.path.join(out, "report.json")))
    assert rep["clips"] == ["female_libri198"]
    assert rep["sweep"]["max_seconds"] == 2.0


# ---------------------------------------------------------------- transcripts and synthesized set

from nascosto.c7_eval import clip_sets, load_corpus, load_texts, synth_oracle_events  # noqa: E402
from nascosto.c7_eval.runner import SYNTH_MANIFEST, TRANSCRIPTS  # noqa: E402


def test_c7_transcripts_cover_the_corpus(corpus_manifest):
    tr = json.load(open(TRANSCRIPTS))["clips"]
    ids = {c["id"] for c in corpus_manifest["clips"]}
    assert set(tr) == ids                        # one entry per clip, manifest untouched
    known = {k: v for k, v in tr.items() if v["text"]}
    assert len(known) == 7
    for k, v in known.items():
        assert v["full_text"].startswith(v["text"])
        assert (v["text"] + " " + v["text_after_cut"]).strip() == v["full_text"]
        assert v["text"] == v["text"].upper()
    texts = load_texts()
    assert texts["libri_777_m"].endswith("FOR A LAST STAB")
    assert "female_libri198" not in texts        # no public text in hand: ASR fallback


def test_c7_synth_set_files_and_oracle_events():
    pytest.importorskip("soundfile")
    import soundfile as sf
    man = json.load(open(SYNTH_MANIFEST))
    base = os.path.dirname(SYNTH_MANIFEST)
    assert len(man["clips"]) == 64
    voices = {c["voice"] for c in man["clips"]}
    assert voices == {"stts_sweet", "flite_kal16", "flite_slt", "espeak_en_us"}
    for c in man["clips"]:
        info = sf.info(os.path.join(base, c["path"]))
        assert info.samplerate == man["sample_rate_hz"] and 1.5 < info.duration < 10.0
        if c["voice"] == "stts_sweet":
            ev = synth_oracle_events(c["id"])
            assert ev and all(e.validate() is None for e in ev)
            assert ev[-1].start_ms + ev[-1].dur_ms <= info.duration * 1000 + 1
        else:
            assert synth_oracle_events(c["id"]) is None
    assert "Alpha Golf Seven Echo Whiskey" in man["clips"][0]["text"]   # NATO callsign
    sets = clip_sets()
    assert sets["libri_251_m"] == "human" and sets["synth_cq_flite_slt"] == "synth:flite_slt"
    pcm = load_corpus(corpus="synth", max_clips=1)
    assert len(pcm) == 1 and pcm[0][1].dtype == np.float32


def test_c7_synth_points_stay_out_of_gates():
    pytest.importorskip("pystoi")
    pytest.importorskip("soundfile")
    corpus = load_corpus(corpus="all", max_clips=1, max_seconds=2.0)
    asr_ref = corpus[0][1]
    rep = run(SweepSpec(name="mixed", snrs=(0.0, 100.0), corpus="all"), corpus=corpus,
              evaluator=SpeechQualityEvaluator(asr=_FakeAsr(asr_ref)))
    assert {p["set"] for p in rep["points"]} == {"human", "synth:stts_sweet"}
    assert set(rep["by_set"]) == {"synth", "synth:stts_sweet"}
    human = [p for p in rep["points"] if p["set"] == "human"]
    assert rep["curves"] and all(len(v) == 2 for k, v in next(iter(rep["curves"].values())).items())
    # the synthesized clip is scored against its own phrase text, not an ASR guess
    syn = [p for p in rep["points"] if p["set"] != "human"][0]
    assert syn["metrics"]["extra"]["ref_text_source"] == "given"
    assert syn["metrics"]["extra"]["ref_text"].startswith("CQ CQ CQ")
    assert human[0]["metrics"]["extra"]["ref_text_source"] == "asr_of_ref"   # female_libri198
