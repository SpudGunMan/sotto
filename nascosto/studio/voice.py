"""Fetch the neural voice (nascosto/c6_neural), so Decode speaks more like the talker. SPDX-License-Identifier: MIT

get_voice() works as recognizer.get_recognizer() does: the networks go to models/<MODEL>/ under
~/.local/share/nascosto-studio/, from sotto's GitHub release, each checked against a pinned SHA-256, and
onnxruntime to the app's own packages when this Python lacks it. Until then C6's own synthesizer speaks.

The release also holds an optional language model (lm.int8.onnx, bpe.json, NOTICE.1.txt). The voice doesn't use it.
"""
from __future__ import annotations

import importlib.util
import os
import threading

from nascosto.c6_neural import find_voice

from . import recognizer as R
from .config import data_dir

MODEL = "nascosto-voice-1"
URL = f"https://github.com/baitisj/sotto/releases/download/{MODEL}"
FILES = {                                # name: bytes, SHA-256
    "place.onnx": (22753119, "9e2d9f345a549661ba0d68c5ec68b74da4e456731bb8c6f3518f2469366aee56"),
    "mel.onnx": (28400752, "56022b932c4589d9fffa0b0f14d81ec05024fe489e48cb955df7f26809a31e9a"),
    "vocos.onnx": (54156398, "4efdbef7d5499c5d0caa81500b9ef67945bb89862e7645663fa6692759bd4997"),
    "LICENSE.txt": (1677, "e5f38a0d2fb81db200d5f174049173b42d8d293b553db5ee022a71de7cf25770"),
}
PACKAGES = {                             # module: what pip installs
    "onnxruntime": "onnxruntime==1.32.0",
}


def model_dir() -> str:
    return os.path.join(data_dir(), "models", MODEL)


def voice_dir() -> str | None:
    """The folder to load: $NASCOSTO_VOICE if it has the networks, else the one fetched here; None without either."""
    return find_voice() or find_voice(model_dir())


def missing_packages() -> list[str]:
    R.use_packages()
    return [m for m in PACKAGES if importlib.util.find_spec(m) is None]


def ready() -> bool:
    return voice_dir() is not None and not missing_packages()


def get_voice(progress: R.Progress = None, cancel: threading.Event | None = None) -> str:
    """Fetch whatever is missing; returns the voice's folder."""
    say = progress or (lambda _m: None)
    cancel = cancel or threading.Event()
    if voice_dir() is None:
        R.fetch(model_dir(), URL, FILES, "the voice", say, cancel)
    need = missing_packages()
    if need:
        R.install(need, PACKAGES, "the voice", missing_packages, say, cancel)
    return voice_dir()
