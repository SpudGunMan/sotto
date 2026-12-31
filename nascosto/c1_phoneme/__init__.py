"""Nascosto C1: speech -> timed SottoTTS phonemes -> very few bytes, and back. See README.md.

SPDX-License-Identifier: MIT"""
from .codec import CorruptPayload, TokenCodec
from .frontend import OracleFrontend, SpeechFrontend
from .neural_lm import NeuralWordLM
from .oracle import OracleAligner, reference_events
from .recognizer import CtcPhones, CtcWords, Recognizer, TinyPhones, open_recognizer, recognize
from .word_codec import ANCHOR_CONF_Q8, UNTIMED_CONF_Q8, TimedWord, WordCodec

__all__ = [
    "ANCHOR_CONF_Q8",
    "CorruptPayload",
    "CtcPhones",
    "CtcWords",
    "NeuralWordLM",
    "OracleAligner",
    "OracleFrontend",
    "Recognizer",
    "SpeechFrontend",
    "TimedWord",
    "TinyPhones",
    "TokenCodec",
    "UNTIMED_CONF_Q8",
    "WordCodec",
    "recognize",
    "reference_events",
]
