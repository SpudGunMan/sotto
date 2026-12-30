"""PipeWire through its own command line tools: pw-dump lists the nodes, pw-cat records and plays.
SPDX-License-Identifier: MIT

No Python bindings are needed, only the pipewire package (on Arch: `pacman -S pipewire`). Streams
ask PipeWire for 16 kHz mono float32, and PipeWire converts from the device's own rate and channels
(the IC-7100's USB codec runs at 48 kHz stereo).

Inputs list every source, then each sink's monitor (recording what a sink plays, for a loopback
through a PipeWire null sink). Outputs list every sink.
"""
from __future__ import annotations

import json
import shutil
import struct
import subprocess
import threading
from typing import Callable

import numpy as np

from .base import SR, AudioBackend, Capture, Device, Playback, apply_gain

BLOCK = 320                              # samples a read: 20 ms
SOURCE_CLASSES = (
    "Audio/Source",
    "Audio/Source/Virtual",
    "Audio/Duplex",
)
SINK_CLASSES = (
    "Audio/Sink",
    "Audio/Duplex",
)


def available(pw_cat: str = "pw-cat") -> bool:
    return shutil.which(pw_cat) is not None and shutil.which("pw-dump") is not None


def takes_raw(pw_cat: str = "pw-cat") -> bool:
    """Whether this pw-cat has --raw. From PipeWire 1.4 on, "-" means a sound file (AU on the way
    out) unless --raw is given; before that it always meant bare samples and there was no --raw."""
    try:
        r = subprocess.run([pw_cat, "--help"], capture_output=True, text=True, timeout=5)
    except (OSError, subprocess.TimeoutExpired):
        return False
    return "--raw" in r.stdout + r.stderr


def parse_dump(dump: list[dict]) -> tuple[list[Device], list[Device]]:
    """Inputs and outputs from pw-dump's JSON."""
    ins: list[Device] = []
    outs: list[Device] = []
    monitors: list[Device] = []
    for obj in dump:
        if obj.get("type") != "PipeWire:Interface:Node":
            continue
        props = (obj.get("info") or {}).get("props") or {}
        cls = props.get("media.class", "")
        name = props.get("node.name")
        if not name:
            continue
        label = props.get("node.description") or props.get("node.nick") or name
        extra = {"serial": props.get("object.serial"), "media_class": cls}
        if cls in SOURCE_CLASSES:
            ins.append(Device(name, label, "input", "pipewire", extra))
        if cls in SINK_CLASSES:
            outs.append(Device(name, label, "output", "pipewire", extra))
            monitors.append(Device("monitor:" + name, f"Monitor of {label}", "input", "pipewire",
                                   dict(extra, monitor=True)))
    return ins + monitors, outs


class _WavSkipper:
    """pw-cat writes raw samples to "-", but some versions put a WAV header first: drop it."""

    def __init__(self):
        self.head = b""
        self.done = False

    def feed(self, data: bytes) -> bytes:
        if self.done:
            return data
        self.head += data
        if len(self.head) < 12:
            return b""
        if self.head[:4] != b"RIFF":
            self.done = True
            out, self.head = self.head, b""
            return out
        p = 12
        while p + 8 <= len(self.head):
            cid, size = self.head[p:p + 4], struct.unpack("<I", self.head[p + 4:p + 8])[0]
            if cid == b"data":
                self.done = True
                out, self.head = self.head[p + 8:], b""
                return out
            p += 8 + size
        return b""


class _PwCapture(Capture):
    def __init__(self, cmd: list[str], on_block):
        super().__init__(on_block)
        self.proc = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        self.thread = threading.Thread(target=self._run, daemon=True)
        self.thread.start()

    def _run(self):
        skip = _WavSkipper()
        rest = b""
        assert self.proc.stdout is not None
        while True:
            data = self.proc.stdout.read(BLOCK * 4)
            if not data:
                break
            data = rest + skip.feed(data)
            n = len(data) // 4 * 4
            rest = data[n:]
            if n:
                self.push(np.frombuffer(data[:n], "<f4").copy())
        if self.running and self.proc.poll() not in (None, 0):
            err = self.proc.stderr.read().decode(errors="replace") if self.proc.stderr else ""
            self.error = f"pw-cat stopped: {err.strip()[:300]}"

    def _halt(self):
        if self.proc.poll() is None:
            self.proc.terminate()
            try:
                self.proc.wait(2)
            except subprocess.TimeoutExpired:
                self.proc.kill()
        self.thread.join(2)


class _PwPlayback(Playback):
    def __init__(self, cmd: list[str], pcm: np.ndarray):
        super().__init__(len(pcm) / SR)
        self.proc = subprocess.Popen(cmd, stdin=subprocess.PIPE, stderr=subprocess.PIPE)
        self.data = np.asarray(pcm, "<f4").tobytes()
        self.thread = threading.Thread(target=self._run, daemon=True)
        self.thread.start()

    def _run(self):
        try:
            assert self.proc.stdin is not None
            step = BLOCK * 4 * 5
            for a in range(0, len(self.data), step):
                if self.done.is_set():
                    break
                self.proc.stdin.write(self.data[a:a + step])
                self.position_s = a / 4 / SR
            self.proc.stdin.close()
            rc = self.proc.wait()
            if rc not in (0, -15) and not self.done.is_set():
                err = self.proc.stderr.read().decode(errors="replace") if self.proc.stderr else ""
                self.error = f"pw-cat exited {rc}: {err.strip()[:300]}"
        except (BrokenPipeError, OSError) as e:
            if not self.done.is_set():
                self.error = f"pw-cat: {e}"
        finally:
            self.done.set()

    def _halt(self):
        if self.proc.poll() is None:
            self.proc.terminate()


class PipeWireBackend(AudioBackend):
    name = "pipewire"

    def __init__(self, pw_cat: str = "pw-cat", pw_dump: str = "pw-dump", latency: str = "40ms"):
        self.pw_cat, self.pw_dump, self.latency = pw_cat, pw_dump, latency
        self._cache: tuple[list[Device], list[Device]] | None = None
        self._raw: bool | None = None

    def refresh(self) -> None:
        out = subprocess.run([self.pw_dump], capture_output=True, text=True, timeout=10)
        if out.returncode != 0:
            raise RuntimeError(f"pw-dump failed: {out.stderr.strip()[:300]}")
        self._cache = parse_dump(json.loads(out.stdout or "[]"))

    def _lists(self):
        if self._cache is None:
            self.refresh()
        assert self._cache is not None
        return self._cache

    def inputs(self) -> list[Device]:
        return list(self._lists()[0])

    def outputs(self) -> list[Device]:
        return list(self._lists()[1])

    def _common(self) -> list[str]:
        if self._raw is None:
            self._raw = takes_raw(self.pw_cat)
        return (["--raw"] if self._raw else []) + [
            "--rate",
            str(SR),
            "--channels",
            "1",
            "--format",
            "f32",
            "--latency",
            self.latency,
        ]

    def capture_cmd(self, device: Device | None) -> list[str]:
        props = "node.name=nascosto-studio-in"
        cmd = [self.pw_cat, "--record"] + self._common()
        if device is not None:
            if device.extra.get("monitor"):
                cmd += ["--target", device.id.split(":", 1)[1]]
                props += " stream.capture.sink=true"
            else:
                cmd += ["--target", device.id]
        return cmd + ["-P", "{ " + props + " }", "-"]

    def play_cmd(self, device: Device | None) -> list[str]:
        cmd = [self.pw_cat, "--playback"] + self._common()
        if device is not None:
            cmd += ["--target", device.id]
        return cmd + ["-P", "{ node.name=nascosto-studio-out }", "-"]

    def capture(self, device: Device | None, on_block: Callable[[np.ndarray], None] | None = None) -> Capture:
        return _PwCapture(self.capture_cmd(device), on_block)

    def play(self, device: Device | None, pcm: np.ndarray, gain_db: float = 0.0) -> Playback:
        return _PwPlayback(self.play_cmd(device), apply_gain(pcm, gain_db))
