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
