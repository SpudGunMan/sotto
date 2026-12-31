"""An in-process loopback: what is played to the loopback transmitter comes out of the loopback
receiver, through C4's HF SSB channel when a channel is set. SPDX-License-Identifier: MIT

Devices:
    output "loopback:tx"        the transmitter: through the channel to "loopback:rx"
    output "loopback:null"      plays nowhere (review playback in a headless test)
    input  "loopback:rx"        the receiver: channel output, and the channel's static in between
    input  "loopback:clip:<id>" a corpus clip (nascosto/data/corpus_manifest.json) as if it were a mic

With realtime=True everything runs at the speed of sound, as a real device would, so the session's
push to talk timing is exercised. With realtime=False (tests) playback finishes at once and captures
deliver only what was sent.
"""
from __future__ import annotations

import json
import os
import threading
import time
from collections import deque
from typing import Callable

import numpy as np

from .base import SR, AudioBackend, Capture, Device, Playback, apply_gain

BLOCK = 320
PAD_S = 0.25                            # static before and after each transmission through C4
FLOOR_DBFS = -70.0                      # the receiver's own hiss with no channel set
NASCOSTO = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
MANIFEST = os.path.join(NASCOSTO, "data", "corpus_manifest.json")


def corpus_clips() -> list[tuple[str, str]]:
    """(clip id, absolute path) for each manifest clip whose file exists."""
    try:
        with open(MANIFEST, encoding="utf-8") as f:
            man = json.load(f)
    except (OSError, ValueError):
        return []
    out = []
    for c in man.get("clips", []):
        p = os.path.normpath(os.path.join(os.path.dirname(MANIFEST), c["path"]))
        if os.path.exists(p):
            out.append((c["id"], p))
    return out


class _Air:
    """What the loopback receiver will hear next."""

    def __init__(self):
        self.q: deque[np.ndarray] = deque()
        self.lock = threading.Lock()
        self.noise_sigma = 10 ** (FLOOR_DBFS / 20)
        self.rng = np.random.default_rng(12345)
        self._bp = None

    def put(self, x: np.ndarray) -> None:
        with self.lock:
            for a in range(0, len(x), BLOCK):
                self.q.append(x[a:a + BLOCK])

    def clear(self) -> None:
        with self.lock:
            self.q.clear()

    def take(self, fill: bool) -> np.ndarray | None:
        with self.lock:
            if self.q:
                return self.q.popleft()
        return self.floor(BLOCK) if fill else None

    def floor(self, n: int) -> np.ndarray:
        w = self.rng.normal(0.0, 1.0, n + 256)
        try:
            from scipy.signal import butter, sosfilt
            if self._bp is None:
                self._bp = butter(6, [300, 2700], "bandpass", fs=SR, output="sos")
            w = sosfilt(self._bp, w)
            w = w / max(np.std(w), 1e-9)
        except ImportError:
            pass
        return (w[256:] * self.noise_sigma).astype(np.float32)


class _LoopCapture(Capture):
    def __init__(self, source: Callable[[], np.ndarray | None], on_block, realtime: bool):
        super().__init__(on_block)
        self.source, self.realtime = source, realtime
        self.thread = threading.Thread(target=self._run, daemon=True)
        self.thread.start()

    def _run(self):
        t0 = time.monotonic()
        n = 0
        while self.running:
            b = self.source()
            if b is None:
                if not self.realtime:
                    time.sleep(0.002)
                    continue
                b = np.zeros(BLOCK, np.float32)
            self.push(b)
            n += len(b)
            if self.realtime:
                lag = t0 + n / SR - time.monotonic()
                if lag > 0:
                    time.sleep(lag)

    def _halt(self):
        self.thread.join(2)
        if not self.realtime:            # tests: hand over whatever was sent and not read yet
            while (b := self.source()) is not None:
                self.push(b)


class _LoopPlayback(Playback):
    def __init__(self, seconds: float, realtime: bool, on_stop: Callable[[], None]):
        super().__init__(seconds)
        self.on_stop = on_stop
        if realtime:
            threading.Thread(target=self._run, daemon=True).start()
        else:
            self.position_s = seconds
            self.done.set()

    def _run(self):
        t0 = time.monotonic()
        while not self.done.is_set():
            self.position_s = time.monotonic() - t0
            if self.position_s >= self.seconds:
                break
            time.sleep(0.01)
        self.done.set()

    def _halt(self):
        self.on_stop()


class LoopbackBackend(AudioBackend):
    name = "loopback"

    def __init__(self, channel_config: Callable[[], object] | None = None, realtime: bool = True):
        """channel_config() returns a contracts.ChannelConfig (or None for a clean wire); it is
        read at each transmission, so a GUI can change it between sends."""
        self.channel_config = channel_config
        self.realtime = realtime
        self.air = _Air()
        self.last_tx: np.ndarray | None = None          # what the channel put on the air last

    def inputs(self) -> list[Device]:
        devs = [Device("loopback:rx", "Loopback receiver (after the HF channel)", "input", self.name)]
        for cid, path in corpus_clips():
            devs.append(Device(f"loopback:clip:{cid}", f"Test speech: {cid}", "input", self.name,
                               {"path": path}))
        return devs

    def outputs(self) -> list[Device]:
        return [
            Device("loopback:tx", "Loopback transmitter (into the HF channel)", "output", self.name),
            Device("loopback:null", "Nowhere (silent review)", "output", self.name),
        ]

    # ------------------------------------------------------------ channel
    def through_channel(self, pcm: np.ndarray) -> np.ndarray:
        cfg = self.channel_config() if self.channel_config else None
        pad = np.zeros(int(PAD_S * SR), np.float32)
        x = np.concatenate([pad, np.asarray(pcm, np.float32), pad])
        if cfg is None:
            return x
        from nascosto.c4_channel import HfSsbChannel
        parts = HfSsbChannel(snr_ref="active").apply_parts(x, cfg)
        noise = parts.get("rx_noise")
        if noise is not None and len(noise):
            self.air.noise_sigma = max(float(np.std(noise)), 1e-6)
        return np.asarray(parts["out"], np.float32)

    # ------------------------------------------------------------ backend
    def capture(self, device: Device | None, on_block=None) -> Capture:
        dev_id = device.id if device is not None else "loopback:rx"
        if dev_id.startswith("loopback:clip:"):
            from ..take import Take
            path = device.extra.get("path") if device is not None else None
            if not path:
                path = dict(corpus_clips()).get(dev_id.split(":", 2)[2])
            clip = Take.load(path).pcm if path else np.zeros(0, np.float32)
            blocks = deque(clip[a:a + BLOCK] for a in range(0, len(clip), BLOCK))

            def src():
                if blocks:
                    return blocks.popleft()
                return None
            return _LoopCapture(src, on_block, self.realtime)
        self.air.clear()
        self.air.floor(BLOCK)            # its first call loads scipy: done late, sent audio landed up to 0.5 s early
        return _LoopCapture(lambda: self.air.take(self.realtime), on_block, self.realtime)

    def play(self, device: Device | None, pcm: np.ndarray, gain_db: float = 0.0) -> Playback:
        y = apply_gain(pcm, gain_db)
        dev_id = device.id if device is not None else "loopback:null"
        if dev_id == "loopback:tx":
            heard = self.through_channel(y)
            self.last_tx = heard
            self.air.put(heard)
            pb = _LoopPlayback(len(heard) / SR, self.realtime, self.air.clear)
            pb.offset_s = PAD_S
            return pb
        return _LoopPlayback(len(y) / SR, self.realtime, lambda: None)
