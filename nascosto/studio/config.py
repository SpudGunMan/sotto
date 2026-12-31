"""Studio settings, kept as JSON under the user's config folder. SPDX-License-Identifier: MIT

Transmit is never switched on from a saved file: `tx_enabled` always starts False, so the
operator turns it on by hand each session.
"""
from __future__ import annotations

import json
import os
from dataclasses import asdict, dataclass, field, fields
from typing import Any


def config_dir() -> str:
    base = os.environ.get("XDG_CONFIG_HOME") or os.path.join(os.path.expanduser("~"), ".config")
    return os.path.join(base, "nascosto-studio")


def data_dir() -> str:
    base = os.environ.get("XDG_DATA_HOME") or os.path.join(os.path.expanduser("~"), ".local", "share")
    return os.path.join(base, "nascosto-studio")


@dataclass
class AudioSettings:
    backend: str = "pipewire"            # "pipewire", "loopback" or "sounddevice"
    mic: str = ""                        # device ids within the backend; "" = backend default
    tx_out: str = ""                     # where marked audio goes to the transmitter (IC-7100 USB codec)
    rx_in: str = ""                      # where received audio comes from (IC-7100 USB codec)
    monitor_out: str = ""                # speakers or headphones for reviewing takes
    tx_gain_db: float = -6.0             # applied to marked audio on its way to the radio
    monitor_gain_db: float = 0.0


@dataclass
class PttSettings:
    kind: str = "none"                   # "none" or "rigctl"
    host: str = "127.0.0.1"
    port: int = 4532                     # rigctld's default
    ptt_value: int = 1                   # rigctl T argument: 1 = PTT on, 2 = mic, 3 = data (rig dependent)
    lead_in_ms: int = 300                # keyed silence before the audio (relays, ALC settle)
    tail_ms: int = 200                   # after the audio, before unkeying
    max_tx_s: float = 120.0              # watchdog: unkey whatever happens
    allow_any_frequency: bool = False    # False: refuse to key outside the amateur bands
    tx_enabled: bool = False             # never saved as True


@dataclass
class CodecSettings:
    kind: str = "auto"                   # "auto" (pipeline if present, else stand-in), "pipeline", "standin", "passthrough"
    phonemes: str = "text"               # stand-in: "text" (typed words), "c1" (C1's recognizer), "pattern" (test bytes)
    text: str = ""                       # what was said, for phonemes="text"
    c1_model_dir: str = ""               # folder of C1's model for phonemes="c1"
    prep: bool = True                    # compress and level the voice before marking (pipeline/voice_prep.py)
    neural: bool = True                  # rebuild it with the neural voice, once it has been fetched (voice.py)
    synth: bool = True                   # run C6 on receive (slowest step)


@dataclass
class ChannelSettings:
    """C4 settings for the loopback backend and the Simulate button."""
    snr_db: float = 3.0
    cfo_hz: float = 20.0
    filter_preset: str = "ssb_crystal8"
    fading_profile: str = "none"
    seed: int = 1


@dataclass
class Settings:
    audio: AudioSettings = field(default_factory=AudioSettings)
    ptt: PttSettings = field(default_factory=PttSettings)
    codec: CodecSettings = field(default_factory=CodecSettings)
    channel: ChannelSettings = field(default_factory=ChannelSettings)
    capture_rx_during_send: bool = True  # record rx_in while sending (loopback and full-duplex tests)
    decode_pace: float = 1.0             # the last decode's time over decode_guess_s, for the Decode button's fill
    hold_to_record: bool = True          # push to record: hold the button (or space); else click to toggle

    def to_dict(self) -> dict[str, Any]:
        d = asdict(self)
        d["ptt"]["tx_enabled"] = False
        return d

    @classmethod
    def from_dict(cls, d: dict[str, Any]) -> Settings:
        def build(kind, src):
            names = {f.name for f in fields(kind)}
            return kind(**{k: v for k, v in (src or {}).items() if k in names})
        s = cls(
            audio=build(AudioSettings, d.get("audio")),
            ptt=build(PttSettings, d.get("ptt")),
            codec=build(CodecSettings, d.get("codec")),
            channel=build(ChannelSettings, d.get("channel")),
        )
        for k in ("capture_rx_during_send", "hold_to_record"):
            if k in d:
                setattr(s, k, bool(d[k]))
        s.decode_pace = min(20.0, max(0.05, float(d.get("decode_pace", 1.0))))
        s.ptt.tx_enabled = False
        return s


def decode_guess_s(take_s: float) -> float:
    """About how long the pipeline takes to decode, measured on 4 cloud cores with 4 to 24 s takes."""
    return 3.5 + 0.8 * take_s


def settings_path() -> str:
    return os.path.join(config_dir(), "settings.json")


def load(path: str | None = None) -> Settings:
    path = path or settings_path()
    try:
        with open(path, encoding="utf-8") as f:
            return Settings.from_dict(json.load(f))
    except (OSError, ValueError, TypeError):
        return Settings()


def save(s: Settings, path: str | None = None) -> None:
    path = path or settings_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(s.to_dict(), f, indent=2, sort_keys=True)
    os.replace(tmp, path)
