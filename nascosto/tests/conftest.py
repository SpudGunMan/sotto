"""Shared pytest fixtures for Nascosto contract and component tests (Wave 0). SPDX-License-Identifier: MIT"""
from __future__ import annotations

import json
import os
import sys

import numpy as np
import pytest

NASCOSTO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SOTTO_ROOT = os.path.abspath(os.path.join(NASCOSTO_ROOT, ".."))
for p in (SOTTO_ROOT, NASCOSTO_ROOT):
    if p not in sys.path:
        sys.path.insert(0, p)


@pytest.fixture(scope="session")
def corpus_manifest() -> dict:
    with open(os.path.join(NASCOSTO_ROOT, "data", "corpus_manifest.json")) as f:
        return json.load(f)


@pytest.fixture(scope="session")
def synthetic_vowel_pcm() -> np.ndarray:
    """1.0 s of clean synthetic voiced vowel (f0=140 Hz, harmonics up to 3 kHz) @ 16 kHz."""
    sr = 16000
    t = np.arange(sr, dtype=np.float32) / sr
    y = np.zeros_like(t)
    f0 = 140.0
    for k in range(1, int(3000 // f0) + 1):
        amp = 1.0 / (k ** 0.8)
        y += amp * np.sin(2.0 * np.pi * k * f0 * t)
    y /= np.max(np.abs(y)) * 1.25
    return y.astype(np.float32)
