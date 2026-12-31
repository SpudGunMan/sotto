"""Unit and integration tests for NeuralWordLM (c1_phoneme/neural_lm.py).
SPDX-License-Identifier: MIT"""
from __future__ import annotations

import json
import os

import numpy as np
import pytest

from nascosto.c1_phoneme import CorruptPayload, NeuralWordLM, TimedWord, WordCodec
from nascosto.c1_phoneme.coder import TOTAL
from nascosto.c1_phoneme.neural_lm import BpeTokenizer, _logits_to_weights, _shares
from nascosto.c1_phoneme.tools.train_word_tables import words_of


class _TinyMockLM:
    """Deterministic character-level mock LM implementing encode_text / decode_text without ONNX."""

    def __init__(self):
        chars = list("abcdefghijklmnopqrstuvwxyz' ")
        self.tokens = chars + [""]
        self.eos_idx = len(chars)
        self.c2i = {c: i for i, c in enumerate(chars)}
        self.starts = np.arange(0, len(self.tokens), 16)

    def _logits(self, prev: int) -> np.ndarray:
        rng = np.random.default_rng(1000 + prev)
        return rng.normal(0.0, 1.0, len(self.tokens)).astype(np.float32)

    def encode_text(self, io, text: str) -> None:
        ids = [self.c2i[c] for c in text if c in self.c2i] + [self.eos_idx]
        prev = 0
        for idx in ids:
            w, sums = _logits_to_weights(self._logits(prev), self.starts)
            b = idx // 16
            io.index(*_shares(sums), b)
            io.index(*_shares(w[b * 16:(b + 1) * 16]), idx % 16)
            prev = idx

    def decode_text(self, io, max_tokens: int = 512) -> str:
        prev = 0
        out: list[str] = []
        for _ in range(max_tokens):
            if io.c.overrun:
                raise CorruptPayload("overrun")
            w, sums = _logits_to_weights(self._logits(prev), self.starts)
            b = io.index(*_shares(sums))
            idx = b * 16 + io.index(*_shares(w[b * 16:(b + 1) * 16]))
            if idx == self.eos_idx:
                return "".join(out).strip()
            out.append(self.tokens[idx])
            prev = idx
        raise CorruptPayload("too many tokens")


def test_bpe_tokenizer_roundtrip():
    # Minimal BPE vocab with single characters + a few merges
    chars = list("abcdefghijklmnopqrstuvwxyz'") + ["\u0120"]
    merges = [
        "\u0120 t",
        "\u0120t h",
        "\u0120th e",
        "i n",
        "in g",
    ]
    raw_vocab = {c: i for i, c in enumerate(chars)}
    for p in ("\u0120t", "\u0120th", "\u0120the", "in", "ing"):
        raw_vocab[p] = len(raw_vocab)
    eos_id = len(raw_vocab)
    orig_ids = list(range(len(raw_vocab))) + [eos_id]
    tokens = [k.replace("\u0120", " ") for k in raw_vocab] + [""]
    meta = {
        "bos_id": eos_id,
        "eos_id": eos_id,
        "eos_idx": len(orig_ids) - 1,
        "orig_ids": orig_ids,
        "tokens": tokens,
        "raw_vocab": raw_vocab,
        "merges": merges,
    }
    tok = BpeTokenizer(meta)
    text = " the quick testing don't stop"
    ids = tok.encode(text)
    assert tok.decode(ids) == text
    assert tok.encode("") == []


def test_logits_to_weights_and_shares_invariants():
    logits = np.array([-10.0, 0.0, 3.5, -2.0, 1.2], dtype=np.float32)
    starts = np.array([0, 3])
    w, sums = _logits_to_weights(logits, starts)
    assert (w >= 1).all()
    assert int(sums.sum()) == int(w.sum())
    cum, freq = _shares(w)
    assert (freq >= 1).all()
    assert int(freq.sum()) == TOTAL
    assert int(cum[0]) == 0
    assert int(cum[-1] + freq[-1]) == TOTAL


def test_word_codec_with_mock_lm_stream_and_packets():
    lm = _TinyMockLM()
    words = [
        TimedWord("the", 100, 300),
        TimedWord("quick", 300, 600),
        TimedWord("brown", 600, 900),
        TimedWord("fox", 900, 1200),
        TimedWord("jumps", 1200, 1550),
        TimedWord("over", 1550, 1850),
        TimedWord("the", 1850, 2000),
        TimedWord("lazy", 2000, 2350),
        TimedWord("dog", 2350, 2700),
    ]

    # One-stream mode (PipelineConfig default)
    wc_stream = WordCodec(packet_bytes=None, anchor_interval_ms=None, espeak=False, lm=lm)
    raw = wc_stream.pack_words(words, end_ms=2700)
    assert raw
    events = wc_stream.unpack(raw)
    assert len(events) > 10

    # Standalone packet mode
    wc_pkt = WordCodec(packet_bytes=16, anchor_interval_ms=None, espeak=False, lm=lm)
    pkts = wc_pkt.packets_words(words, end_ms=2700)
    assert len(pkts) >= 2
    assert all(len(p) == 16 for p in pkts)
    events_pkt = wc_pkt.unpack(b"".join(pkts))
    assert len(events_pkt) > 10

    # All-zero payload is rejected cleanly
    with pytest.raises(CorruptPayload):
        wc_stream.unpack(b"\x00" * 16)


def test_real_neural_lm_compression_and_roundtrip():
    model_dir = os.environ.get("NASCOSTO_LM_DIR", "")
    if not model_dir or not os.path.isdir(model_dir):
        pytest.skip("NASCOSTO_LM_DIR not set; export SmolLM2-135M with tools/export_neural_lm.py")

    lm = NeuralWordLM(model_dir)
    wc_tri = WordCodec(packet_bytes=None, anchor_interval_ms=None, espeak=False)
    wc_lm = WordCodec(packet_bytes=None, anchor_interval_ms=None, espeak=False, lm=lm)

    with open("nascosto/data/transcripts.json", encoding="utf-8") as f:
        tr = json.load(f)["clips"]

    tot_tri, tot_lm = 0, 0
    for k, v in sorted(tr.items()):
        txt = v if isinstance(v, str) else (v.get("text") or v.get("transcript") or "")
        ws = words_of(txt.lower())
        if not ws:
            continue
        tws = [TimedWord(w, i * 350, (i + 1) * 350) for i, w in enumerate(ws)]
        b_tri = wc_tri.pack_words(tws, end_ms=len(ws) * 350)
        b_lm = wc_lm.pack_words(tws, end_ms=len(ws) * 350)
        _, _, decoded = wc_lm._read_units(b_lm)
        assert [w[0] for w in decoded] == ws, f"mismatch on {k}"
        tot_tri += len(b_tri)
        tot_lm += len(b_lm)

    reduction = 1.0 - tot_lm / tot_tri
    assert reduction >= 0.14, f"expected >= 14% reduction, got {reduction:.1%}"
