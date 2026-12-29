"""C7: automated Nascosto evaluation suite (see runner.py). SPDX-License-Identifier: MIT"""
from .asr import Asr, get_asr
from .evaluator import SpeechQualityEvaluator
from .gates import GATE_NAMES, assert_gates, check_gates
from .runner import (
    SWEEPS,
    Pipeline,
    SweepSpec,
    clip_sets,
    dumps_report,
    load_corpus,
    load_texts,
    run,
    synth_oracle_events,
)

__all__ = [
    "Asr",
    "GATE_NAMES",
    "Pipeline",
    "SWEEPS",
    "SpeechQualityEvaluator",
    "SweepSpec",
    "assert_gates",
    "check_gates",
    "clip_sets",
    "dumps_report",
    "get_asr",
    "load_corpus",
    "load_texts",
    "run",
    "synth_oracle_events",
]
