"""Encode and decode one take. SPDX-License-Identifier: MIT

Three codecs share one shape (encode(pcm) -> EncodeResult, decode(audio) -> DecodeResult):

- PipelineCodec calls nascosto.pipeline.transmit / receive, the Wave 2 chain, once it exists.
- StandInCodec joins the components itself, as c2_fec/HISS.md shows: words (typed, or heard by C1's
  recognizer) packed by C1's WordCodec into 8-byte packets, one per C2 HissFec block, sent on C3's
  hiss and Mode H at once; C5 reads both, C2 decodes, C1 unpacks, C6 rebuilds the voice.
- PassthroughCodec changes nothing: to try the audio path and push to talk with no DSP.

"auto" picks the pipeline when it imports, else the stand-in.
"""
from __future__ import annotations

import time
import zlib
from dataclasses import dataclass, field
from typing import Any, Callable, Sequence

import numpy as np

from . import SAMPLE_RATE_HZ, voice as V
from .recognizer import use_packages

SLOT = 512
Progress = Callable[[str], None] | None
CODECS = (
    "auto",
    "pipeline",
    "standin",
    "passthrough",
)


class CodecError(RuntimeError):
    pass


@dataclass
class EncodeResult:
    marked: np.ndarray
    payload: bytes = b""
    events: list = field(default_factory=list)
    info: dict[str, Any] = field(default_factory=dict)


@dataclass
class DecodeResult:
    boosted: np.ndarray | None
    blocks: list = field(default_factory=list)
    events: list = field(default_factory=list)
    words: str = ""
    phonemes: str = ""
    info: dict[str, Any] = field(default_factory=dict)
    synth: np.ndarray | None = None      # the synthesizer by itself, never the received audio


def _say(progress: Progress, msg: str) -> None:
    if progress is not None:
        progress(msg)


def phoneme_string(events: Sequence) -> str:
    """IPA text of PhonemeEvents through SottoTTS's symbol table."""
    try:
        from tts.stts_ref import SYMBOLS
    except ImportError:
        return " ".join(str(e.ph_id) for e in events)
    out = []
    for e in events:
        if 0 <= e.ph_id < len(SYMBOLS) and e.ph_id > 1:
            out.append(SYMBOLS[e.ph_id])
    return "".join(out).strip()


# ---------------------------------------------------------------- passthrough

class PassthroughCodec:
    name = "passthrough"

    def encode(self, pcm: np.ndarray, progress: Progress = None, **_) -> EncodeResult:
        return EncodeResult(np.asarray(pcm, np.float32).copy(), info={"codec": self.name})

    def decode(self, audio: np.ndarray, progress: Progress = None, **_) -> DecodeResult:
        return DecodeResult(np.asarray(audio, np.float32).copy(), info={"codec": self.name})


# ---------------------------------------------------------------- pipeline

def pipeline_available() -> bool:
    try:
        from nascosto import pipeline
    except ImportError:
        return False
    return callable(getattr(pipeline, "transmit", None)) and callable(getattr(pipeline, "receive", None))


def _get(obj, name, default=None):
    if isinstance(obj, dict):
        return obj.get(name, default)
    return getattr(obj, name, default)


class PipelineCodec:
    """nascosto.pipeline.transmit(pcm, sr, frontend=, events=, cfg=) and receive(audio, sr, cfg=,
    starts_at_s=), the Wave 2 chain. Phonemes come from C1's recognizer (kept loaded between takes)
    or from typed words; the test pattern needs the stand-in."""
    name = "pipeline"

    def __init__(self, phonemes: str = "text", text: str = "", c1_model_dir: str = "",
                 carriers: str = "both", prep: bool = True, voice_dir: str | None = None):
        if not pipeline_available():
            raise CodecError("nascosto.pipeline has no transmit/receive yet")
        if phonemes not in ("text", "c1"):
            raise CodecError("the pipeline takes typed words or C1's recognizer, not the test pattern")
        from nascosto import pipeline
        self.p = pipeline
        self.phonemes, self.text, self.c1_model_dir = phonemes, text, c1_model_dir
        cfg_cls = getattr(pipeline, "PipelineConfig", None)
        kw = {} if prep else {"prep": None}
        self.cfg = cfg_cls(carriers=carriers, **kw) if cfg_cls is not None else None
        self.words_codec = self.cfg.codec() if self.cfg is not None else None
        self._frontend = None
        self.voice_dir, self._voice = voice_dir, None       # the neural voice; None: C6's own synthesizer

    def voice(self, progress: Progress = None):
        if self._voice is None and self.voice_dir:
            from nascosto.c6_neural import NeuralVoice
            use_packages()
            _say(progress, "loading the neural voice")
            self._voice = NeuralVoice(self.voice_dir)
        return self._voice

    def frontend(self, progress: Progress = None):
        if self._frontend is None:
            if not self.c1_model_dir:
                raise CodecError("C1's recognizer isn't here yet: press 'Get the recognizer'")
            from nascosto.c1_phoneme import SpeechFrontend, open_recognizer
            use_packages()
            _say(progress, "loading C1's recognizer")
            self._frontend = SpeechFrontend(open_recognizer(self.c1_model_dir))
        return self._frontend

    def encode(self, pcm: np.ndarray, progress: Progress = None, text: str | None = None, **_) -> EncodeResult:
        t0 = time.monotonic()
        pcm = np.asarray(pcm, np.float32)
        kw: dict[str, Any] = {}
        if self.cfg is not None:
            kw["cfg"] = self.cfg
        if self.phonemes == "c1":
            kw["frontend"] = self.frontend(progress)
            _say(progress, "pipeline: hearing phonemes and marking the voice")
        else:
            said = self.text if text is None else text
            if not said.strip():
                raise CodecError("type what was said, or pick C1's recognizer")
            kw["events"] = text_events(said, pcm, self.words_codec)
            _say(progress, "pipeline: marking the voice")
        r = self.p.transmit(pcm, SAMPLE_RATE_HZ, **kw)
        marked = _get(r, "marked")
        if marked is None:
            raise CodecError("pipeline.transmit gave no marked audio")
        info = dict(_get(r, "info", {}) or {})
        info.update(codec=self.name, phonemes=self.phonemes, seconds=round(len(pcm) / SAMPLE_RATE_HZ, 2),
                    encode_s=round(time.monotonic() - t0, 2))
        payload = bytes(_get(r, "payload", b"") or b"")
        if self.words_codec is not None and payload:
            n = self.words_codec.packet_bytes or len(payload)       # no packet size: the message is one stream
            info["words_sent"] = packet_words(self.words_codec, [payload[k:k + n] for k in range(0, len(payload), n)])
        if info.get("blocks_dropped"):
            info["warning"] = f"{info['blocks_dropped']} packets didn't fit the hidden channel"
        return EncodeResult(np.asarray(marked, np.float32), payload, list(_get(r, "events", []) or []), info)

    def decode(self, audio: np.ndarray, progress: Progress = None, starts_at_s: float = 0.0, **_) -> DecodeResult:
        t0 = time.monotonic()
        kw: dict[str, Any] = {"starts_at_s": float(starts_at_s), "synth": True}
        voice = self.voice(progress)
        if voice is not None:
            kw["voice"] = voice
        _say(progress, "pipeline: reading and rebuilding (about 1.3 s of work per second of audio)")
        if self.cfg is not None:
            kw["cfg"] = self.cfg
        r = self.p.receive(np.asarray(audio, np.float32), SAMPLE_RATE_HZ, **kw)
        boosted = _get(r, "boosted")
        events = list(_get(r, "events", []) or [])
        blocks = list(_get(r, "blocks", []) or [])
        info = dict(_get(r, "info", {}) or {})
        info.update(codec=self.name, voice="neural" if voice is not None else "synthesizer", decode_s=round(time.monotonic() - t0, 2))
        words = ""
        if self.words_codec is not None:
            good = sorted((b for b in blocks if getattr(b, "crc_ok", True)), key=lambda b: b.start_slot)
            parts = [bytes(b.payload) for b in good]
            if not self.words_codec.packet_bytes:                   # pieces of one stream: readable only together
                parts = [b"".join(parts) if parts and info.get("whole") else None]
            words = packet_words(self.words_codec, parts)
        return DecodeResult(None if boosted is None else np.asarray(boosted, np.float32), blocks, events,
                            words, phoneme_string(events), info, _get(r, "synth"))


# ---------------------------------------------------------------- stand-in

class StandInCodec:
    """The components joined by hand, at C2's default hiss layout (8 bytes a 4.1 s block)."""
    name = "standin"

    def __init__(self, phonemes: str = "text", text: str = "", c1_model_dir: str = "",
                 synth: bool = True, pattern_seed: int = 0x4E41):
        if phonemes not in ("text", "c1", "pattern"):
            raise ValueError("phonemes must be 'text', 'c1' or 'pattern'")
        self.phonemes, self.text, self.c1_model_dir = phonemes, text, c1_model_dir
        self.synth, self.pattern_seed = synth, pattern_seed
        from nascosto.c1_phoneme import WordCodec
        from nascosto.c2_fec import HissFec
        self.fec = HissFec()
        self.block_bytes = self.fec.cfg.block_bytes
        self.span = self.fec.cfg.span
        self.words_codec = WordCodec(packet_bytes=self.block_bytes)
        self._recognizer = None

    # ------------------------------------------------------------ what to send
    def pattern(self, n_bytes: int) -> bytes:
        rng = np.random.default_rng(self.pattern_seed)
        return rng.integers(0, 256, n_bytes, dtype=np.uint8).tobytes()

    def _text_packets(self, text: str, pcm: np.ndarray) -> list[bytes]:
        tws, end_ms = text_timed_words(text, pcm)
        return self.words_codec.packets_words(tws, end_ms=end_ms) if tws else []

    def _c1_packets(self, pcm: np.ndarray, progress: Progress) -> tuple[list[bytes], list]:
        from nascosto.c1_phoneme import open_recognizer, recognize
        if not self.c1_model_dir:
            raise CodecError("C1's recognizer isn't here yet: press 'Get the recognizer'")
        if self._recognizer is None:
            use_packages()
            _say(progress, "loading C1's recognizer")
            self._recognizer = open_recognizer(self.c1_model_dir)
        _say(progress, "C1: hearing phonemes")
        self._recognizer.reset()
        events = recognize(self._recognizer, np.asarray(pcm, np.float32))
        return self.words_codec.packets(events), events

    # ------------------------------------------------------------ codec
    def encode(self, pcm: np.ndarray, progress: Progress = None, text: str | None = None, **_) -> EncodeResult:
        from nascosto.c3_wm_tx import BITS_V2, PitchPhaseEmbedder
        t0 = time.monotonic()
        pcm = np.asarray(pcm, np.float32)
        n_slots = len(pcm) // SLOT
        n_blocks = n_slots // self.span
        if n_blocks < 1:
            need = self.span * SLOT / SAMPLE_RATE_HZ
            raise CodecError(f"take is {len(pcm) / SAMPLE_RATE_HZ:.1f} s; one block needs {need:.1f} s")
        events: list = []
        if self.phonemes == "pattern":
            packets = [self.pattern(n_blocks * self.block_bytes)[k * self.block_bytes:(k + 1) * self.block_bytes]
                       for k in range(n_blocks)]
            wanted = len(packets)
        else:
            if self.phonemes == "c1":
                packets, events = self._c1_packets(pcm, progress)
            else:
                said = self.text if text is None else text
                if not said.strip():
                    raise CodecError("type what was said, or pick C1's recognizer or the test pattern")
                packets = self._text_packets(said, pcm)
            wanted = len(packets)
            packets = packets[:n_blocks]
        payload = b"".join(packets)
        _say(progress, "C2: coding blocks")
        hiss = self.fec.encode_hiss(payload, n_slots)
        emb = PitchPhaseEmbedder()
        mask = emb.voiced_mask(pcm)
        modeh = self.fec.encode_slots(payload, mask, BITS_V2)
        _say(progress, "C3: marking the voice")
        marked = emb.embed(pcm, modeh, hiss=hiss)
        marked_slots = list(getattr(emb, "_marked", []) or [])
        secs = len(pcm) / SAMPLE_RATE_HZ
        info = {
            "codec": self.name,
            "phonemes": self.phonemes,
            "blocks_room": n_blocks,
            "packets_wanted": wanted,
            "packets_sent": len(packets),
            "payload_bytes": len(payload),
            "bit_rate_bps": round(len(payload) * 8 / secs, 1),
            "voiced_slots": int(sum(mask)),
            "slots": n_slots,
            "seconds": round(secs, 2),
            "encode_s": round(time.monotonic() - t0, 2),
            "marked_slots": [bool(m) for m in marked_slots],
            "words_sent": self.packet_words(packets),
            "peak": round(float(np.max(np.abs(marked))) if len(marked) else 0.0, 3),
        }
        if wanted > len(packets):
            info["warning"] = (f"only {len(packets)} of {wanted} packets fit: the hidden channel carries "
                               f"{self.block_bytes} bytes every {self.span * SLOT / SAMPLE_RATE_HZ:.1f} s")
        return EncodeResult(marked, payload, events, info)

    def packet_words(self, packets: Sequence[bytes | None]) -> str:
        return packet_words(self.words_codec, packets)

    def decode(self, audio: np.ndarray, progress: Progress = None, starts_at_s: float = 0.0,
               **_) -> DecodeResult:
        from nascosto.c5_wm_rx import WmReceiver
        t0 = time.monotonic()
        x = np.asarray(audio, np.float32)
        if len(x) < SLOT * 8:
            raise CodecError("received take is too short to read")
        _say(progress, "C5: reading the hiss and Mode H")
        rx = WmReceiver()
        hiss_rx, modeh_rx, cues = rx.demodulate_both(x)
        _say(progress, "C2: decoding blocks")
        blocks = self.fec.decode_hiss(hiss_rx, modeh_rx, rx.last_hiss.get("pattern_row"))
        good = [b for b in blocks if b.crc_ok]
        # C2 numbers blocks from where the receiver joined; number them from where the message
        # starts instead (starts_at_s, to within half a block)
        ref = int(round(starts_at_s * SAMPLE_RATE_HZ / SLOT))
        idx = {id(b): max(0, int(round((b.start_slot - ref) / self.span))) for b in good}
        n = max([i + 1 for i in idx.values()] + [max(1, (len(x) // SLOT - ref) // self.span)])
        packets: list[bytes | None] = [None] * n
        for b in good:
            packets[idx[id(b)]] = bytes(b.payload)
        info: dict[str, Any] = {
            "codec": self.name,
            "blocks_ok": len(good),
            "blocks_expected": n,
            "df_hz": round(float(rx.last_hiss.get("df", 0.0) or 0.0), 1),
            "pattern_row": rx.last_hiss.get("pattern_row"),
            "starts_at_s": round(float(starts_at_s), 2),
        }
        snrs = [s.snr_db for s in hiss_rx if np.isfinite(s.snr_db)]
        if snrs:
            info["snr_db_median"] = round(float(np.median(snrs)), 1)
        events: list = []
        words = ""
        if self.phonemes == "pattern":
            want = self.pattern(n * self.block_bytes)
            info["pattern_ok"] = sum(1 for k, p in enumerate(packets)
                                     if p is not None and p == want[k * self.block_bytes:(k + 1) * self.block_bytes])
        else:
            try:
                events = self.words_codec.unpack_packets(packets)
            except Exception as e:
                info["unpack_error"] = f"{type(e).__name__}: {e}"
            words = self.packet_words(packets)
        boosted = alone = None
        if self.synth:
            _say(progress, "C6: rebuilding the voice")
            from nascosto.c6_synth import HybridSynth
            ok = [p is not None for p in packets]
            c6 = HybridSynth()
            boosted = np.asarray(c6.reconstruct(events, cues, x, SAMPLE_RATE_HZ, ok), np.float32)
            if events:
                alone = np.asarray(c6.last["syn"], np.float32)
        info["decode_s"] = round(time.monotonic() - t0, 2)
        return DecodeResult(boosted, blocks, events, words, phoneme_string(events), info, alone)


def text_timed_words(text: str, pcm: np.ndarray):
    """Typed words spread over the take's speech by SottoTTS's expected word lengths:
    (TimedWord list, end in ms)."""
    from nascosto.c1_phoneme.word_codec import (
        TimedWord,
        _expand_text_to_words,
        _expected_word_ms,
        spell_words,
    )
    ws = _expand_text_to_words(text.lower())       # capitals would be read as letters
    a_ms, b_ms = speech_span_ms(pcm)
    if not ws:
        return [], b_ms
    lens = [_expected_word_ms(ph) for ph in spell_words(ws)]
    scale = (b_ms - a_ms) / max(sum(lens), 1)
    t = float(a_ms)
    tws = []
    for w, d in zip(ws, lens):
        tws.append(TimedWord(w, int(t), int(t + d * scale)))
        t += d * scale
    return tws, int(b_ms)


def text_events(text: str, pcm: np.ndarray, words_codec=None) -> list:
    """PhonemeEvents for typed words, by way of C1's WordCodec (what its receiver would rebuild)."""
    if words_codec is None:
        from nascosto.c1_phoneme import WordCodec
        words_codec = WordCodec(packet_bytes=16)
    tws, end_ms = text_timed_words(text, pcm)
    if not tws:
        return []
    if words_codec.packet_bytes:
        return words_codec.unpack_packets(words_codec.packets_words(tws, end_ms=end_ms))
    return words_codec.unpack(words_codec.pack_words(tws, end_ms=end_ms))


def packet_words(words_codec, packets: Sequence[bytes | None]) -> str:
    """The words in each packet ("·" between packets, "…" for a lost one, /phones/ for a word
    spelled out)."""
    out = []
    for p in packets:
        if not p:
            out.append("…")
            continue
        try:
            _, _, words = words_codec._read_units(p)
            out.append(" ".join(w[0] if w[0] else "/" + phoneme_ids(w[1]) + "/" for w in words))
        except Exception:
            out.append("?")
    return " · ".join(out)


def phoneme_ids(ids: Sequence[int]) -> str:
    try:
        from tts.stts_ref import SYMBOLS
        return "".join(SYMBOLS[i] for i in ids if 1 < i < len(SYMBOLS))
    except ImportError:
        return ",".join(str(i) for i in ids)


def speech_span_ms(pcm: np.ndarray, frame: int = 160) -> tuple[int, int]:
    """First and last 10 ms frame within 30 dB of the loudest: where the talking is."""
    n = len(pcm) // frame
    if n == 0:
        return 0, max(1, int(len(pcm) * 1000 / SAMPLE_RATE_HZ))
    e = 10 * np.log10(np.mean(pcm[:n * frame].reshape(n, frame).astype(np.float64) ** 2, axis=1) + 1e-12)
    on = np.flatnonzero(e > e.max() - 30)
    a, b = (int(on[0]), int(on[-1]) + 1) if len(on) else (0, n)
    return a * 10, max(b * 10, a * 10 + 10)


def make_codec(cs) -> Any:
    """From config.CodecSettings."""
    kind = cs.kind
    if kind == "auto":
        kind = "pipeline" if pipeline_available() and cs.phonemes != "pattern" else "standin"
    if kind == "pipeline":
        return PipelineCodec(cs.phonemes, cs.text, cs.c1_model_dir, prep=cs.prep,
                             voice_dir=V.voice_dir() if cs.neural and V.ready() else None)
    if kind == "standin":
        return StandInCodec(cs.phonemes, cs.text, cs.c1_model_dir, cs.synth)
    if kind == "passthrough":
        return PassthroughCodec()
    raise ValueError(f"unknown codec {cs.kind!r}; one of {CODECS}")


def crc(pcm: np.ndarray) -> int:
    """Identity of a take's samples, to tell whether an encode is stale."""
    return zlib.crc32(np.asarray(pcm, np.float32).tobytes())
