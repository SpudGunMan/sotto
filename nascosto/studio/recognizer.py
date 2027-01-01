"""Fetch C1's recognizer, so Encode needs no typed words. SPDX-License-Identifier: MIT

get_recognizer() puts two things under ~/.local/share/nascosto-studio/:

- models/<MODEL>/   the word model converted from NVIDIA's FastConformer (CC BY 4.0, its NOTICE.txt has the
                    credit), from sotto's GitHub release, each file checked against a pinned SHA-256
- python-3.x/       the Python packages it runs on, only when this Python lacks them. A folder of
                    the app's own, because Arch and Debian don't let pip install beside the system's

To swap the model, change MODEL, URL and FILES together, and add the old one to OLD_MODELS.
"""
from __future__ import annotations

import glob
import hashlib
import importlib
import importlib.util
import os
import subprocess
import sys
import tempfile
import threading
import urllib.request
from typing import Callable

from .config import data_dir

MODEL = "nascosto-words-1"
URL = f"https://github.com/baitisj/sotto/releases/download/{MODEL}"
FILES = {                                # name: bytes, SHA-256
    "model.int8.onnx": (132017560, "2ee7acf54f68624046defef92177148797f8c07de308ae870a0d8439c7e79aeb"),
    "tokens.txt": (11896, "618dc110fc2213886b52e063ff42329bbdf37a266ca7705184090fa5f39f3131"),
    "NOTICE.txt": (710, "323de7be81e5dfac4ee9d84fca07fc7cbddaa3c48a3748cea5f11f9df2d367cd"),
}
OLD_MODELS = (                           # what this button used to fetch: works, but hears worse
    "sherpa-onnx-zipa-small-crctc-multi-lang-int8-2026-02-12",
)
PHONE_PACKAGES = {                       # for a phone model (ZIPA). Module: what pip installs
    "kaldi_native_fbank": "kaldi-native-fbank==1.24.0",
    "onnxruntime": "onnxruntime==1.32.0",
}
WORD_PACKAGES = {                        # the same for a word model, such as MODEL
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


def outdated(folder: str) -> bool:
    """Whether folder is a model this app fetched before MODEL took its place."""
    return os.path.normpath(folder or ".") in (os.path.join(data_dir(), "models", m) for m in OLD_MODELS)


def packages_for(folder: str) -> dict[str, str]:
    if has_model(folder):
        from nascosto.c1_phoneme.recognizer import writes_words
        if not writes_words(folder):
            return PHONE_PACKAGES
    return WORD_PACKAGES


def missing_packages(folder: str = "") -> list[str]:
    use_packages()
    return [m for m in packages_for(folder) if importlib.util.find_spec(m) is None]


def ready(folder: str) -> bool:
    return has_model(folder) and not missing_packages(folder)


def get_recognizer(folder: str = "", progress: Progress = None, cancel: threading.Event | None = None) -> str:
    """Fetch whatever is missing; returns the model folder (`folder` itself if it has a model of the user's own)."""
    say = progress or (lambda _m: None)
    cancel = cancel or threading.Event()
    if not has_model(folder) or outdated(folder):
        folder = model_dir()
        if not has_model(folder):
            fetch(folder, URL, FILES, "the model", say, cancel)
    need = missing_packages(folder)
    if need:
        install(need, packages_for(folder), "the model", lambda: missing_packages(folder), say, cancel)
    return folder


def fetch(folder: str, base_url: str, files: dict[str, tuple[int, str]], what: str, say, cancel) -> None:
    """Every file, checked, or nothing. what: "the model", for messages."""
    parent = os.path.dirname(folder)
    os.makedirs(parent, exist_ok=True)
    total = sum(n for n, _ in files.values())
    with tempfile.TemporaryDirectory(prefix=".fetch-", dir=parent) as tmp:
        out = os.path.join(tmp, os.path.basename(folder))
        os.mkdir(out)
        done, shown = 0, -1
        for name, (size, digest) in files.items():
            url = f"{base_url}/{name}"
            sha, got = hashlib.sha256(), 0
            try:
                with urllib.request.urlopen(url, timeout=20) as r, open(os.path.join(out, name), "wb") as f:
                    while chunk := r.read(1 << 16):
                        if cancel.is_set():
                            raise Cancelled
                        got += len(chunk)
                        if got > size:
                            break
                        f.write(chunk)
                        sha.update(chunk)
                        pct = (done + got) * 100 // total
                        if pct != shown:
                            shown = pct
                            say(f"downloading {what}, {pct}%")
            except OSError as e:
                raise RecognizerError(f"can't download {what}: {e} ({url})") from e
            if got != size or sha.hexdigest() != digest:
                raise RecognizerError(f"the downloaded {name} isn't the expected file ({got} bytes); nothing was kept")
            done += got
        if cancel.is_set():
            raise Cancelled
        if os.path.isdir(folder):                        # there, but found incomplete
            os.rename(folder, os.path.join(tmp, "incomplete"))
        os.rename(out, folder)


def install(modules: list[str], specs: dict[str, str], what: str, missing: Callable[[], list[str]], say, cancel) -> None:
    """Python packages into the app's own folder. missing: says what still can't be found afterwards."""
    say("installing " + " and ".join(modules))
    dest = packages_dir()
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
        raise RecognizerError(f"{what} is here, but its Python packages didn't install: "
                              + " / ".join(tail) + "\nBy hand: " + " ".join(cmd))
    importlib.invalidate_caches()
    left = missing()
    if left:
        raise RecognizerError(f"pip finished but Python still can't find {', '.join(left)}")
