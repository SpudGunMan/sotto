"""Nascosto C6: hybrid SottoTTS + analog-cue speech reconstructor and SNR-driven blender.
SPDX-License-Identifier: MIT
"""
from .synth import C6Config, HybridSynth, events_to_frames

__all__ = [
    "C6Config",
    "HybridSynth",
    "events_to_frames",
]
