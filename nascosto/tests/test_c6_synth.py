"""C6 hybrid reconstructor unit gates (Wave 1). SPDX-License-Identifier: MIT

Building-block tests use a synthetic talker whose phoneme timing is known exactly (SottoTTS
Sotto-Micro reading 15% slower than trained; C6 itself speaks with Sotto-Sweet). The STOI gates use
two real corpus clips (LibriSpeech 251 male, 3536 female) with oracle phonemes from the stand-in
aligner (c6_synth/align.py, the clips' LibriSpeech text). A talker made by SottoTTS would flatter
C6, which speaks with the same synthesiser, so it is never used to score.
The channel is a 300-2700 Hz band-pass plus calibrated in-band AWGN (C4's ChannelConfig meaning of
snr_db), the cues C6's stand-in extractor (c6_synth/cues.py) with C5-gate pitch errors. WER needs a
recogniser and runs offline: python -m nascosto.c6_synth.gate.
"""
from __future__ import annotations

import functools
import os

import numpy as np
import pytest
from scipy.signal import butter, sosfiltfilt

from nascosto.contracts import FRAME_SAMPLES_16K, AnalogCue, PhonemeEvent
from nascosto.contracts import protocols as P
from nascosto.c6_synth import C6Config, HybridSynth, events_to_frames
from nascosto.c6_synth import align as AL
from nascosto.c6_synth import analysis as A
from nascosto.c6_synth import cues as C
from nascosto.c6_synth import stts_drive as D
from tts import stts_ref as R

pystoi = pytest.importorskip("pystoi")

TEXT = "Copy that, the signal is weak but readable on this frequency, over."
SNRS = (
    -6.0,
    -3.0,
    0.0,
    3.0,
    6.0,
    10.0,
    15.0,
    30.0,
)


CLIPS = {
    "librispeech_251_m": "THE CIVILIAN SPECIALISTS IN OTHER FIELDS AND THE SPACE FORCE PEOPLE WHO HAD BEEN HOLDING "
                         "TAPE LINES AND MAKING SKETCHES AND SNAPPING CAMERAS WERE ALL FLYING TO LOWER SYRTIS TO "
                         "FIND OUT",
    "librispeech_3536_f": "SIR EDWARD NOT WHOLLY DISCOURAGED BY THE DENIAL WITH WHICH DORRIFORTH HAD WITH DELICACY "
                          "ACQUAINTED HIM STILL HOPED FOR A KIND RECEPTION AND WAS SO OFTEN AT THE HOUSE OF MISSUS "
                          "HORTON THAT LORD",
}
SAMPLES = os.path.join(os.path.dirname(__file__), "..", "..", "docs", "samples", "v38")


def _channel(x, snr_db, seed=1):
    """Stand-in SSB channel (independent of C4's branch): band-pass, in-band AWGN vs mean TX power."""
    sos = butter(8, [300, 2700], btype="band", fs=16000, output="sos")
    y = sosfiltfilt(sos, x)
    if snr_db >= 100:
        return y.astype(np.float32)
    n = sosfiltfilt(sos, np.random.default_rng(seed).standard_normal(len(x)))
    return (y + n * np.sqrt(np.mean(y ** 2) / np.mean(n ** 2) / 10 ** (snr_db / 10))).astype(np.float32)


@functools.lru_cache(maxsize=4)
def corpus(name):
    sf = pytest.importorskip("soundfile")
    x, sr = sf.read(os.path.join(SAMPLES, f"{name}__original16.flac"), dtype="float32")
    assert sr == 16000
    return x, AL.align(x, CLIPS[name]), A.analyse_clean(x)


@functools.lru_cache(maxsize=1)
def talker():
    """(clean 16 kHz speech, exact PhonemeEvents, clean analysis) of the synthetic talker."""
    ids = AL.text_ids(TEXT)
    _, dur = D.token_states(ids, "micro")
    frames = np.round(dur * 1.15).astype(int)
    lead = np.zeros(int(0.3 * 16000))
    y, _ = AL.tts_render(ids, frames, name="micro")
    x = np.concatenate([lead, y, lead]).astype(np.float32)
    x *= 0.1 / np.sqrt(np.mean(x ** 2))
    tb = 300.0 + np.concatenate([[0], np.cumsum(frames)]) * 20.0
    ev = AL.events_from_bounds(ids, tb, lag_ms=D.VOICE_LAG_MS)
    return x, ev, A.analyse_clean(x)


def rx_and_cues(snr_db, seed=1):
    x, ev, a = talker()
    z = _channel(x, snr_db, seed)
    f0, vp = C.degrade_pitch(a["f0"], a["voiced_prob"], seed=seed)
    return x, ev, z, C.extract(z, f0, vp)


def stoi(ref, y):
    return float(pystoi.stoi(ref, y, 16000))


# ------------------------------------------------------------------ building blocks
def test_protocol_and_output_contract():
    x, ev, z, cues = rx_and_cues(0.0)
    hs = HybridSynth()
    assert isinstance(hs, P.HybridSynth)
    for c in cues:
        c.validate()
        assert isinstance(c, AnalogCue)
    y = hs.reconstruct(ev, cues, z)
    assert y.dtype == np.float32 and y.shape == z.shape
    assert np.isfinite(y).all() and np.max(np.abs(y)) <= 1.0
    with pytest.raises(ValueError):
        hs.reconstruct(ev, cues, z, sr=8000)


def test_forced_durations_reproduce_the_reference_voice():
    ids = AL.text_ids("Alpha Golf Seven Echo Whiskey.")
    blob = open(f"{D.VOICE_DIR}/sweet.stts", "rb").read()
    dur0, out0 = R.infer_stts_np(blob, ids)
    x, dur = D.token_states(ids)
    assert np.array_equal(dur, dur0)
    assert np.array_equal(D.head_frames(x, dur), out0)
    # a zero-frame token is skipped, not an error
    fr = dur.copy()
    fr[1] = 0
    assert D.head_frames(x, fr).shape[0] == int(fr.sum())


def test_events_to_frames_fills_gaps_and_clips_overlaps():
    ev = [PhonemeEvent(30, 100, 60), PhonemeEvent(44, 150, 80), PhonemeEvent(31, 400, 30), PhonemeEvent(10, 430, 5)]
    ids, frames, covered, conf = events_to_frames(ev, 30)
    assert int(frames.sum()) == 30 and (frames >= 0).all()
    assert ids[0] == R.BOS_ID and ids[-1] == R.EOS_ID
    assert R.SYM_TO_ID[" "] in ids                        # the 230 ms gap became a word space
    assert not covered[:5].any() and covered[5:10].all()
    assert frames[ids.index(10)] == 0                      # a 5 ms stress mark gets no frame


def test_events_to_frames_filler_is_not_doubled():
    sp = R.SYM_TO_ID[" "]
    ev = [PhonemeEvent(R.BOS_ID, 35, 65), PhonemeEvent(30, 100, 100), PhonemeEvent(sp, 300, 1), PhonemeEvent(31, 301, 99)]
    ids, frames, covered, conf = events_to_frames(ev, 25)
    assert ids == [R.BOS_ID, 30, sp, 31, R.EOS_ID]        # no BOS before BOS, no space before a space


def test_prosody_tokens_get_frames():
    from nascosto.c6_synth.synth import restore_prosody_frames
    sp = R.SYM_TO_ID[" "]
    ids = [R.BOS_ID, 30, sp, 31, R.EOS_ID]
    out = restore_prosody_frames(ids, np.array([2, 5, 0, 6, 2]), np.array([2, 4, 2, 5, 2]))
    assert out[2] >= 1 and out.sum() == 15 and (out >= 1).all()


def test_frame_grid_matches_contract():
    x, ev, z, cues = rx_and_cues(0.0)
    assert len(cues) == -(-len(z) // FRAME_SAMPLES_16K)
    assert [c.frame_idx for c in cues] == list(range(len(cues)))


# ------------------------------------------------------------------ gates
@functools.lru_cache(maxsize=1)
def snr_curve():
    """{snr: (raw STOI, boosted STOI)} averaged over the two corpus clips."""
    out = {}
    for snr in SNRS:
        r, b = [], []
        for name in CLIPS:
            x, ev, a = corpus(name)
            z = _channel(x, snr, seed=7)
            f0, vp = C.degrade_pitch(a["f0"], a["voiced_prob"], seed=1)
            y = HybridSynth().reconstruct(ev, C.extract(z, f0, vp), z)
            r.append(stoi(x, z))
            b.append(stoi(x, y))
        out[snr] = (float(np.mean(r)), float(np.mean(b)))
    return out


def test_low_snr_boost_beats_raw_ssb():
    """Regression floor at what this build measures (0 dB: raw 0.57, boosted 0.64)."""
    cur = snr_curve()
    for snr in (0.0, -3.0):
        raw, boosted = cur[snr]
        assert boosted >= raw + 0.04, f"{snr} dB: boosted {boosted:.3f} vs raw {raw:.3f}"
        assert boosted >= 0.60, f"{snr} dB: boosted STOI {boosted:.3f}"


@pytest.mark.xfail(reason="long-term target STOI >= 0.78 at 0/-3 dB (SPEC.md note): about 0.63-0.64 now; even "
                          "clean oracle cues give 0.77 through the parametric vocoder (c6_synth/README.md)",
                   strict=False)
def test_stoi_long_term_target():
    cur = snr_curve()
    assert cur[0.0][1] >= 0.78 and cur[-3.0][1] >= 0.78


def test_snr_curve_is_monotonic():
    cur = snr_curve()
    vals = [cur[s][1] for s in SNRS]
    for a, b, s in zip(vals, vals[1:], SNRS[1:]):
        assert b >= a - 0.01, f"STOI fell from {a:.3f} to {b:.3f} going up to {s} dB: {vals}"
    assert cur[30.0][1] >= cur[30.0][0] - 0.02             # clean: analog passes through


_HP_CLICK = butter(8, 4500.0, "high", fs=16000, output="sos")
CLICK_DB = -40.0


def _clicks(y):
    """Loudest 2 ms of energy above 4.5 kHz, in dB below the output's RMS. Neither path puts
    anything there (SSB stops at 2.7 kHz, sotto's synthesiser at 4 kHz), so energy there is a
    discontinuity: a hard splice of the two paths measured -35 dB, a clean output about -46 dB."""
    y = np.asarray(y, float)
    h = sosfiltfilt(_HP_CLICK, y)
    e = np.array([np.sqrt(np.mean(h[i:i + 32] ** 2)) for i in range(0, len(h) - 32, 32)])
    return float(20 * np.log10(e.max() / np.sqrt(np.mean(y ** 2)) + 1e-12))


def test_switches_and_crc_drops_are_click_free():
    x, ev, z_lo, cues_lo = rx_and_cues(-3.0)
    a = talker()[2]
    # a 33 dB fade halfway through the call, stationary noise: about +33 dB, then 0 dB
    half = len(x) // 2
    prof = np.ones(len(x), np.float32)
    prof[half:] = 10 ** (-33 / 20)
    z = _channel(x * prof, 30.0, seed=1)
    f0, vp = C.degrade_pitch(a["f0"], a["voiced_prob"], seed=1)
    cues = C.extract(z, f0, vp)
    hs = HybridSynth(C6Config(min_dwell_frames=50))
    y = hs.reconstruct(ev, cues, z)
    g = hs.last["g"]
    assert g.max() > 0.99 and g.min() < 0.01, "expected one switch analog -> synth"
    assert np.max(np.abs(np.diff(g))) <= 0.25, "crossfade must ramp over several frames"
    assert _clicks(y) <= CLICK_DB, _clicks(y)
    # a CRC drop in the middle third falls back to analog, smoothly
    mask = [True, False, True]
    y2 = HybridSynth().reconstruct(ev, cues_lo, z_lo, block_ok_mask=mask)
    assert np.isfinite(y2).all()
    assert _clicks(y2) <= CLICK_DB, _clicks(y2)


def test_crc_drop_falls_back_to_analog_not_silence():
    x, ev, z, cues = rx_and_cues(0.0)
    hs = HybridSynth()
    y = hs.reconstruct(ev, cues, z, block_ok_mask=[False])
    ana = hs.last["ana"]
    assert np.corrcoef(y, ana)[0, 1] > 0.99
    assert np.sqrt(np.mean(y ** 2)) > 0.3 * np.sqrt(np.mean(z ** 2))


def test_no_events_still_produces_speech_from_cues():
    x, ev, z, cues = rx_and_cues(0.0)
    y = HybridSynth().reconstruct([], cues, z)
    assert np.sqrt(np.mean(y ** 2)) > 0.1 * np.sqrt(np.mean(z ** 2))
