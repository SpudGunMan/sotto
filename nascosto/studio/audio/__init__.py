"""Audio backends for Nascosto Studio. SPDX-License-Identifier: MIT"""
from __future__ import annotations

from .base import SR, AudioBackend, Capture, Device, Playback, apply_gain
from .loopback import LoopbackBackend, corpus_clips
from .pipewire import PipeWireBackend

BACKENDS = (
    "pipewire",
    "loopback",
    "sounddevice",
)


def available_backends() -> list[str]:
    from . import pipewire, sounddev
    out = []
    if pipewire.available():
        out.append("pipewire")
    out.append("loopback")
    if sounddev.available():
        out.append("sounddevice")
    return out


def make_backend(name: str, channel_config=None, realtime: bool = True) -> AudioBackend:
    if name == "pipewire":
        return PipeWireBackend()
    if name == "loopback":
        return LoopbackBackend(channel_config, realtime=realtime)
    if name == "sounddevice":
        from .sounddev import SoundDeviceBackend
        return SoundDeviceBackend()
    raise ValueError(f"unknown audio backend {name!r}; one of {BACKENDS}")


__all__ = [
    "AudioBackend",
    "BACKENDS",
    "Capture",
    "Device",
    "LoopbackBackend",
    "PipeWireBackend",
    "Playback",
    "SR",
    "apply_gain",
    "available_backends",
    "corpus_clips",
    "make_backend",
]
