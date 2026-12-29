"""The manifest clips as (id, 16 kHz mono float32). Needs soundfile. SPDX-License-Identifier: MIT"""
from __future__ import annotations

import json
import os
from typing import Iterator

import numpy as np

DATA = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "data"))


def clips() -> Iterator[tuple[str, np.ndarray]]:
    import soundfile
    with open(os.path.join(DATA, "corpus_manifest.json")) as f:
        manifest = json.load(f)
    for c in manifest["clips"]:
        pcm, sr = soundfile.read(os.path.join(DATA, c["path"]), dtype="float32")
        if sr != manifest["sample_rate_hz"]:
            raise ValueError(f"{c['id']}: {sr} Hz")
        yield c["id"], pcm
