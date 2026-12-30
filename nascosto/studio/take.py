"""A take: one stretch of mono 16 kHz audio with a name and notes. SPDX-License-Identifier: MIT"""
from __future__ import annotations

import time
import wave
from dataclasses import dataclass, field
from typing import Any

import numpy as np

from . import SAMPLE_RATE_HZ


@dataclass
class Take:
    pcm: np.ndarray                       # float32 mono at 16 kHz, nominally in [-1, 1]
    name: str = ""
    info: dict[str, Any] = field(default_factory=dict)
    created: float = field(default_factory=time.time)

    def __post_init__(self):
        self.pcm = np.ascontiguousarray(np.asarray(self.pcm, np.float32).reshape(-1))
        if not np.isfinite(self.pcm).all():
            self.pcm = np.nan_to_num(self.pcm, nan=0.0, posinf=0.0, neginf=0.0)

    @property
    def seconds(self) -> float:
        return len(self.pcm) / SAMPLE_RATE_HZ

    @property
    def peak(self) -> float:
        return float(np.max(np.abs(self.pcm))) if len(self.pcm) else 0.0

    @property
    def rms_dbfs(self) -> float:
        if not len(self.pcm):
            return -120.0
        r = float(np.sqrt(np.mean(self.pcm.astype(np.float64) ** 2)))
        return 20 * np.log10(max(r, 1e-6))

    def save_wav(self, path: str) -> None:
        """16-bit PCM WAV, 16 kHz mono (no extra dependency)."""
        q = np.clip(np.round(self.pcm * 32767.0), -32768, 32767).astype("<i2")
        with wave.open(path, "wb") as w:
            w.setnchannels(1)
            w.setsampwidth(2)
            w.setframerate(SAMPLE_RATE_HZ)
            w.writeframes(q.tobytes())

    @classmethod
    def load(cls, path: str, name: str | None = None) -> Take:
        """Any file soundfile reads (WAV, FLAC, OGG), or WAV without it; mixed to mono, resampled
        to 16 kHz."""
        try:
            import soundfile as sf
            x, sr = sf.read(path, dtype="float32", always_2d=True)
            x = x.mean(axis=1)
        except ImportError:
            with wave.open(path, "rb") as w:
                sr, ch, width = w.getframerate(), w.getnchannels(), w.getsampwidth()
                raw = w.readframes(w.getnframes())
            if width != 2:
                raise ValueError("without soundfile only 16-bit WAV can be read")
            x = np.frombuffer(raw, "<i2").astype(np.float32).reshape(-1, ch).mean(axis=1) / 32768.0
        return cls(resample(x, sr, SAMPLE_RATE_HZ), name or path.rsplit("/", 1)[-1], {"source": path})


def resample(x: np.ndarray, sr_in: int, sr_out: int) -> np.ndarray:
    """Polyphase resampling with scipy when it is there, else linear interpolation."""
    x = np.asarray(x, np.float32)
    if sr_in == sr_out or not len(x):
        return x
    try:
        from math import gcd

        from scipy.signal import resample_poly
        g = gcd(int(sr_in), int(sr_out))
        return resample_poly(x, sr_out // g, sr_in // g).astype(np.float32)
    except ImportError:
        n = int(round(len(x) * sr_out / sr_in))
        t = np.arange(n) * (sr_in / sr_out)
        return np.interp(t, np.arange(len(x)), x).astype(np.float32)


def envelope(pcm: np.ndarray, columns: int) -> tuple[np.ndarray, np.ndarray]:
    """Min and max of pcm in `columns` equal bins, for drawing a waveform."""
    n = len(pcm)
    if n == 0:
        z = np.zeros(max(1, int(columns)), np.float32)
        return z, z
    columns = max(1, min(int(columns), n))      # never more bins than samples
    edges = np.linspace(0, n, columns + 1).astype(int)
    lo = np.minimum.reduceat(pcm, edges[:-1])
    hi = np.maximum.reduceat(pcm, edges[:-1])
    return lo.astype(np.float32), hi.astype(np.float32)
