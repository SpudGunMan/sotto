"""Wave 0 contract & M0 smoke tests for Nascosto. SPDX-License-Identifier: MIT"""
from __future__ import annotations

import os
import subprocess
import tempfile

import numpy as np
import pytest

from nascosto.contracts import (
    CONTRACT_VERSION,
    FRAME_SAMPLES_16K,
    HISS_SLOT_BITS,
    N_RK_BANDS,
    PHONEME_SYMBOLS,
    SAMPLE_RATE_HZ,
    WM_SLOT_SAMPLES_16K,
    AnalogCue,
    ChannelConfig,
    DecodedBlock,
    EvalMetrics,
    HissSlotRx,
    HissSlotTx,
    PhonemeEvent,
    WmSlotRx,
    WmSlotTx,
)
from tts.stts_ref import SYMBOLS as STTS_SYMBOLS


def test_phoneme_table_matches_sottotts_exactly():
    assert CONTRACT_VERSION == 3
    assert len(PHONEME_SYMBOLS) == 64
    assert PHONEME_SYMBOLS == STTS_SYMBOLS
    assert PHONEME_SYMBOLS[0] == "^" and PHONEME_SYMBOLS[1] == "$"


def test_schema_validation_and_roundtrip():
    ev = PhonemeEvent(ph_id=13, start_ms=40, dur_ms=80, conf_q8=240)
    ev.validate()
    assert PhonemeEvent.from_dict(ev.to_dict()) == ev

    with pytest.raises(ValueError):
        PhonemeEvent(ph_id=64, start_ms=0, dur_ms=10).validate()

    tx = WmSlotTx(slot_idx=0, voiced=True, n_bits=4, bits=(1, 0, 1, 1))
    tx.validate()

    rx = WmSlotRx(slot_idx=0, voiced_prob_q8=230, n_bits=4, llr=(42, -38, 19, 0), f0_hz=140.0, df_hz=-25.0, snr_db=3.0)
    rx.validate()

    cue = AnalogCue(
        frame_idx=0, f0_hz=140.0, df_hz=-25.0, voiced_prob=0.95, energy_db=52.0, snr_db=3.0,
        rk_db=tuple([0.0] * N_RK_BANDS), rk_snr_db=tuple([3.0] * N_RK_BANDS),
    )
    cue.validate()

    blk = DecodedBlock(block_idx=0, start_slot=0, end_slot=12, payload=b"\x01\x02", crc_ok=True, mean_conf_q8=200)
    assert blk.crc_ok and len(blk.payload) == 2

    m = EvalMetrics(clip_id="libri_3536_f", channel=ChannelConfig(snr_db=0.0, cfo_hz=50.0), stoi_boosted=0.75)
    assert m.to_dict()["channel"]["cfo_hz"] == 50.0


def test_hiss_slots():
    HissSlotTx(3, (0, 1) * 60).validate()
    HissSlotRx(3, (-127, 127) * 60, df_hz=20.0, snr_db=-3.0).validate()
    for bad in (HissSlotTx(-1, (0,) * 120), HissSlotTx(0, (0,) * 48), HissSlotTx(0, (2,) * 120),
                HissSlotRx(0, (0,) * 48, 0.0, 0.0), HissSlotRx(0, (128,) * 120, 0.0, 0.0)):
        with pytest.raises(ValueError):
            bad.validate()


def test_corpus_manifest_clips_exist(corpus_manifest):
    base = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "data"))
    assert len(corpus_manifest["clips"]) == 8
    genders = {c["gender"] for c in corpus_manifest["clips"]}
    assert genders == {"M", "F"}
    for c in corpus_manifest["clips"]:
        full = os.path.normpath(os.path.join(base, c["path"]))
        assert os.path.isfile(full), f"missing corpus clip: {full}"


def test_c99_contract_header_compiles():
    hdr = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "contracts", "nascosto_contracts.h"))
    src = (f'#include "{hdr}"\nint main(void) {{ nasc_cue_t c = {{0}}; nasc_hiss_rx_t h; return (int)sizeof(c) == 0'
           f' || NASCOSTO_CONTRACT_VER != {CONTRACT_VERSION} || sizeof(h.llr) != {HISS_SLOT_BITS}; }}\n')
    with tempfile.TemporaryDirectory() as td:
        cfile = os.path.join(td, "chk.c")
        exe = os.path.join(td, "chk")
        with open(cfile, "w") as f:
            f.write(src)
        subprocess.run(["cc", "-std=c99", "-Wall", "-Wextra", "-Werror", cfile, "-o", exe], check=True)
        subprocess.run([exe], check=True)


def test_frame_and_slot_constants(synthetic_vowel_pcm):
    assert SAMPLE_RATE_HZ == 16000
    assert FRAME_SAMPLES_16K == 160
    assert WM_SLOT_SAMPLES_16K == 512
    assert len(synthetic_vowel_pcm) == SAMPLE_RATE_HZ
    assert np.isfinite(synthetic_vowel_pcm).all()
