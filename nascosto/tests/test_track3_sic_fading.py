"""Track 3 unit tests: sub-band fading carrier tracking (with LOO auto-selection) and
Pass-2 voice-harmonic SIC in C5.

SPDX-License-Identifier: MIT
"""
from __future__ import annotations

import numpy as np

from nascosto.c3_wm_tx import hiss_reader as HR
from nascosto.c3_wm_tx.hiss import PERIOD
from nascosto.c5_wm_rx import WmReceiver, bench as B
from nascosto.c5_wm_rx.hissrx import (
    HissParams,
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


def test_subband_fading_recovers_watterson_without_awgn_regression():
    """Sub-band fading tracking ("auto" and True) recovers MI on watterson_good without
    regressing steady AWGN (fading="none")."""
    x = B.load_clip("female_libri198")
    sec = len(x) / 16000.0
    tx_h = HR.random_slots(len(x) // 512, 1)
    bits = np.array([s.bits for s in tx_h], dtype=int)
    y, _ = B.mark_v2(x, 1, hiss=tx_h)

    # 1. Watterson Good (+3 dB, 20 Hz CFO, crystal8): auto/sub-band beats wideband substantially
    y_fad, _ = B.channel(
        y,
        ChannelConfig(
            snr_db=3.0,
            cfo_hz=20.0,
            filter_preset="ssb_crystal8",
            fading_profile="watterson_good",
            seed=7,
        ),
    )
    rd_wide = HissReader(HissParams(fading=False))
    L_wide, _, info_wide = rd_wide.read(y_fad, df_hint=20.0)
    # Reuse lock via read_locked so the test stays fast while testing exact same lock
    L_auto, _, info_auto = HissReader(HissParams(fading="auto")).read_locked(y_fad, info_wide)
    L_sub, _, info_sub = HissReader(HissParams(fading=True)).read_locked(y_fad, info_wide)

    q_wide = np.clip(np.round(L_wide * HISS_LLR_PER_NAT), -127, 127).astype(int)
    q_auto = np.clip(np.round(L_auto * HISS_LLR_PER_NAT), -127, 127).astype(int)
    q_sub = np.clip(np.round(L_sub * HISS_LLR_PER_NAT), -127, 127).astype(int)

    mi_wide = _align_mi_bps(q_wide, bits, info_wide["pattern_row"], sec)
    mi_auto = _align_mi_bps(q_auto, bits, info_auto["pattern_row"], sec)
    mi_sub = _align_mi_bps(q_sub, bits, info_sub["pattern_row"], sec)

    assert info_wide["fading_active"] is False
    assert info_sub["fading_active"] is True and info_sub["u"].ndim == 2
    assert info_auto["fading_active"] is True
    assert mi_sub > mi_wide + 5.0, (mi_wide, mi_sub)
    assert mi_auto > mi_wide + 5.0, (mi_wide, mi_auto)

    # 2D u pilot reconstruction / subtraction works cleanly under sub-band fading
    p_sub = reconstruct_pilots(len(y_fad), info_sub)
    assert p_sub.shape == (len(y_fad),) and np.all(np.isfinite(p_sub))
    assert float(np.std(p_sub)) > 0.0
    y_psub = subtract_pilots(y_fad, info_sub)
    assert y_psub.shape == y_fad.shape and np.all(np.isfinite(y_psub))

    # 2. Steady AWGN (0 dB, 20 Hz CFO, crystal8): auto keeps wideband with <= 0.5 bps delta
    y_awgn, _ = B.channel(
        y,
        ChannelConfig(
            snr_db=0.0,
            cfo_hz=20.0,
            filter_preset="ssb_crystal8",
            fading_profile="none",
            seed=7,
        ),
    )
    L_aw, _, info_aw = HissReader(HissParams(fading=False)).read(y_awgn, df_hint=20.0)
    L_aa, _, info_aa = HissReader(HissParams(fading="auto")).read_locked(y_awgn, info_aw)
    q_aw = np.clip(np.round(L_aw * HISS_LLR_PER_NAT), -127, 127).astype(int)
    q_aa = np.clip(np.round(L_aa * HISS_LLR_PER_NAT), -127, 127).astype(int)
    mi_aw = _align_mi_bps(q_aw, bits, info_aw["pattern_row"], sec)
    mi_aa = _align_mi_bps(q_aa, bits, info_aa["pattern_row"], sec)

    assert info_aa["fading_active"] is False and info_aa["u"].ndim == 1
    assert mi_aa >= mi_aw - 0.5, (mi_aw, mi_aa)


def test_voice_harmonic_sic_improves_strong_voice_clips():
    """Pass-2 voice-harmonic SIC in demodulate_both() strictly improves hiss MI on strong-voice
    clips (libri_6313_f and libri_3081_f) at 0 dB."""
    for cid, seed in (("libri_6313_f", 12), ("libri_3081_f", 10)):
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
        assert mi2 > mi1 + 1.0, (cid, mi1, mi2)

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
    assert subtract_voice_harmonics(noise, {"acq_peak": 1.1, "trust": 0.01}, None) is noise
    assert subtract_voice_harmonics(noise[:100], {"acq_peak": 10.0, "trust": 0.9, "df": 0.0, "start": 0}, None).shape == (100,)

    # Unvoiced noise through demodulate_both(sic=True) must not crash
    rx = WmReceiver()
    h_s, m_s, c_s = rx.demodulate_both(noise, df_hint=0.0, sic=True)
    assert isinstance(h_s, list) and isinstance(m_s, list) and isinstance(c_s, list)
    assert not rx.last_hiss.get("sic_applied", False)
