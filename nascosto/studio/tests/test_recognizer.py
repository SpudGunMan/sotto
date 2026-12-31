"""Fetching C1's recognizer, against a small stand-in release: no network. SPDX-License-Identifier: MIT"""
from __future__ import annotations

import hashlib
import os
import sys
import threading

import pytest

from nascosto.studio import recognizer as R


@pytest.fixture
def release(tmp_path, monkeypatch):
    d = tmp_path / "release"
    d.mkdir()
    body = {
        "model.int8.onnx": b"hello",
        "tokens.txt": "".join(f"▁w{k} {k}\n" for k in range(200)).encode(),
        "NOTICE.txt": b"credit",
    }
    for name, raw in body.items():
        (d / name).write_bytes(raw)
    (d / "other.txt").write_text("not asked for")
    monkeypatch.setattr(R, "URL", d.as_uri())
    monkeypatch.setattr(R, "FILES", {n: (len(b), hashlib.sha256(b).hexdigest()) for n, b in body.items()})
    monkeypatch.setattr(R, "WORD_PACKAGES", {"json": "json"})    # nothing to install
    return d


def left_behind():
    d = os.path.dirname(R.model_dir())
    return os.listdir(d) if os.path.isdir(d) else []


def test_fetches_only_the_models_files(release):
    said = []
    d = R.get_recognizer(progress=said.append)
    assert d == R.model_dir() and R.ready(d)
    assert sorted(os.listdir(d)) == sorted(R.FILES)
    assert left_behind() == [R.MODEL]
    assert any("100%" in m for m in said)


def test_nothing_fetched_when_it_is_there(release, monkeypatch):
    d = R.get_recognizer()
    monkeypatch.setattr(R, "URL", "file:///nowhere")
    assert R.get_recognizer() == d                       # found where the app keeps it
    assert R.get_recognizer(d) == d                      # or in the folder it's given


def test_replaces_an_incomplete_folder(release):
    os.makedirs(R.model_dir())
    assert R.ready(R.get_recognizer())
    assert left_behind() == [R.MODEL]


@pytest.mark.parametrize("body", (b"hellp", b"hell", b"hello!"))
def test_wrong_file_is_refused(release, body):
    (release / "model.int8.onnx").write_bytes(body)
    with pytest.raises(R.RecognizerError, match="isn't the expected file"):
        R.get_recognizer()
    assert left_behind() == []


def test_no_network_and_cancel(release, monkeypatch):
    stop = threading.Event()
    stop.set()
    with pytest.raises(R.Cancelled):
        R.get_recognizer(cancel=stop)
    monkeypatch.setattr(R, "URL", "file:///nowhere")
    with pytest.raises(R.RecognizerError, match="can't download"):
        R.get_recognizer()
    assert left_behind() == []


def test_pip_failure_gives_the_command(release, monkeypatch, tmp_path):
    monkeypatch.setattr(R, "WORD_PACKAGES", {"nascosto_no_such_module": "./no-such-dir"})
    with pytest.raises(R.RecognizerError, match="By hand: .*pip install"):
        R.get_recognizer()
    assert R.has_model(R.model_dir()) and not R.ready(R.model_dir())


def test_packages_come_from_the_apps_folder(monkeypatch):
    monkeypatch.setattr(R, "WORD_PACKAGES", {"nascosto_fake_pkg": "x"})
    monkeypatch.setattr(sys, "path", list(sys.path))
    assert R.missing_packages() == ["nascosto_fake_pkg"]
    os.makedirs(R.packages_dir())
    open(os.path.join(R.packages_dir(), "nascosto_fake_pkg.py"), "w").close()
    assert R.missing_packages() == []
    assert sys.path[-1] == R.packages_dir()              # after the system's own


def test_each_kind_of_model_needs_its_own_packages(monkeypatch, tmp_path):
    (tmp_path / "model.int8.onnx").touch()
    (tmp_path / "tokens.txt").write_text("".join(f"▁w{k} {k}\n" for k in range(200)), encoding="utf-8")
    monkeypatch.setattr(R, "PHONE_PACKAGES", {"nascosto_for_phones": "x"})
    monkeypatch.setattr(R, "WORD_PACKAGES", {"nascosto_for_words": "y"})
    assert R.missing_packages(str(tmp_path)) == ["nascosto_for_words"]
    assert R.missing_packages() == ["nascosto_for_words"]           # what the button would fetch
    (tmp_path / "tokens.txt").write_text("a 1\n")
    assert R.missing_packages(str(tmp_path)) == ["nascosto_for_phones"]
    assert not R.ready(str(tmp_path))


def test_replaces_the_model_it_used_to_fetch(release, monkeypatch, tmp_path):
    monkeypatch.setattr(R, "PHONE_PACKAGES", {})
    old = os.path.join(os.path.dirname(R.model_dir()), R.OLD_MODELS[0])
    for d in (old, tmp_path / "mine"):
        os.makedirs(d)
        for name in ("model.int8.onnx", "tokens.txt"):
            open(os.path.join(d, name), "w").close()
    assert R.ready(old) and R.outdated(old)                         # still works until it's replaced
    assert R.get_recognizer(old) == R.model_dir()
    assert R.get_recognizer(str(tmp_path / "mine")) == str(tmp_path / "mine")
    assert not R.outdated("") and not R.outdated(R.model_dir())
