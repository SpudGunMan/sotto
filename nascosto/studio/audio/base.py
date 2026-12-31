"""What every audio backend offers: devices, capture and playback, all mono float32 at 16 kHz.
Backends resample to and from the device's own rate. SPDX-License-Identifier: MIT"""
from __future__ import annotations

import threading
from dataclasses import dataclass, field
from typing import Any, Callable

import numpy as np

from .. import SAMPLE_RATE_HZ

SR = SAMPLE_RATE_HZ
MAX_CAPTURE_S = 600.0                    # a capture keeps at most this much, then drops the oldest


@dataclass(frozen=True)
class Device:
    id: str                              # what the backend needs to open it
    label: str                           # what the operator sees
    kind: str                            # "input" or "output"
    backend: str
    extra: dict[str, Any] = field(default_factory=dict, compare=False, hash=False)


class Capture:
    """Collects blocks from a backend thread. on_block(block) runs on that thread."""

    def __init__(self, on_block: Callable[[np.ndarray], None] | None = None,
                 max_s: float = MAX_CAPTURE_S):
        self.on_block = on_block
        self._blocks: list[np.ndarray] = []
        self._n = 0
        self._max = int(max_s * SR)
        self._lock = threading.Lock()
        self.error: str | None = None
        self.bad_samples = 0             # NaN or infinite samples replaced by silence
        self.peak = 0.0                  # of the latest block, for a level meter
        self.running = True

    def push(self, block: np.ndarray) -> None:
        block = np.asarray(block, np.float32).reshape(-1)
        if not len(block):
            return
        if not np.isfinite(block).all():   # never let a bad sample into a take
            self.bad_samples += int(np.count_nonzero(~np.isfinite(block)))
            block = np.nan_to_num(block, nan=0.0, posinf=0.0, neginf=0.0)
        with self._lock:
            self._blocks.append(block)
            self._n += len(block)
            while self._n > self._max and len(self._blocks) > 1:
                self._n -= len(self._blocks.pop(0))
            self.peak = float(np.max(np.abs(block)))
        if self.on_block is not None:
            try:
                self.on_block(block)
            except Exception:              # a meter callback must never stop the capture
                pass

    def samples(self) -> np.ndarray:
        with self._lock:
            return np.concatenate(self._blocks) if self._blocks else np.zeros(0, np.float32)

    @property
    def seconds(self) -> float:
        return self._n / SR

    def _halt(self) -> None:             # the backend's own shutdown
        pass

    def stop(self) -> np.ndarray:
        if self.running:
            self.running = False
            self._halt()
        return self.samples()


class Playback:
    """A sound being played. done is set when the device has finished (or stop() was called)."""

    def __init__(self, seconds: float):
        self.seconds = seconds
        self.done = threading.Event()
        self.error: str | None = None
        self.position_s = 0.0
        self.offset_s = 0.0              # silence the device adds before the sound (loopback padding)

    def wait(self, timeout: float | None = None) -> bool:
        return self.done.wait(timeout)

    def _halt(self) -> None:
        pass

    def stop(self) -> None:
        if not self.done.is_set():
            self._halt()
            self.done.set()


class AudioBackend:
    name = "base"

    def inputs(self) -> list[Device]:
        raise NotImplementedError

    def outputs(self) -> list[Device]:
        raise NotImplementedError

    def capture(self, device: Device | None, on_block: Callable[[np.ndarray], None] | None = None) -> Capture:
        raise NotImplementedError

    def play(self, device: Device | None, pcm: np.ndarray, gain_db: float = 0.0) -> Playback:
        raise NotImplementedError

    def find(self, device_id: str, kind: str) -> Device | None:
        """The device with this id, or None for "" (the backend's default) or one that's gone."""
        if not device_id:
            return None
        for d in self.inputs() if kind == "input" else self.outputs():
            if d.id == device_id:
                return d
        return None

    def close(self) -> None:
        pass


def apply_gain(pcm: np.ndarray, gain_db: float) -> np.ndarray:
    """Gain then a hard limit at full scale (the radio's ALC does the rest)."""
    y = np.asarray(pcm, np.float32) * np.float32(10 ** (gain_db / 20))
    return np.clip(y, -1.0, 1.0)
