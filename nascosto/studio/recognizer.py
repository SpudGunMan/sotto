"""Fetch C1's recognizer, so Encode needs no typed words. SPDX-License-Identifier: MIT

get_recognizer() puts two things under ~/.local/share/nascosto-studio/:

- models/<MODEL>/   the ZIPA small CTC phone model (CC BY 4.0, its README has the credit), from
                    sherpa-onnx's GitHub release, checked against a pinned SHA-256
- python-3.x/       the Python packages it runs on, only when this Python lacks them. A folder of
                    the app's own, because Arch and Debian don't let pip install beside the system's

To swap the model, change MODEL, URL, BYTES and SHA256 together.
"""
from __future__ import annotations

import glob
import hashlib
import importlib
import importlib.util
import os
import shutil
import subprocess
import sys
import tarfile
import tempfile
import threading
import urllib.request
from typing import Callable

from .config import data_dir

MODEL = "sherpa-onnx-zipa-small-crctc-multi-lang-int8-2026-02-12"
URL = f"https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/{MODEL}.tar.bz2"
BYTES = 57346412
SHA256 = "2f8bae9c638dc828231ccc49a806bc7684c5b3d0c1e40893266789ecd88b8e0a"
FILES = (
    "model.int8.onnx",
    "tokens.txt",
    "README.md",
)
PACKAGES = {                             # module: what pip installs
    "kaldi_native_fbank": "kaldi-native-fbank==1.24.0",
    "onnxruntime": "onnxruntime==1.32.0",
}
WORD_PACKAGES = {                        # the same for a word model (c1_phoneme/tools/export_words_model.py)
    "sherpa_onnx": "sherpa-onnx==2.0.4 sherpa-onnx-core==2.0.4",
}
Progress = Callable[[str], None] | None


class RecognizerError(RuntimeError):
    pass


class Cancelled(RecognizerError):
    def __init__(self):
        super().__init__("download cancelled")


def model_dir() -> str:
    return os.path.join(data_dir(), "models", MODEL)


def packages_dir() -> str:
    return os.path.join(data_dir(), f"python-{sys.version_info[0]}.{sys.version_info[1]}")


def has_model(folder: str) -> bool:
    return bool(folder) and bool(glob.glob(os.path.join(glob.escape(folder), "model*.onnx"))) \
        and os.path.isfile(os.path.join(folder, "tokens.txt"))


def use_packages() -> None:
    """Let imports find the app's own packages, after the system's."""
    d = packages_dir()
    if os.path.isdir(d) and d not in sys.path:
        sys.path.append(d)
        importlib.invalidate_caches()


def packages_for(folder: str) -> dict[str, str]:
    if has_model(folder):
        from nascosto.c1_phoneme.recognizer import writes_words
        if writes_words(folder):
            return WORD_PACKAGES
    return PACKAGES


def missing_packages(folder: str = "") -> list[str]:
    use_packages()
    return [m for m in packages_for(folder) if importlib.util.find_spec(m) is None]


def ready(folder: str) -> bool:
    return has_model(folder) and not missing_packages(folder)


def get_recognizer(folder: str = "", progress: Progress = None, cancel: threading.Event | None = None) -> str:
    """Fetch whatever is missing; returns the model folder (`folder` itself if it already has one)."""
    say = progress or (lambda _m: None)
    cancel = cancel or threading.Event()
    if not has_model(folder):
        folder = model_dir()
        if not has_model(folder):
            _get_model(folder, say, cancel)
    need = missing_packages(folder)
    if need:
        _get_packages(folder, need, say, cancel)
    return folder


def _get_model(folder: str, say, cancel) -> None:
    parent = os.path.dirname(folder)
    os.makedirs(parent, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix=".fetch-", dir=parent) as tmp:
        tar = os.path.join(tmp, "model.tar.bz2")
        sha, got, shown = hashlib.sha256(), 0, -1
        try:
            with urllib.request.urlopen(URL, timeout=20) as r, open(tar, "wb") as f:
                while chunk := r.read(1 << 16):
                    if cancel.is_set():
                        raise Cancelled
                    got += len(chunk)
                    if got > BYTES:
                        break
                    f.write(chunk)
                    sha.update(chunk)
                    pct = got * 100 // BYTES
                    if pct != shown:
                        shown = pct
                        say(f"downloading the model, {pct}%")
        except OSError as e:
            raise RecognizerError(f"can't download the model: {e} ({URL})") from e
        if got != BYTES or sha.hexdigest() != SHA256:
            raise RecognizerError(f"the downloaded model isn't the expected file ({got} bytes); nothing was kept")
        say("unpacking the model")
        out = os.path.join(tmp, MODEL)
        os.mkdir(out)
        with tarfile.open(tar, "r:bz2") as t:            # only the named files, never paths from the archive
            for name in FILES:
                src = t.extractfile(f"{MODEL}/{name}")
                with src, open(os.path.join(out, name), "wb") as f:
                    shutil.copyfileobj(src, f)
        if cancel.is_set():
            raise Cancelled
        if os.path.isdir(folder):                        # there, but has_model() found it incomplete
            os.rename(folder, os.path.join(tmp, "incomplete"))
        os.rename(out, folder)


def _get_packages(folder: str, modules: list[str], say, cancel) -> None:
    say("installing " + " and ".join(modules))
    dest = packages_dir()
    specs = packages_for(folder)
    os.makedirs(dest, exist_ok=True)
    cmd = [
        sys.executable, "-m", "pip", "install",
        "--disable-pip-version-check", "--no-input", "--only-binary=:all:", "--no-deps", "--upgrade",
        "--target", dest,
        *(s for m in modules for s in specs[m].split()),
    ]
    with tempfile.TemporaryFile("w+") as log:
        p = subprocess.Popen(cmd, stdin=subprocess.DEVNULL, stdout=log, stderr=subprocess.STDOUT)
        while p.poll() is None:
            if cancel.wait(0.2):
                p.terminate()
                p.wait()
                raise Cancelled
        log.seek(0)
        tail = [ln for ln in log.read().splitlines() if ln.strip()][-3:]
    if p.returncode:
        raise RecognizerError("the model is here, but its Python packages didn't install: "
                              + " / ".join(tail) + "\nBy hand: " + " ".join(cmd))
    importlib.invalidate_caches()
    left = missing_packages(folder)
    if left:
        raise RecognizerError(f"pip finished but Python still can't find {', '.join(left)}")
