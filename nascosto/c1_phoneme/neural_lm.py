"""Neural language-model predictor for WordCodec (optional, needs numpy + onnxruntime).

Replaces WordTables' trigram count table with a small KV-cached causal LM (exported from
SmolLM2-135M by tools/export_neural_lm.py) whose LM head is pruned to lowercase English
word-stream tokens ([a-z' ]+) plus EOS. At runtime it needs only numpy and onnxruntime —
no PyTorch or Hugging Face packages.

Usage:
    from nascosto.c1_phoneme import NeuralWordLM, WordCodec

    lm = NeuralWordLM("path/to/nascosto-lm")
    codec = WordCodec(packet_bytes=None, anchor_interval_ms=None, lm=lm)

SPDX-License-Identifier: MIT
"""
from __future__ import annotations

import json
import os
import re
from typing import Sequence

import numpy as np

from .coder import TOTAL

_BUCKET = 256
_WEIGHT_SCALE = 1 << 20
_CHUNK_RE = re.compile(r"\u0120?[a-z']+|\u0120+")


def _shares(w: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Positive int64 weights -> (cum, freq) summing to TOTAL, every entry >= 1."""
    freq = 1 + w * (TOTAL - len(w)) // int(w.sum())
    freq[int(np.argmax(w))] += TOTAL - int(freq.sum())
    return np.cumsum(freq) - freq, freq


def _logits_to_weights(logits: np.ndarray, starts: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Logits [V] -> (int64 weights >= 1, bucket sums) for two-level arithmetic coding."""
    x = np.asarray(logits, dtype=np.float64)
    x = x - float(np.max(x))
    p = np.exp(x)
    p = p / float(np.sum(p))
    w = np.maximum(np.floor(p * _WEIGHT_SCALE).astype(np.int64), 1)
    return w, np.add.reduceat(w, starts)


class BpeTokenizer:
    """Minimal standalone byte-level BPE tokenizer for lowercase [a-z' ]+ word streams."""

    def __init__(self, meta: dict):
        self.bos_id: int = int(meta["bos_id"])
        self.eos_id: int = int(meta["eos_id"])
        self.eos_idx: int = int(meta["eos_idx"])
        self.orig_ids: list[int] = [int(x) for x in meta["orig_ids"]]
        self.tokens: list[str] = list(meta["tokens"])
        self.raw_vocab: dict[str, int] = {str(k): int(v) for k, v in meta["raw_vocab"].items()}
        self.orig_to_idx: dict[int, int] = {oid: idx for idx, oid in enumerate(self.orig_ids)}
        self.n_vocab: int = len(self.orig_ids)
        self._ranks: dict[tuple[str, str], int] = {}
        for rank, pair in enumerate(meta["merges"]):
            parts = pair.split(" ")
            if len(parts) == 2:
                self._ranks[(parts[0], parts[1])] = rank

    def _bpe(self, word: str) -> list[str]:
        syms = list(word)
        if len(syms) <= 1:
            return syms
        ranks = self._ranks
        while len(syms) > 1:
            best_rank = None
            best_pair = None
            for a, b in zip(syms, syms[1:]):
                r = ranks.get((a, b))
                if r is not None and (best_rank is None or r < best_rank):
                    best_rank = r
                    best_pair = (a, b)
            if best_pair is None:
                break
            pa, pb = best_pair
            merged: list[str] = []
            i = 0
            n = len(syms)
            while i < n:
                if i + 1 < n and syms[i] == pa and syms[i + 1] == pb:
                    merged.append(pa + pb)
                    i += 2
                else:
                    merged.append(syms[i])
                    i += 1
            syms = merged
        return syms

    def encode(self, text: str) -> list[int]:
        """Encode lowercase [a-z' ]+ text into pruned token indices (without BOS/EOS)."""
        if not text:
            return []
        s = text.replace(" ", "\u0120")
        out: list[int] = []
        for chunk in _CHUNK_RE.findall(s):
            for piece in self._bpe(chunk):
                oid = self.raw_vocab.get(piece)
                if oid is not None and oid in self.orig_to_idx:
                    out.append(self.orig_to_idx[oid])
                else:
                    for ch in piece:
                        c_oid = self.raw_vocab.get(ch)
                        if c_oid is not None and c_oid in self.orig_to_idx:
                            out.append(self.orig_to_idx[c_oid])
        return out

    def decode(self, indices: Sequence[int]) -> str:
        """Decode pruned token indices back to lowercase text."""
        return "".join(self.tokens[i] for i in indices if 0 <= i < self.n_vocab and i != self.eos_idx)


class NeuralWordLM:
    """KV-cached causal LM predictor for WordCodec, backed by ONNX Runtime."""

    def __init__(self, model_dir: str, intra_op_threads: int = 1):
        import onnxruntime as ort

        bpe_path = os.path.join(model_dir, "bpe.json")
        with open(bpe_path, encoding="utf-8") as f:
            meta = json.load(f)
        self.tok = BpeTokenizer(meta)
        self.n_layers: int = int(meta["n_layers"])
        self.n_kv_heads: int = int(meta["n_kv_heads"])
        self.head_dim: int = int(meta["head_dim"])
        self._starts = np.arange(0, self.tok.n_vocab, _BUCKET)

        onnx_path = os.path.join(model_dir, "lm.int8.onnx")
        if not os.path.exists(onnx_path):
            onnx_path = os.path.join(model_dir, "lm.onnx")
        opts = ort.SessionOptions()
        opts.intra_op_num_threads = intra_op_threads
        opts.inter_op_num_threads = 1
        self._sess = ort.InferenceSession(onnx_path, sess_options=opts, providers=["CPUExecutionProvider"])
        self._kv_names = []
        for i in range(self.n_layers):
            self._kv_names.append(f"past_k_{i}")
            self._kv_names.append(f"past_v_{i}")

    def _empty_state(self) -> tuple[int, list[np.ndarray]]:
        empty = np.zeros((1, self.n_kv_heads, 0, self.head_dim), dtype=np.float32)
        return 0, [empty] * (2 * self.n_layers)

    def _step(self, orig_id: int, pos: int, kv: list[np.ndarray]) -> tuple[np.ndarray, int, list[np.ndarray]]:
        feeds = {
            "input_ids": np.array([[orig_id]], dtype=np.int64),
            "position_ids": np.array([[pos]], dtype=np.int64),
        }
        for name, arr in zip(self._kv_names, kv):
            feeds[name] = arr
        outs = self._sess.run(None, feeds)
        return outs[0][0], pos + 1, list(outs[1:])

    def encode_text(self, io, text: str) -> None:
        """Arithmetic-code lowercase word text (with leading space) + EOS into `io`."""
        ids = self.tok.encode(" " + text) if text else []
        ids.append(self.tok.eos_idx)
        pos, kv = self._empty_state()
        logits, pos, kv = self._step(self.tok.bos_id, pos, kv)
        for idx in ids:
            w, sums = _logits_to_weights(logits, self._starts)
            b = idx // _BUCKET
            io.index(*_shares(sums), b)
            io.index(*_shares(w[b * _BUCKET:(b + 1) * _BUCKET]), idx % _BUCKET)
            if idx != self.tok.eos_idx:
                logits, pos, kv = self._step(self.tok.orig_ids[idx], pos, kv)

    def decode_text(self, io, max_tokens: int = 512) -> str:
        """Arithmetic-decode lowercase word text until EOS from `io`."""
        from .codec import CorruptPayload

        pos, kv = self._empty_state()
        logits, pos, kv = self._step(self.tok.bos_id, pos, kv)
        out: list[int] = []
        for _ in range(max_tokens):
            if io.c.overrun:
                raise CorruptPayload("neural LM payload overrun")
            w, sums = _logits_to_weights(logits, self._starts)
            b = io.index(*_shares(sums))
            idx = b * _BUCKET + io.index(*_shares(w[b * _BUCKET:(b + 1) * _BUCKET]))
            if idx == self.tok.eos_idx:
                return self.tok.decode(out).strip()
            out.append(idx)
            logits, pos, kv = self._step(self.tok.orig_ids[idx], pos, kv)
        raise CorruptPayload("neural LM token limit exceeded")
