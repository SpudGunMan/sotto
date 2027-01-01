"""One take at a time, for programs: transmit() marks a voice, receive() reads one. SPDX-License-Identifier: MIT"""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Sequence

import numpy as np

from nascosto.c6_neural import NeuralVoice
from nascosto.c6_synth import HybridSynth
from nascosto.c6_synth import analysis as A
from nascosto.c7_eval.metrics import resample
from nascosto.contracts import SAMPLE_RATE_HZ, AnalogCue, DecodedBlock, PhonemeEvent

from .link import PipelineConfig, Receiver, Transmitter, runs_from_blocks


@dataclass
class Marked:
    marked: np.ndarray              # float32, 16 kHz, as long as the voice
    payload: bytes                  # what went out
    events: list[PhonemeEvent]      # what the recognizer heard
    info: dict[str, Any] = field(default_factory=dict)


@dataclass
class Boosted:
    boosted: np.ndarray             # float32, 16 kHz, as long as the audio
    blocks: list[DecodedBlock]      # those that arrived: C2 can't tell how many it missed
    events: list[PhonemeEvent]      # timed against the audio
    cues: list[AnalogCue]
    info: dict[str, Any] = field(default_factory=dict)
    synth: np.ndarray | None = None # the synthetic voice by itself, as long as the audio; None when no message came


def _mono16k(pcm, sr) -> np.ndarray:
    pcm = np.asarray(pcm, float)
    if pcm.ndim != 1:
        raise ValueError("expected mono samples")
    return pcm if sr == SAMPLE_RATE_HZ else resample(pcm, sr, SAMPLE_RATE_HZ)


def transmit(pcm: np.ndarray, sr: int = SAMPLE_RATE_HZ, *, frontend=None, events: Sequence[PhonemeEvent] | None = None,
             cfg: PipelineConfig | None = None, lm=None) -> Marked:
    """Give a frontend (C1's SpeechFrontend(open_recognizer(folder)); keep it, loading takes a while) or ready events."""
    cfg = cfg or PipelineConfig()
    s = Transmitter(frontend, cfg, lm=lm).send(_mono16k(pcm, sr), events=events)
    payload = b"".join(s.packets[:s.n_sent])
    return Marked(s.pcm.astype(np.float32), payload, s.events, {
        "mode": cfg.carriers,
        "payload_bytes": len(payload),
        "bit_rate": 8 * len(payload) / s.seconds,
        "blocks": s.n_sent,
        "blocks_dropped": len(s.packets) - s.n_sent,        # no room for them
        "spans": s.spans,                                   # 32 ms slots each block takes
    })


def receive(audio: np.ndarray, sr: int = SAMPLE_RATE_HZ, *, cfg: PipelineConfig | None = None,
            starts_at_s: float = 0.0, synth: bool = False, voice: NeuralVoice | None = None, lm=None) -> Boosted:
    """starts_at_s: where in the audio the message starts, to within 1 s. Words land 2 s off otherwise.
    synth: make the synthetic voice even when the signal is too strong for boosted to use it.
    voice: c6_neural.NeuralVoice(folder); keep it, loading takes a while. Without one, C6's own synthesizer speaks.
    lm: c1_phoneme.NeuralWordLM(folder); must match transmit()."""
    pcm = _mono16k(audio, sr).astype(np.float32)
    got = Receiver(cfg, starts_at_s=starts_at_s, voice=voice, lm=lm).receive(pcm, synth=synth)
    h = got.heard
    ok = [b for b in h.blocks if b.crc_ok]
    return Boosted(got.pcm, ok, got.events, h.cues, {
        "locked": h.locked,
        "df_hz": h.df_hz,
        "snr_db": float(np.median(HybridSynth().long_term_snr(h.cues, A.n_frames(len(pcm))))),
        "blocks_ok": len(ok),
        "whole": h.whole,
        "spoken": got.spoken,                               # if not, boosted is the audio as it came: not whole, or strong
        "gaps": max(0, len(runs_from_blocks(ok)) - 1),      # places where blocks are missing between good ones
        "starts_at_s": h.shift_ms / 1000,
    }, got.synth)
