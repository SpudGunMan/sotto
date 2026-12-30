"""Fetching C1's recognizer, against a small stand-in archive: no network. SPDX-License-Identifier: MIT"""
from __future__ import annotations

import hashlib
import io
import os
import sys
import tarfile
import threading

import pytest

from nascosto.studio import recognizer as R


@pytest.fixture
def archive(tmp_path, monkeypatch):
    p = tmp_path / "m.tar.bz2"
    with tarfile.open(p, "w:bz2") as t:
        for name in (*R.FILES, "test_wavs/en.wav", "../escape.txt"):
            i = tarfile.TarInfo(f"{R.MODEL}/{name}")
            i.size = 5
            t.addfile(i, io.BytesIO(b"hello"))
    raw = p.read_bytes()
    monkeypatch.setattr(R, "URL", p.as_uri())
    monkeypatch.setattr(R, "BYTES", len(raw))
    monkeypatch.setattr(R, "SHA256", hashlib.sha256(raw).hexdigest())
    monkeypatch.setattr(R, "PACKAGES", {"json": "json"})         # nothing to install
    return p


def left_behind():
    d = os.path.dirname(R.model_dir())
    return os.listdir(d) if os.path.isdir(d) else []


def test_fetches_and_unpacks_only_the_model(archive):
    said = []
    d = R.get_recognizer(progress=said.append)
    assert d == R.model_dir() and R.ready(d)
    assert sorted(os.listdir(d)) == sorted(R.FILES)
    assert left_behind() == [R.MODEL]
    assert any("100%" in m for m in said)


def test_nothing_fetched_when_it_is_there(archive, monkeypatch):
    d = R.get_recognizer()
    monkeypatch.setattr(R, "URL", "file:///nowhere")
    assert R.get_recognizer() == d                       # found where the app keeps it
    assert R.get_recognizer(d) == d                      # or in the folder it's given


def test_replaces_an_incomplete_folder(archive):
    os.makedirs(R.model_dir())
    assert R.ready(R.get_recognizer())
    assert left_behind() == [R.MODEL]


@pytest.mark.parametrize("name, value", (("SHA256", "0" * 64), ("BYTES", 10), ("BYTES", 10**6)))
def test_wrong_file_is_refused(archive, monkeypatch, name, value):
    monkeypatch.setattr(R, name, value)
    with pytest.raises(R.RecognizerError, match="isn't the expected file"):
        R.get_recognizer()
    assert left_behind() == []


def test_no_network_and_cancel(archive, monkeypatch):
    stop = threading.Event()
    stop.set()
    with pytest.raises(R.Cancelled):
        R.get_recognizer(cancel=stop)
    monkeypatch.setattr(R, "URL", "file:///nowhere")
    with pytest.raises(R.RecognizerError, match="can't download"):
        R.get_recognizer()
    assert left_behind() == []


def test_pip_failure_gives_the_command(archive, monkeypatch, tmp_path):
    monkeypatch.setattr(R, "PACKAGES", {"nascosto_no_such_module": "./no-such-dir"})
    with pytest.raises(R.RecognizerError, match="By hand: .*pip install"):
        R.get_recognizer()
    assert R.has_model(R.model_dir()) and not R.ready(R.model_dir())


def test_packages_come_from_the_apps_folder(monkeypatch):
    monkeypatch.setattr(R, "PACKAGES", {"nascosto_fake_pkg": "x"})
    monkeypatch.setattr(sys, "path", list(sys.path))
    assert R.missing_packages() == ["nascosto_fake_pkg"]
    os.makedirs(R.packages_dir())
    open(os.path.join(R.packages_dir(), "nascosto_fake_pkg.py"), "w").close()
    assert R.missing_packages() == []
    assert sys.path[-1] == R.packages_dir()              # after the system's own


def test_a_word_model_needs_its_own_packages(monkeypatch, tmp_path):
    (tmp_path / "model.int8.onnx").touch()
    (tmp_path / "tokens.txt").write_text("".join(f"▁w{k} {k}\n" for k in range(200)), encoding="utf-8")
    monkeypatch.setattr(R, "PACKAGES", {"nascosto_for_phones": "x"})
    monkeypatch.setattr(R, "WORD_PACKAGES", {"nascosto_for_words": "y"})
    assert R.missing_packages(str(tmp_path)) == ["nascosto_for_words"]
    assert R.missing_packages() == ["nascosto_for_phones"]
    assert not R.ready(str(tmp_path))
