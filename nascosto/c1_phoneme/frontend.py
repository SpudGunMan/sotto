"""C1 as the rest of Nascosto sees it: the PhonemeFrontend contract. SPDX-License-Identifier: MIT"""
from __future__ import annotations

from typing import Sequence

import numpy as np

from nascosto.contracts import SAMPLE_RATE_HZ, PhonemeEvent

from . import oracle
from .codec import TokenCodec
from .recognizer import Recognizer, recognize


class _Packs:
    codec: TokenCodec

    def pack(self, events: Sequence[PhonemeEvent]) -> bytes:
        return self.codec.pack(events)

    def unpack(self, payload: bytes) -> list[PhonemeEvent]:
        return self.codec.unpack(payload)


def _mono16k(pcm, sr):
    if sr != SAMPLE_RATE_HZ:
        raise ValueError(f"expected {SAMPLE_RATE_HZ} Hz, got {sr}")
    pcm = np.asarray(pcm, np.float32)
    if pcm.ndim != 1:
        raise ValueError("expected mono samples")
    return pcm


class SpeechFrontend(_Packs):
    """Real speech through any streaming recognizer (recognizer.py)."""

    def __init__(self, recognizer: Recognizer, codec: TokenCodec | None = None):
        self.recognizer, self.codec = recognizer, codec or TokenCodec()

    def extract(self, pcm: np.ndarray, sr: int = SAMPLE_RATE_HZ) -> list[PhonemeEvent]:
        return recognize(self.recognizer, _mono16k(pcm, sr))


class OracleFrontend(_Packs):
    """Speech whose words are known, aligned with PocketSphinx."""

    def __init__(self, text: str, say: dict[str, str] | None = None, codec: TokenCodec | None = None):
        self.text, self.say, self.codec = text, say, codec or TokenCodec()

    @classmethod
    def for_clip(cls, clip_id: str, codec: TokenCodec | None = None) -> OracleFrontend:
        """For one of the manifest's clips. oracle.reference_events() has the results ready."""
        t = oracle.corpus_text()
        return cls(t["clips"][clip_id]["text"], t["say"], codec)

    def extract(self, pcm: np.ndarray, sr: int = SAMPLE_RATE_HZ) -> list[PhonemeEvent]:
        return oracle.OracleAligner().align(_mono16k(pcm, sr), self.text, self.say)
