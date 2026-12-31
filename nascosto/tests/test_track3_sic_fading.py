"""Track 3 unit tests: finding the hiss and following its channel through fading (fading.py), and
Pass-2 voice-harmonic SIC in C5.

SPDX-License-Identifier: MIT
"""
from __future__ import annotations

import numpy as np

from nascosto.c3_wm_tx import hiss_reader as HR
from nascosto.c3_wm_tx.hiss import PERIOD
from nascosto.c5_wm_rx import WmReceiver, bench as B, fading
from nascosto.c5_wm_rx.hissrx import (
    HissReader,
    has_hiss_lock,
    reconstruct_pilots,
    subtract_pilots,
    subtract_voice_harmonics,
)
from nascosto.contracts import ChannelConfig, HISS_LLR_PER_NAT


def _align_mi_bps(q: np.ndarray, bits: np.ndarray, p0: int, sec: float) -> float:
    sh = p0 if p0 < PERIOD // 2 else p0 - PERIOD
    if sh >= 0:
        m = min(len(q), len(bits) - sh)
        return HR.at_its_word(q[:m].ravel(), bits[sh:sh + m].ravel()) / sec
    k = -sh
    m = min(len(q) - k, len(bits))
    return HR.at_its_word(q[k:k + m].ravel(), bits[:m].ravel()) / sec


def _marked_clip(cid: str = "female_libri198"):
    x = B.load_clip(cid)
    tx_h = HR.random_slots(len(x) // 512, 1)
    y, _ = B.mark_v2(x, 1, hiss=tx_h)
    return y, np.array([s.bits for s in tx_h], dtype=int), len(x) / 16000.0


def _heard(y, profile: str, snr_db: float) -> np.ndarray:
    return B.channel(y, ChannelConfig(snr_db=snr_db, cfo_hz=20.0, filter_preset="ssb_crystal8", fading_profile=profile, seed=7))[0]


def _q(L: np.ndarray) -> np.ndarray:
    return np.clip(np.round(L * HISS_LLR_PER_NAT), -127, 127).astype(int)


def test_channel_fit_beats_smoothing_in_fading_and_keeps_up_without():
    """Blind, the fitted channel reads more than C3's reader, which is told where the slots start and how loud the static is,
    and smooths the carrier phase over fixed stretches."""
    y, bits, sec = _marked_clip()
    for profile, snr, more in (("watterson_good", 3.0, 8.0), ("none", 0.0, 0.0)):
        z = _heard(y, profile, snr)
        L, _, info = HissReader().read(z, df_hint=20.0)
        told, _ = HR.read(z, info["sigma"], fading=profile != "none")
        assert has_hiss_lock(info) and info["u"].shape == (len(L), 75)
        mine = _align_mi_bps(_q(L), bits, info["pattern_row"], sec)
        theirs = _align_mi_bps(_q(told), bits, 0, sec)
        assert mine > theirs + more, (profile, mine, theirs)
        again, _, _ = HissReader().read_locked(z, info)
        assert np.allclose(again, L, atol=0.2)
        # the known tones as fitted can be taken off the audio
        rest = subtract_pilots(z, info)
        assert rest.shape == z.shape and 0 < float(np.std(reconstruct_pilots(len(z), info))) < float(np.std(z))


def test_finds_the_hiss_when_the_take_starts_in_a_fade():
    """The first 6 s hold next to nothing; the search has to look further."""
    y, _, _ = _marked_clip()
    z = np.asarray(_heard(y, "none", 0.0), float)
    k = 16000 * 6
    noise = np.random.default_rng(3).standard_normal(k) * np.std(z[-4000:])
    z[:k] = 0.1 * z[:k] + noise
    _, start, info = HissReader().read(z)
    assert has_hiss_lock(info) and abs(info["df"] - 20.0) < 1.0
    place = (start - 512 * info["pattern_row"]) % (512 * PERIOD)
    assert min(place, 512 * PERIOD - place) <= 64


def test_channel_fit_finds_the_channel_and_says_how_sure_it_is():
    rng = np.random.default_rng(4)
    n = 560                                                         # longer than one window
    t, f = np.arange(n) * fading.SLOT_S, fading.HZ
    true = 0.4 * np.exp(2j * np.pi * 0.05 * t)[:, None] + 0.3 * np.exp(2j * np.pi * (0.4e-3 * f[None] - 0.08 * t[:, None]))
    known = rng.random(true.shape) < 0.2
    weight = np.where(known, 0.5, 0.0)
    noise = (rng.standard_normal(true.shape) + 1j * rng.standard_normal(true.shape)) / np.sqrt(2)
    matched = weight * true + np.sqrt(weight) * noise
    ch = fading.fit(matched, weight)
    off = np.abs(ch.gain - true) ** 2
    assert off.mean() < 0.04 * (np.abs(true) ** 2).mean()
    assert 0.5 < off.mean() / ch.unsure.mean() < 2.0
    assert ch.evidence > 100
    # noise alone: no evidence, and a channel of nothing
    none = fading.fit(np.sqrt(weight) * noise, weight)
    assert none.evidence < 8 and np.abs(none.gain).mean() < 0.1
    # a cell doesn't help to read itself
    alone = ch.without_own(matched, weight)
    k = np.unravel_index(np.flatnonzero(known)[:1], known.shape)
    assert alone.unsure[k] > ch.unsure[k]


def test_voice_harmonic_sic_improves_strong_voice_clips():
    """Pass-2 voice-harmonic SIC in demodulate_both() improves hiss MI on a strong-voice clip (libri_3081_f) at 0 dB, and
    costs nothing where the first pass has already weighed the voice down (libri_6313_f: 25 bit/s was the most any reader got)."""
    for cid, seed, more, least in (("libri_6313_f", 12, -0.5, 27.0), ("libri_3081_f", 10, 5.0, 60.0)):
        x = B.load_clip(cid)
        sec = len(x) / 16000.0
        tx_h = HR.random_slots(len(x) // 512, 1)
        bits = np.array([s.bits for s in tx_h], dtype=int)
        y, _ = B.mark_v2(x, 1, hiss=tx_h)
        ych, _ = B.channel(
            y,
            ChannelConfig(
                snr_db=0.0,
                cfo_hz=20.0,
                filter_preset="ssb_crystal8",
                fading_profile="none",
                seed=seed,
            ),
        )
        rx = WmReceiver()
        # Run Pass-1 + coupled Mode H without SIC first, then verify SIC Pass-2 improves MI
        h1, m1, c1 = rx.demodulate_both(ych, df_hint=20.0, sic=False)
        info1 = dict(rx.last_hiss)
        assert has_hiss_lock(info1)
        assert not info1.get("sic_applied", False)

        # Apply SIC directly via subtract_voice_harmonics + read_locked (same path as sic=True)
        y_clean = subtract_voice_harmonics(ych, info1, rx.last["track"])
        L2, _, info2 = HissReader(rx.ph).read_locked(y_clean, info1)
        q1 = np.array([s.llr for s in h1])
        q2 = np.clip(np.round(L2 * HISS_LLR_PER_NAT), -127, 127).astype(int)

        mi1 = _align_mi_bps(q1, bits, info1["pattern_row"], sec)
        mi2 = _align_mi_bps(q2, bits, info2["pattern_row"], sec)
        assert mi2 > mi1 + more and mi2 > least, (cid, mi1, mi2)

    # Also verify full demodulate_both(..., sic=True) end-to-end flag and output shapes on a short clip
    x_short = B.load_clip("libri_3081_f")[:16000 * 5]
    tx_s = HR.random_slots(len(x_short) // 512, 2)
    y_s, _ = B.mark_v2(x_short, 2, hiss=tx_s)
    ych_s, _ = B.channel(
        y_s,
        ChannelConfig(snr_db=3.0, cfo_hz=20.0, filter_preset="ssb_crystal8", fading_profile="none", seed=5),
    )
    rx_s = WmReceiver()
    h_s, m_s, c_s = rx_s.demodulate_both(ych_s, df_hint=20.0, sic=True)
    assert rx_s.last_hiss.get("sic_applied") is True
    assert len(h_s) > 0 and len(m_s) > 0 and len(c_s) > 0


def test_sic_safe_on_unmarked_unvoiced_and_short_audio():
    """subtract_voice_harmonics and demodulate_both(sic=True) safely handle unmarked, unvoiced,
    and very short signals."""
    rng = np.random.default_rng(77)
    noise = 0.05 * rng.standard_normal(16000 * 3)
    # No lock -> no-op
    assert subtract_voice_harmonics(noise, {"evidence": 1.1, "trust": 0.01}, None) is noise
    assert subtract_voice_harmonics(noise[:100], {"evidence": 90.0, "trust": 0.9, "df": 0.0, "start": 0}, None).shape == (100,)

    # Unvoiced noise through demodulate_both(sic=True) must not crash
    rx = WmReceiver()
    h_s, m_s, c_s = rx.demodulate_both(noise, df_hint=0.0, sic=True)
    assert isinstance(h_s, list) and isinstance(m_s, list) and isinstance(c_s, list)
    assert not rx.last_hiss.get("sic_applied", False)
