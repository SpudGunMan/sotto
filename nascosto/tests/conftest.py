"""Shared pytest fixtures for Nascosto contract and component tests (Wave 0). SPDX-License-Identifier: MIT"""
from __future__ import annotations

import json
import os
import sys

# One thread for each process, set before numpy loads. The matrices here are small: with a thread for every core the
# threads mostly wait for each other, and tests that run side by side slow each other down several times over.
for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(v, "1")

import numpy as np  # noqa: E402
import pytest  # noqa: E402

NASCOSTO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
SOTTO_ROOT = os.path.abspath(os.path.join(NASCOSTO_ROOT, ".."))
for p in (SOTTO_ROOT, NASCOSTO_ROOT):
    if p not in sys.path:
        sys.path.insert(0, p)


@pytest.hookimpl(tryfirst=True)
def pytest_collection_modifyitems(config, items):
    """For pytest -n auto --dist loadgroup: tests that share a slow module fixture stay in one process, so that it is
    made once. All others go wherever there is room."""
    if not config.pluginmanager.hasplugin("xdist"):
        return
    for item in items:
        defs = item._fixtureinfo.name2fixturedefs
        shared = sorted(n for n, d in defs.items() if d and d[-1].scope in ("module", "class"))
        if shared:
            item.add_marker(pytest.mark.xdist_group(f"{item.path.stem}:{shared[0]}"))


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
