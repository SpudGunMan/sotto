"""Nascosto C1: speech -> timed SottoTTS phonemes -> very few bytes, and back. See README.md.

SPDX-License-Identifier: MIT"""
from .codec import CorruptPayload, TokenCodec
from .frontend import OracleFrontend, SpeechFrontend
from .oracle import OracleAligner, reference_events
from .recognizer import CtcPhones, CtcWords, Recognizer, TinyPhones, recognize

__all__ = ["CorruptPayload", "CtcPhones", "CtcWords", "OracleAligner", "OracleFrontend", "Recognizer",
           "SpeechFrontend", "TinyPhones", "TokenCodec", "recognize", "reference_events"]
