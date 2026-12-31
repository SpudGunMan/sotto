"""Fetching the neural voice, against a small stand-in release: no network. SPDX-License-Identifier: MIT"""
from __future__ import annotations

import hashlib
import os
import threading

import pytest

from nascosto.studio import recognizer as R
from nascosto.studio import voice as V


@pytest.fixture
def release(tmp_path, monkeypatch):
    monkeypatch.delenv("NASCOSTO_VOICE", raising=False)
    d = tmp_path / "release"
    d.mkdir()
    for name in V.FILES:
        (d / name).write_bytes(name.encode())
    (d / "lm.int8.onnx").write_bytes(b"not the voice's")
    monkeypatch.setattr(V, "URL", d.as_uri())
    monkeypatch.setattr(V, "FILES", {n: (len(n), hashlib.sha256(n.encode()).hexdigest()) for n in V.FILES})
    monkeypatch.setattr(V, "PACKAGES", {"json": "json"})         # nothing to install
    return d


def test_fetches_only_the_voice(release):
    said = []
    assert not V.ready()
    assert V.get_voice(said.append) == V.model_dir()
    assert V.ready() and sorted(os.listdir(V.model_dir())) == sorted(V.FILES)
    assert said[-1] == "downloading the voice, 100%"


def test_wrong_file_and_cancel_leave_nothing(release):
    stop = threading.Event()
    stop.set()
    with pytest.raises(R.Cancelled):
        V.get_voice(cancel=stop)
    (release / "mel.onnx").write_bytes(b"mel.onny")
    with pytest.raises(R.RecognizerError, match="isn't the expected file"):
        V.get_voice()
    assert not V.ready() and os.listdir(os.path.dirname(V.model_dir())) == []


def test_a_folder_of_the_users_own(release, monkeypatch):
    monkeypatch.setenv("NASCOSTO_VOICE", str(release))
    assert V.ready() and V.get_voice() == str(release)
    assert not os.path.exists(V.model_dir())


def test_missing_package_is_not_ready(release, monkeypatch):
    V.get_voice()
    monkeypatch.setattr(V, "PACKAGES", {"nascosto_no_such_module": "./no-such-dir"})
    assert not V.ready()
    with pytest.raises(R.RecognizerError, match="the voice is here, but .*"):
        V.get_voice()
