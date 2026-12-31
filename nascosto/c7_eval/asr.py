"""Pluggable speech recognisers for C7's WER. SPDX-License-Identifier: MIT

An ASR backend is any object with transcribe(pcm16k: np.ndarray) -> str. get_asr(spec) builds one:

    "none"                     no ASR: WER fields stay None
    "whisper:<model>"          openai-whisper (pip install openai-whisper), e.g. whisper:base.en
    "faster-whisper:<model>"   faster-whisper (pip install faster-whisper), e.g. faster-whisper:small.en
    "parakeet:<folder>"        NVIDIA Parakeet-TDT 0.6B v2, int8 (pip install sherpa-onnx). The folder is what
                               sherpa-onnx-nemo-parakeet-tdt-0.6b-v2-int8.tar.bz2 unpacks to, from
                               github.com/k2-fsa/sherpa-onnx releases, tag asr-models

Both Whisper backends decode greedily at temperature 0 on the CPU in float32, without carrying
text between windows, so a transcript depends only on the audio. Results are cached by a hash
of the audio, so re-scoring the same clip costs nothing.
"""
from __future__ import annotations

import hashlib
import os
from typing import Protocol, runtime_checkable

import numpy as np


@runtime_checkable
class Asr(Protocol):
    name: str

    def transcribe(self, pcm16k: np.ndarray) -> str:
        ...


class _Cached:
    def __init__(self, name: str):
        self.name = name
        self._cache: dict[str, str] = {}

    def transcribe(self, pcm16k: np.ndarray) -> str:
        x = np.ascontiguousarray(np.asarray(pcm16k, np.float32))
        key = hashlib.sha1(x.tobytes()).hexdigest()
        if key not in self._cache:
            self._cache[key] = self._run(x).strip()
        return self._cache[key]

    def _run(self, x: np.ndarray) -> str:  # pragma: no cover - overridden
        raise NotImplementedError


class WhisperAsr(_Cached):
    def __init__(self, model: str = "base.en"):
        super().__init__(f"whisper:{model}")
        import whisper  # openai-whisper
        self._model = whisper.load_model(model, device="cpu")

    def _run(self, x: np.ndarray) -> str:
        r = self._model.transcribe(x, language="en", temperature=0.0, fp16=False,
                                   condition_on_previous_text=False)
        return r["text"]


class FasterWhisperAsr(_Cached):
    def __init__(self, model: str = "base.en"):
        super().__init__(f"faster-whisper:{model}")
        from faster_whisper import WhisperModel
        self._model = WhisperModel(model, device="cpu", compute_type="float32")

    def _run(self, x: np.ndarray) -> str:
        segs, _ = self._model.transcribe(x, language="en", temperature=0.0, beam_size=1,
                                         condition_on_previous_text=False)
        return " ".join(s.text for s in segs)


class ParakeetAsr(_Cached):
    """The recognizer C6's gate uses. It needs no Hugging Face download."""

    def __init__(self, folder: str, threads: int = 1):
        super().__init__("parakeet:" + os.path.basename(os.path.normpath(folder)))
        import sherpa_onnx
        self._rec = sherpa_onnx.OfflineRecognizer.from_transducer(
            encoder=os.path.join(folder, "encoder.int8.onnx"),
            decoder=os.path.join(folder, "decoder.int8.onnx"),
            joiner=os.path.join(folder, "joiner.int8.onnx"),
            tokens=os.path.join(folder, "tokens.txt"),
            model_type="nemo_transducer",
            num_threads=threads,
        )

    def _run(self, x: np.ndarray) -> str:
        s = self._rec.create_stream()
        s.accept_waveform(16000, x)
        self._rec.decode_stream(s)
        return s.result.text


def get_asr(spec: str | None) -> Asr | None:
    if spec in (None, "", "none"):
        return None
    kind, _, model = spec.partition(":")
    if kind == "whisper":
        return WhisperAsr(model or "base.en")
    if kind == "faster-whisper":
        return FasterWhisperAsr(model or "base.en")
    if kind == "parakeet":
        return ParakeetAsr(model)
    raise ValueError(f"unknown ASR spec {spec!r}: use none, parakeet:<folder>, whisper:<model> or "
                     f"faster-whisper:<model>")
