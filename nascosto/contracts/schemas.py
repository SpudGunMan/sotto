"""Frozen data contracts shared across Nascosto C1..C7 (Wave 0).

All Wave 1 parallel agents treat this module as read-only. Phoneme IDs align 1:1 with
tts.stts_ref.SYMBOLS (64 symbols, 0..63), and AnalogCue.rk_db aligns 1:1 with SottoTTS's
20-band log-envelope frame (dframe_t.rk[20]).
SPDX-License-Identifier: MIT
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, field
import os
import sys
from typing import Any

# Import canonical 64-symbol SottoTTS vocabulary directly from sotto/tts/stts_ref.py
_SOTTO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
if _SOTTO_ROOT not in sys.path:
    sys.path.insert(0, _SOTTO_ROOT)
from tts.stts_ref import SYMBOLS as PHONEME_SYMBOLS  # noqa: E402

CONTRACT_VERSION = 3  # 2: a slot may also hold 48 bits (MODULATION.md layout version 2)
                      # 3: the hiss, beside those slots (c3_wm_tx/HISS.md): HissSlotTx, HissSlotRx
SAMPLE_RATE_HZ = 16000
FRAME_HOP_MS = 10
FRAME_SAMPLES_16K = SAMPLE_RATE_HZ * FRAME_HOP_MS // 1000  # 160
WM_SLOT_MS = 32
WM_SLOT_SAMPLES_16K = SAMPLE_RATE_HZ * WM_SLOT_MS // 1000  # 512
WM_MAX_BITS = 48
WM_SLOT_BITS = (0, 2, 4, 48)  # nothing, Mode B, Mode A, Mode H
HISS_SLOT_BITS = 120      # in every slot, voiced or not
HISS_LLR_PER_NAT = 64     # HissSlotRx.llr units: most hiss bits are worth a small part of a nat
N_RK_BANDS = 20

assert len(PHONEME_SYMBOLS) == 64, f"Expected 64 SottoTTS symbols, got {len(PHONEME_SYMBOLS)}"


@dataclass(frozen=True)
class PhonemeEvent:
    """One timed phoneme token in the canonical 64-symbol SottoTTS vocabulary."""
    ph_id: int        # 0..63 index into PHONEME_SYMBOLS
    start_ms: int     # utterance-relative start time in ms (>= 0)
    dur_ms: int       # duration in ms (>= 1)
    conf_q8: int = 255  # confidence 0..255 (255 = oracle / high confidence)

    def validate(self) -> None:
        if not (0 <= self.ph_id < len(PHONEME_SYMBOLS)):
            raise ValueError(f"ph_id out of range: {self.ph_id}")
        if self.start_ms < 0 or self.dur_ms < 1:
            raise ValueError(f"invalid timing: start_ms={self.start_ms}, dur_ms={self.dur_ms}")
        if not (0 <= self.conf_q8 <= 255):
            raise ValueError(f"conf_q8 out of range: {self.conf_q8}")

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> PhonemeEvent:
        obj = cls(**d)
        obj.validate()
        return obj


@dataclass(frozen=True)
class WmSlotTx:
    """One 32 ms transmit watermark slot fed into C3 (PhaseEmbedder)."""
    slot_idx: int
    voiced: bool
    n_bits: int                    # 0 (unvoiced), 2 (Mode B), 4 (Mode A), or 48 (Mode H)
    bits: tuple[int, ...] = ()     # length == n_bits, each 0 or 1

    def validate(self) -> None:
        if self.slot_idx < 0:
            raise ValueError(f"slot_idx < 0: {self.slot_idx}")
        if self.n_bits not in WM_SLOT_BITS:
            raise ValueError(f"n_bits must be one of {WM_SLOT_BITS}: {self.n_bits}")
        if len(self.bits) != self.n_bits or any(b not in (0, 1) for b in self.bits):
            raise ValueError(f"invalid bits for n_bits={self.n_bits}: {self.bits}")


@dataclass(frozen=True)
class WmSlotRx:
    """One 32 ms receive watermark slot emitted by C5 (PhaseDemodulator) to C2 (FecTransport)."""
    slot_idx: int
    voiced_prob_q8: int            # 0..255
    n_bits: int                    # 0 (erasure), 2, 4, or 48
    llr: tuple[int, ...]           # int8 soft LLRs in [-127, 127]; >0 favors bit 1, 0 = erasure
    f0_hz: float
    df_hz: float
    snr_db: float

    def validate(self) -> None:
        if self.slot_idx < 0:
            raise ValueError(f"slot_idx < 0: {self.slot_idx}")
        if not (0 <= self.voiced_prob_q8 <= 255):
            raise ValueError(f"voiced_prob_q8 out of range: {self.voiced_prob_q8}")
        if self.n_bits not in WM_SLOT_BITS or len(self.llr) != self.n_bits:
            raise ValueError(f"llr length mismatch: n_bits={self.n_bits}, len={len(self.llr)}")
        if any(not (-127 <= x <= 127) for x in self.llr):
            raise ValueError(f"llr out of int8 range: {self.llr}")


@dataclass(frozen=True)
class HissSlotTx:
    """The hiss of one 32 ms slot, fed into C3 beside that slot's WmSlotTx, if it has one. A slot
    without a HissSlotTx has no hiss."""
    slot_idx: int                  # same numbering as WmSlotTx
    bits: tuple[int, ...]          # length == HISS_SLOT_BITS, each 0 or 1

    def validate(self) -> None:
        if self.slot_idx < 0:
            raise ValueError(f"slot_idx < 0: {self.slot_idx}")
        if len(self.bits) != HISS_SLOT_BITS or any(b not in (0, 1) for b in self.bits):
            raise ValueError(f"a hiss slot holds {HISS_SLOT_BITS} bits, each 0 or 1")


@dataclass(frozen=True)
class HissSlotRx:
    """The hiss of one 32 ms slot as C5 heard it, for C2. A slot it could not read is left out."""
    slot_idx: int
    llr: tuple[int, ...]           # length == HISS_SLOT_BITS, int8 in [-127, 127], 1/HISS_LLR_PER_NAT nat;
                                   # >0 favors bit 1, 0 = erasure
    df_hz: float
    snr_db: float                  # voice and hiss over static in this slot, 300-2700 Hz

    def validate(self) -> None:
        if self.slot_idx < 0:
            raise ValueError(f"slot_idx < 0: {self.slot_idx}")
        if len(self.llr) != HISS_SLOT_BITS:
            raise ValueError(f"llr length mismatch: {len(self.llr)}, not {HISS_SLOT_BITS}")
        if any(not (-127 <= x <= 127) for x in self.llr):
            raise ValueError("llr out of int8 range")


@dataclass(frozen=True)
class DecodedBlock:
    """One decoded FEC block emitted by C2 to C1/C6."""
    block_idx: int
    start_slot: int
    end_slot: int
    payload: bytes
    crc_ok: bool
    mean_conf_q8: int              # 0..255


@dataclass(frozen=True)
class AnalogCue:
    """10 ms frame of noise-robust analog cues emitted by C5 to C6 (aligned with Sotto rk[20])."""
    frame_idx: int
    f0_hz: float                   # 0.0 when unvoiced
    df_hz: float                   # estimated SSB carrier offset in Hz
    voiced_prob: float             # 0.0..1.0
    energy_db: float               # noise-subtracted broadband energy in dB
    snr_db: float                  # local broadband SNR estimate in dB
    rk_db: tuple[float, ...]       # length N_RK_BANDS (20), zero-mean log-envelope in dB
    rk_snr_db: tuple[float, ...]   # length N_RK_BANDS (20), per-band SNR estimate in dB

    def validate(self) -> None:
        if self.frame_idx < 0 or not (0.0 <= self.voiced_prob <= 1.0):
            raise ValueError(f"invalid frame/voicing: {self.frame_idx}, {self.voiced_prob}")
        if len(self.rk_db) != N_RK_BANDS or len(self.rk_snr_db) != N_RK_BANDS:
            raise ValueError(f"rk arrays must have length {N_RK_BANDS}")


@dataclass(frozen=True)
class ChannelConfig:
    """Deterministic HF SSB channel impairment configuration for C4."""
    snr_db: float = 100.0                 # calibrated in 2.4 kHz reference BW (100 = clean)
    cfo_hz: float = 0.0                   # SSB tuning error in Hz ([-100, +100])
    filter_preset: str = "none"           # "none" | "ssb_dsp" | "ssb_crystal8"
    fading_profile: str = "none"          # "none" | "watterson_good" | "watterson_mod" | "watterson_poor"
    agc_clip_db: float | None = None      # optional RX AGC/soft-clip headroom in dB
    seed: int = 0


@dataclass(frozen=True)
class EvalMetrics:
    """Standard automated speech-quality and link metrics produced by C7."""
    clip_id: str
    channel: ChannelConfig
    stoi_raw: float | None = None
    stoi_marked: float | None = None
    stoi_boosted: float | None = None
    pesq_raw: float | None = None
    pesq_marked: float | None = None
    pesq_boosted: float | None = None
    wer_raw: float | None = None
    wer_marked: float | None = None
    wer_boosted: float | None = None
    per_tx: float | None = None
    raw_slot_ber: float | None = None
    post_fec_bler: float | None = None
    cfo_err_hz: float | None = None
    pitch_gpe: float | None = None
    papr_delta_db: float | None = None
    extra: dict[str, Any] = field(default_factory=dict)

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)
