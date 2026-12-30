"""PortAudio through the sounddevice package: a fallback where PipeWire's tools aren't there
(PortAudio reaches PipeWire through its ALSA or Pulse layer anyway). SPDX-License-Identifier: MIT"""
from __future__ import annotations

import threading
from typing import Callable

import numpy as np

from ..take import resample
from .base import SR, AudioBackend, Capture, Device, Playback, apply_gain


def available() -> bool:
    try:
        import sounddevice  # noqa: F401
        return True
    except (ImportError, OSError):
        return False


class _SdCapture(Capture):
    def __init__(self, sd, index, rate, on_block):
        super().__init__(on_block)
        self.rate = rate

        def cb(indata, frames, t, status):
            x = indata[:, 0].astype(np.float32)
            self.push(resample(x, rate, SR) if rate != SR else x)
        self.stream = sd.InputStream(device=index, channels=1, samplerate=rate, dtype="float32",
                                     callback=cb, blocksize=int(rate * 0.02))
        self.stream.start()

    def _halt(self):
        self.stream.stop()
        self.stream.close()


class _SdPlayback(Playback):
    def __init__(self, sd, index, rate, pcm):
        super().__init__(len(pcm) / SR)
        self.sd = sd
        y = resample(pcm, SR, rate) if rate != SR else pcm
        self.stream = sd.OutputStream(device=index, channels=1, samplerate=rate, dtype="float32")
        self.y = y
        threading.Thread(target=self._run, daemon=True).start()

    def _run(self):
        try:
            self.stream.start()
            step = 1024
            for a in range(0, len(self.y), step):
                if self.done.is_set():
                    break
                self.stream.write(self.y[a:a + step].reshape(-1, 1))
                self.position_s = a / len(self.y) * self.seconds if len(self.y) else 0.0
            self.stream.stop()
            self.stream.close()
        except Exception as e:  # PortAudio errors surface here
            self.error = f"sounddevice: {e}"
        finally:
            self.done.set()

    def _halt(self):
        try:
            self.stream.abort()
        except Exception:
            pass


class SoundDeviceBackend(AudioBackend):
    name = "sounddevice"

    def __init__(self):
        import sounddevice as sd
        self.sd = sd

    def _devices(self, kind: str) -> list[Device]:
        out = []
        for i, d in enumerate(self.sd.query_devices()):
            ch = d["max_input_channels"] if kind == "input" else d["max_output_channels"]
            if ch > 0:
                out.append(Device(str(i), d["name"], kind, self.name,
                                  {"index": i, "rate": int(d["default_samplerate"])}))
        return out

    def inputs(self) -> list[Device]:
        return self._devices("input")

    def outputs(self) -> list[Device]:
        return self._devices("output")

    def _open(self, device: Device | None, kind: str):
        if device is None:
            info = self.sd.query_devices(kind=kind)
            return None, int(info["default_samplerate"])
        return device.extra["index"], device.extra["rate"]

    def capture(self, device: Device | None, on_block: Callable[[np.ndarray], None] | None = None) -> Capture:
        index, rate = self._open(device, "input")
        return _SdCapture(self.sd, index, rate, on_block)

    def play(self, device: Device | None, pcm: np.ndarray, gain_db: float = 0.0) -> Playback:
        index, rate = self._open(device, "output")
        return _SdPlayback(self.sd, index, rate, apply_gain(pcm, gain_db))
