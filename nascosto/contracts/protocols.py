"""Abstract component interfaces (Protocols) for parallel Wave 1 development.

Each component C1..C7 implements its corresponding Protocol against the frozen schemas in
nascosto.contracts.schemas so components can be developed and tested independently.
SPDX-License-Identifier: MIT
"""
from __future__ import annotations

from typing import Protocol, Sequence, runtime_checkable

import numpy as np

from .schemas import (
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


@runtime_checkable
class PhonemeFrontend(Protocol):
    """C1: Speech <-> PhonemeEvent[] <-> compact payload bytes."""

    def extract(self, pcm: np.ndarray, sr: int = 16000) -> list[PhonemeEvent]:
        """Extract timed SottoTTS phoneme events from mono float32 PCM in [-1, 1]."""
        ...

    def pack(self, events: Sequence[PhonemeEvent]) -> bytes:
        """Compress PhonemeEvent sequence into compact byte stream (~38-52 bps)."""
        ...

    def unpack(self, payload: bytes) -> list[PhonemeEvent]:
        """Inverse of pack()."""
        ...


@runtime_checkable
class FecTransport(Protocol):
    """C2: Erasure-tolerant streaming FEC + whitening + framing over voiced watermark slots."""

    def encode_slots(
        self,
        payload: bytes,
        voiced_mask: Sequence[bool],
        bits_per_slot: int = 4,
    ) -> list[WmSlotTx]:
        """Pack payload into framed, whitened, FEC-coded 32 ms slots matching voiced_mask."""
        ...

    def decode_slots(self, slots: Sequence[WmSlotRx]) -> list[DecodedBlock]:
        """Soft-Viterbi decode erasure-bearing watermark slots into CRC-checked blocks."""
        ...


@runtime_checkable
class HissTransport(Protocol):
    """C2: the same job over the hiss, whose slots are all there and all weak."""

    def encode_hiss(self, payload: bytes, n_slots: int) -> list[HissSlotTx]:
        """Pack payload into framed, FEC-coded hiss slots 0 to n_slots - 1."""
        ...

    def decode_hiss(self, slots: Sequence[HissSlotRx]) -> list[DecodedBlock]:
        """Decode hiss slots, missing ones being erasures, into CRC-checked blocks."""
        ...


@runtime_checkable
class PhaseEmbedder(Protocol):
    """C3: Pitch-synchronous odd-harmonic (500-2600 Hz) second-difference phase embedder."""

    def embed(
        self,
        pcm: np.ndarray,
        slots: Sequence[WmSlotTx],
        sr: int = 16000,
        hiss: Sequence[HissSlotTx] = (),
    ) -> np.ndarray:
        """Return marked mono float32 PCM of equal length and matched RMS/PAPR, with hiss on top
        in the slots that hiss names."""
        ...


@runtime_checkable
class ChannelSim(Protocol):
    """C4: Deterministic HF SSB channel simulator (filters, CFO, AWGN, Watterson fading)."""

    def apply(
        self,
        pcm: np.ndarray,
        cfg: ChannelConfig,
        sr: int = 16000,
    ) -> np.ndarray:
        """Apply calibrated HF SSB impairments and return mono float32 PCM."""
        ...


@runtime_checkable
class PhaseDemodulator(Protocol):
    """C5: Blind joint (f0, df) tracker, harmonic phase demodulator, and analog cue extractor."""

    def demodulate(
        self,
        pcm_rx: np.ndarray,
        sr: int = 16000,
        bits_per_slot: int = 4,
    ) -> tuple[list[WmSlotRx], list[AnalogCue]]:
        """Extract soft LLRs per 32 ms slot and 10 ms AnalogCue frames blindly from noisy SSB."""
        ...


@runtime_checkable
class HissDemodulator(Protocol):
    """C5: reads the hiss. It needs no pitch; its known cells also give the tuning."""

    def demodulate_hiss(self, pcm_rx: np.ndarray, sr: int = 16000) -> list[HissSlotRx]:
        """Extract soft LLRs per 32 ms slot blindly from noisy SSB."""
        ...


@runtime_checkable
class HybridSynth(Protocol):
    """C6: Hybrid SottoTTS + analog-cue speech reconstructor and SNR-driven graceful blender."""

    def reconstruct(
        self,
        events: Sequence[PhonemeEvent],
        cues: Sequence[AnalogCue],
        pcm_rx: np.ndarray,
        sr: int = 16000,
        block_ok_mask: Sequence[bool] | None = None,
    ) -> np.ndarray:
        """Synthesize and blend boosted 16 kHz mono float32 audio."""
        ...


@runtime_checkable
class QualityEvaluator(Protocol):
    """C7: Automated objective speech quality and link benchmark evaluator."""

    def evaluate(
        self,
        clip_id: str,
        ref_pcm: np.ndarray,
        raw_rx_pcm: np.ndarray,
        marked_pcm: np.ndarray | None,
        boosted_pcm: np.ndarray | None,
        channel: ChannelConfig,
        sr: int = 16000,
    ) -> EvalMetrics:
        """Compute STOI/PESQ/WER/PAPR metrics for one clip and channel point."""
        ...
