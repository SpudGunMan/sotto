"""Word/Subword + Phoneme-Escape Arithmetic Codec with Sparse Timing Anchors.

Encodes spoken utterances at ~22-35 bit/s (prose and amateur radio) using:
  1. A 2-tier integer-quantized word + morphological-suffix bigram model (data/word_tables.npz)
     over the existing 32-bit integer arithmetic coder (coder.py).
  2. Clean phoneme escape (falling back to C1's 5-gram phoneme coder in model.py, with an
     in-utterance OOV recency cache) for callsigns, numbers, proper nouns, and arbitrary OOVs
     so 100% of arbitrary speech roundtrips losslessly.
  3. Deterministic-schedule sparse timing anchors on a 20-40 ms grid (default every ~800 ms),
     coded as signed residuals relative to expected word durations (~3-5 bit/s).
  4. Both single-stream mode and standalone N-byte packets (e.g. 16 bytes for C2 blocks;
     N zero bytes = lost packet).

On unpack(), decoded words are expanded to SottoTTS PhonemeEvents (with stress marks and word
spaces) using espeak-ng en-us IPA when available (matching SottoTTS Sweet's training), with
graceful fallback to tts/stts_frontend.py. Anchored events are tagged with conf_q8 = 255
(ANCHOR_CONF_Q8) and un-timed events between anchors with conf_q8 = 254 (UNTIMED_CONF_Q8) so
C6's HybridSynth automatically pins anchors and runs cue-weighted RX alignment between them.

SPDX-License-Identifier: MIT
"""
from __future__ import annotations

from dataclasses import dataclass
from functools import lru_cache
import math
import os
import re
import shutil
import subprocess
from typing import Sequence

import numpy as np

from nascosto.contracts import PHONEME_SYMBOLS, PhonemeEvent
from tts import frontend as F
from tts import stts_frontend
from tts import stts_ref as R

from . import symbols as S
from . import timeline
from .codec import CorruptPayload, _In, _Out, _golomb, _signed, _to_bytes
from .coder import TOTAL
from .model import MAX_ORDER, tables as phoneme_tables

WORD_TABLES_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data", "word_tables.npz")

ANCHOR_CONF_Q8 = 255
UNTIMED_CONF_Q8 = 254

_WRAP_MS = 15360
_VALID = (TOTAL >> 8, TOTAL - (TOTAL >> 8))    # leading sentinel; all-zero packet falls in [0, TOTAL>>8)
_NEARLY_FULL = 24 << 8                         # q8 bits remaining below which packet end is likely
_MAX_PACKET_TOKS = 128
_MAX_STREAM_TOKS = 8192
_MAX_ESC_SYMS = 64

_SUFFIXES = (
    ("ers", "##ers"),
    ("ing", "##ing"),
    ("es", "##es"),
    ("ed", "##ed"),
    ("ly", "##ly"),
    ("er", "##er"),
    ("s", "##s"),
)
_SUFFIX_SET = frozenset(tok for _, tok in _SUFFIXES) | {"'s"}


@dataclass(frozen=True)
class TimedWord:
    """One timed word (or raw phoneme-escaped chunk) in an utterance."""
    text: str
    start_ms: int
    end_ms: int
    ph_ids: tuple[int, ...] = ()


class WordTables:
    """Fixed integer-quantized 2-tier word bigram tables loaded from data/word_tables.npz."""

    def __init__(self, path: str = WORD_TABLES_PATH):
        with np.load(path) as z:
            raw = z["vocab_utf8"].tobytes().decode("utf-8")
            self.vocab_list: list[str] = raw.split("\n")
            self.vocab: dict[str, int] = {w: i for i, w in enumerate(self.vocab_list)}
            self.n_vocab: int = len(self.vocab_list)
            self.n_common: int = int(z["n_common"])
            self.n_buckets: int = int(z["n_buckets"])
            self.bsize: int = math.ceil((self.n_vocab - self.n_common) / self.n_buckets)

            self.t1_freq: np.ndarray = z["t1_freq"].astype(np.int64)
            self.t1_cum: np.ndarray = np.concatenate([[0], np.cumsum(self.t1_freq)[:-1]])
            self.rare_tag: int = self.n_common
            self.esc_tag: int = self.n_common + 1

            self.bucket_freq: np.ndarray = z["bucket_freq"].astype(np.int64)
            self.bucket_cum: np.ndarray = np.concatenate([[0], np.cumsum(self.bucket_freq)[:-1]])

            bg_ctx = z["bg_ctx"].tolist()
            self._bg_at: list[int] = z["bg_at"].tolist()
            self._bg_word: np.ndarray = z["bg_word"].astype(np.int32)
            self._bg_freq: np.ndarray = z["bg_freq"].astype(np.int64)
            self._bg_index: dict[int, int] = {int(c): k for k, c in enumerate(bg_ctx)}

    @lru_cache(maxsize=8192)
    def bigram_table(self, prev_wid: int):
        """Return (words, cum, freq, word_to_idx) for `prev_wid`, or None if no bigram table."""
        k = self._bg_index.get(prev_wid)
        if k is None:
            return None
        a, b = self._bg_at[k], self._bg_at[k + 1]
        words = self._bg_word[a:b]
        f = self._bg_freq[a:b]
        backoff = TOTAL - int(f.sum())
        freq = np.append(f, backoff)
        cum = np.concatenate([[0], np.cumsum(freq)[:-1]])
        w2i = {int(w): idx for idx, w in enumerate(words.tolist())}
        return words, cum, freq, w2i

    def split_word(self, word: str) -> list[str]:
        """Split an OOV word into [stem, suffix_token] if stem is in vocab, else [word]."""
        w = word.lower()
        if w in self.vocab:
            return [w]
        if w.endswith("'s") and len(w) > 2 and w[:-2] in self.vocab:
            return [w[:-2], "'s"]
        for suf, tok in _SUFFIXES:
            if len(w) > len(suf) + 2 and w.endswith(suf) and tok in self.vocab:
                stem = w[:-len(suf)]
                if stem in self.vocab:
                    return [stem, tok]
                if suf in ("ed", "ing", "er", "ers") and (stem + "e") in self.vocab:
                    return [stem + "e", tok]
                if (suf in ("ed", "ing", "er", "ers") and len(stem) >= 3
                        and stem[-1] == stem[-2] and stem[:-1] in self.vocab):
                    return [stem[:-1], tok]
        return [w]


@lru_cache(maxsize=1)
def word_tables() -> WordTables:
    return WordTables()


def _join_suffix(stem: str, suf_tok: str) -> str:
    """Re-attach a morphological suffix token (`##s`, `##ing`, `'s`, ...) to `stem`."""
    if suf_tok == "'s":
        return stem + "'s"
    suf = suf_tok[2:] if suf_tok.startswith("##") else suf_tok
    if suf in ("ed", "ing", "er", "ers") and stem.endswith("e") and not stem.endswith("ee"):
        return stem[:-1] + suf
    return stem + suf


# ------------------------------------------------------------------ espeak-ng & fallback spelling

_ESPEAK_CACHE: dict[str, tuple[int, ...]] = {}
_FALLBACK_CACHE: dict[str, tuple[int, ...]] = {}


def _has_espeak() -> bool:
    return shutil.which("espeak-ng") is not None


def _strip_edge_tokens(ids: Sequence[int]) -> tuple[int, ...]:
    """Strip leading BOS and trailing EOS/period from a single-word token sequence."""
    out = list(ids)
    while out and out[0] in (S.BOS, S.SPACE):
        out.pop(0)
    while out and out[-1] in (S.EOS, S.SPACE, S.ID["."]):
        out.pop()
    return tuple(out)


def _spell_fallback(word: str) -> tuple[int, ...]:
    if word not in _FALLBACK_CACHE:
        w = word.lower()
        if w in stts_frontend.FUNCTION_IPA:
            ids, _ = R.ipa_to_ids(stts_frontend.FUNCTION_IPA[w])
        else:
            ids, _ = stts_frontend.text_to_ids(w)
        _FALLBACK_CACHE[word] = _strip_edge_tokens(ids)
    return _FALLBACK_CACHE[word]


def spell_words(words: Sequence[str], espeak: bool = True) -> list[tuple[int, ...]]:
    """Expand English words to SottoTTS token id tuples using espeak-ng (or stts_frontend fallback)."""
    use_espeak = espeak and _has_espeak()
    if not use_espeak:
        return [_spell_fallback(w) for w in words]

    # Batch-query uncached content words in one espeak-ng call for speed
    need: list[str] = []
    for w in words:
        wl = w.lower()
        if wl in _ESPEAK_CACHE:
            continue
        if wl in stts_frontend.FUNCTION_IPA:
            ids, _ = R.ipa_to_ids(stts_frontend.FUNCTION_IPA[wl])
            _ESPEAK_CACHE[wl] = _strip_edge_tokens(ids)
        elif wl and wl not in need:
            need.append(wl)

    if need:
        try:
            proc = subprocess.run(
                ["espeak-ng", "-v", "en-us", "-q", "--ipa"],
                input="\n".join(need) + "\n",
                capture_output=True,
                text=True,
                check=True,
            )
            lines = [ln.strip() for ln in proc.stdout.splitlines()]
            if len(lines) == len(need):
                for w, ipa in zip(need, lines):
                    ids, _ = R.ipa_to_ids(ipa)
                    toks = _strip_edge_tokens(ids)
                    _ESPEAK_CACHE[w] = toks if toks else _spell_fallback(w)
            else:
                for w in need:
                    _ESPEAK_CACHE[w] = _spell_fallback(w)
        except (OSError, subprocess.SubprocessError):
            for w in need:
                _ESPEAK_CACHE[w] = _spell_fallback(w)

    return [_ESPEAK_CACHE.get(w.lower(), _spell_fallback(w)) for w in words]


def _expected_word_ms(ph_ids: Sequence[int]) -> int:
    """Deterministic expected wall-clock duration (ms) of a word + inter-word gap, shared by encoder & decoder."""
    if not ph_ids:
        return 80
    t = phoneme_tables()
    el = timeline.parse(ph_ids)
    total = 0
    for k, e in enumerate(el):
        if e.is_break:
            continue
        f = t.mean_ms(
            _features_safe(ph_ids, el[k - 1] if k else None, e, el[k + 1] if k + 1 < len(el) else None)
        )
        total += f
    return max(60, total + 55)


def _features_safe(ids, prev, e, nxt):
    from .model import features
    return features(ids, prev, e, nxt)


# ------------------------------------------------------------------ reverse lookup for PhonemeEvent[]

@lru_cache(maxsize=1)
def _reverse_phone_map() -> dict[tuple[str, ...], tuple[str, ...]]:
    """Folded phone tuple -> vocab word tuple (for WordCodec.pack(events))."""
    wt = word_tables()
    rev: dict[tuple[str, ...], tuple[str, ...]] = {}
    # Populate from most frequent to least frequent so common words win ties
    for w in wt.vocab_list:
        if w.startswith("##") or w == "'s":
            continue
        toks = _spell_fallback(w)
        if not toks:
            continue
        key = tuple(S.fold(S.to_phones(toks)))
        if key and key not in rev:
            rev[key] = (w,)
    # Also map stts_frontend's JOIN_THE compounds ("in the", "of the", ...) to 2 vocab words
    the_toks = _spell_fallback("the")
    for w in stts_frontend.JOIN_THE:
        if w not in wt.vocab:
            continue
        w_ipa = stts_frontend.BEFORE_THE.get(w, stts_frontend.FUNCTION_IPA.get(w, ""))
        if not w_ipa:
            continue
        w_toks = _strip_edge_tokens(R.ipa_to_ids(w_ipa)[0])
        key = tuple(S.fold(S.to_phones(w_toks + the_toks)))
        if key and key not in rev:
            rev[key] = (w, "the")
    return rev


def _events_to_timed_words(events: Sequence[PhonemeEvent]) -> tuple[list[TimedWord], int]:
    """Split a PhonemeEvent sequence into word chunks (matching vocab words or raw phoneme escape)."""
    ev = list(events)
    if not ev:
        return [], 0
    end_ms = max(e.start_ms + e.dur_ms for e in ev)
    rev = _reverse_phone_map()

    chunks: list[list[PhonemeEvent]] = []
    cur: list[PhonemeEvent] = []
    for e in ev:
        if e.ph_id in S.BREAKS:
            if cur:
                chunks.append(cur)
                cur = []
        else:
            cur.append(e)
    if cur:
        chunks.append(cur)

    words: list[TimedWord] = []
    for ch in chunks:
        ids = tuple(e.ph_id for e in ch)
        start = ch[0].start_ms
        end = max(start + 1, ch[-1].start_ms + ch[-1].dur_ms)
        key = tuple(S.fold(S.to_phones(ids)))
        matched = rev.get(key)
        if matched is not None:
            if len(matched) == 1:
                words.append(TimedWord(text=matched[0], start_ms=start, end_ms=end, ph_ids=ids))
            else:
                mid = (start + end) // 2
                words.append(TimedWord(text=matched[0], start_ms=start, end_ms=max(start + 1, mid)))
                words.append(TimedWord(text=matched[1], start_ms=mid, end_ms=max(mid + 1, end)))
        else:
            words.append(TimedWord(text="", start_ms=start, end_ms=end, ph_ids=ids))
    return words, end_ms


def _expand_text_to_words(text: str) -> list[str]:
    """Normalize text (expanding callsigns, numbers, decimals via tts/frontend.py) into spoken words."""
    out: list[str] = []
    for phrase in F.text_to_phrases(text):
        for w in phrase["words"]:
            t = w["text"].lower().strip()
            if t:
                out.append(t)
    return out


# ------------------------------------------------------------------ WordCodec

class WordCodec:
    """Word/Subword + Phoneme-Escape arithmetic codec with sparse timing anchors.

    Parameters
    ----------
    packet_bytes : int | None
        None for a single continuous stream; N (e.g. 16) for standalone N-byte packets.
    anchor_interval_ms : int | None
        Target spacing between sparse timing anchors in ms (default 800 ms; None = packet/utterance
        start and end only).
    anchor_grid_ms : int
        Quantization grid for anchor timestamps in ms (default 20 ms -> <= 10 ms anchor error).
    espeak : bool
        Use espeak-ng en-us spelling on unpack() when installed (default True).
    """

    def __init__(
        self,
        packet_bytes: int | None = None,
        anchor_interval_ms: int | None = 650,
        anchor_grid_ms: int = 30,
        espeak: bool = True,
    ):
        if packet_bytes is not None and packet_bytes < 8:
            raise ValueError("WordCodec packets need at least 8 bytes")
        if anchor_grid_ms < 5 or anchor_grid_ms > 200:
            raise ValueError(f"invalid anchor_grid_ms: {anchor_grid_ms}")
        self.packet_bytes = packet_bytes
        self.anchor_interval_ms = anchor_interval_ms
        self.anchor_grid_ms = anchor_grid_ms
        self.espeak = espeak
        self._wt = word_tables()
        self._pt = phoneme_tables()

    # -------------------------------------------------------------- low-level coding primitives
    def _more_tok(self, io: _Out, more: bool | None = None) -> bool:
        p_stop = TOTAL >> 6
        if self.packet_bytes is not None:
            rem_q8 = 8 * 256 * self.packet_bytes - io.c.spent_q8
            p_stop = TOTAL >> 2 if rem_q8 < _NEARLY_FULL else TOTAL >> 7
        return not io.flag(p_stop, None if more is None else not more)

    def _code_uniform(self, io: _Out, n: int, v: int | None = None) -> int:
        """Code an integer uniformly in [0, n) using arithmetic coding."""
        if n <= 1:
            return 0
        if n <= TOTAL:
            step = TOTAL // n
            rem = TOTAL - step * n
            # First `rem` values get width step+1, rest get step
            split = rem * (step + 1)
            if v is not None:
                if v < rem:
                    io.pick(v * (step + 1), step + 1)
                else:
                    io.pick(split + (v - rem) * step, step)
                return v
            t = io.c.target()
            if t < split:
                val = t // (step + 1)
                io.pick(val * (step + 1), step + 1)
            else:
                val = rem + (t - split) // step
                io.pick(split + (val - rem) * step, step)
            if io.c.overrun:
                raise CorruptPayload("payload overrun")
            return int(val)
        # Split into high/low if n > TOTAL
        hi_n = (n + 255) // 256
        hi = self._code_uniform(io, hi_n, None if v is None else v // 256)
        lo_n = min(256, n - hi * 256)
        lo = self._code_uniform(io, lo_n, None if v is None else v % 256)
        return hi * 256 + lo

    def _code_escape_phones(self, io: _Out, oov_cache: list[tuple[int, ...]],
                            ph_ids: tuple[int, ...] | None = None) -> tuple[int, ...]:
        """Encode or decode an OOV phoneme sequence using the OOV cache + C1's 5-gram phoneme model."""
        if oov_cache:
            in_cache = (ph_ids in oov_cache) if ph_ids is not None else None
            hit = io.flag(TOTAL >> 2, in_cache)
            if hit:
                idx = self._code_uniform(io, len(oov_cache), None if ph_ids is None else oov_cache.index(ph_ids))
                return oov_cache[idx]

        # Code phoneme tokens with C1's 5-gram model
        out: list[int] = []
        hist: list[int] = [S.BOS]
        idx = 0
        while True:
            more = None if ph_ids is None else (idx < len(ph_ids))
            if not io.flag(TOTAL * 7 // 8, more):
                break
            if len(out) >= _MAX_ESC_SYMS:
                raise CorruptPayload("escaped phoneme sequence too long")
            cum, freq = self._pt.symbol_table(hist, MAX_ORDER)
            sym = io.index(cum, freq, None if ph_ids is None else ph_ids[idx])
            out.append(sym)
            hist.append(sym)
            idx += 1
        tup = tuple(out)
        if tup not in oov_cache and len(oov_cache) < 32:
            oov_cache.append(tup)
        return tup

    def _code_word_id(self, io: _Out, prev_wid: int, wid: int | None = None) -> int:
        """Encode or decode a token ID: 0..n_vocab-1 for vocab words, or -1 for ESC_PHONEME."""
        wt = self._wt
        bg = wt.bigram_table(prev_wid) if prev_wid >= 0 else None
        if bg is not None:
            words, cum, freq, w2i = bg
            backoff_idx = len(words)
            if wid is not None:
                idx = w2i.get(wid, backoff_idx)
                io.index(cum, freq, idx)
                if idx != backoff_idx:
                    return wid
            else:
                idx = io.index(cum, freq)
                if idx != backoff_idx:
                    return int(words[idx])

        # Tier 1: common words + RARE_TAG + ESC_PHONEME
        if wid is not None:
            t1_sym = wid if 0 <= wid < wt.n_common else (wt.rare_tag if wid >= wt.n_common else wt.esc_tag)
            io.index(wt.t1_cum, wt.t1_freq, t1_sym)
        else:
            t1_sym = io.index(wt.t1_cum, wt.t1_freq)

        if t1_sym < wt.n_common:
            return t1_sym
        if t1_sym == wt.esc_tag:
            return -1

        # Tier 2: rare bucket + uniform offset
        if wid is not None:
            r = wid - wt.n_common
            bk = r // wt.bsize
            io.index(wt.bucket_cum, wt.bucket_freq, bk)
            sz = min(wt.bsize, wt.n_vocab - wt.n_common - bk * wt.bsize)
            self._code_uniform(io, sz, r - bk * wt.bsize)
            return wid
        bk = io.index(wt.bucket_cum, wt.bucket_freq)
        sz = min(wt.bsize, wt.n_vocab - wt.n_common - bk * wt.bsize)
        off = self._code_uniform(io, sz)
        return wt.n_common + bk * wt.bsize + off

    # -------------------------------------------------------------- unit preparation
    def _prepare_units(self, words: Sequence[TimedWord]) -> list[tuple[int, tuple[int, ...], int, int]]:
        """TimedWord[] -> [(wid_or_-1, esc_ph_ids, start_ms, end_ms)] with subword splitting."""
        wt = self._wt
        units: list[tuple[int, tuple[int, ...], int, int]] = []
        for tw in words:
            text = tw.text.strip().lower()
            if not text:
                if tw.ph_ids:
                    units.append((-1, tuple(tw.ph_ids), tw.start_ms, tw.end_ms))
                continue
            parts = wt.split_word(text)
            if len(parts) == 1:
                wid = wt.vocab.get(parts[0], -1)
                if wid >= 0:
                    units.append((wid, (), tw.start_ms, tw.end_ms))
                else:
                    ph = tuple(tw.ph_ids) if tw.ph_ids else spell_words([text], espeak=self.espeak)[0]
                    if ph:
                        units.append((-1, ph, tw.start_ms, tw.end_ms))
            else:
                # [stem, suffix]
                for k, p in enumerate(parts):
                    wid = wt.vocab[p]
                    s_ms = tw.start_ms if k == 0 else tw.end_ms
                    units.append((wid, (), s_ms, tw.end_ms))
        return units

    @staticmethod
    def _code_anchor_delta(io: _Out, v: int | None = None) -> int:
        """Compact signed code for sparse anchor residuals (zero ~25%, small |v| common)."""
        if io.flag(TOTAL // 4, None if v is None else (v == 0)):
            return 0
        neg = io.flag(TOTAL // 2, None if v is None else (v < 0))
        m = 1 + _golomb(io, None if v is None else abs(v) - 1, k=1)
        return -m if neg else m

    # -------------------------------------------------------------- core stream/packet write & read
    def _write_units(self, units: Sequence[tuple[int, tuple[int, ...], int, int]],
                     end_ms: int) -> list[int]:
        io = _Out()
        g = self.anchor_grid_ms
        wt = self._wt

        io.pick(*_VALID)
        first_ms = units[0][2] if units else 0
        first_grid = (first_ms + g // 2) // g
        if self.packet_bytes is not None:
            wrap = _WRAP_MS // g
            io.bits((wrap - 1).bit_length(), first_grid % wrap)
        else:
            _golomb(io, first_grid, 0)

        prev_wid = -1
        oov_cache: list[tuple[int, ...]] = []
        last_anchor_ms = first_grid * g
        cum_exp_ms = 0
        # Track assembled word phoneme duration for deterministic anchor schedule
        pending_text: str | None = None
        pending_ph: tuple[int, ...] | None = None

        def flush_pending_dur() -> int:
            nonlocal pending_text, pending_ph
            if pending_ph is not None:
                d = _expected_word_ms(pending_ph)
            elif pending_text is not None:
                d = _expected_word_ms(_spell_fallback(pending_text))
            else:
                d = 0
            pending_text = None
            pending_ph = None
            return d

        for idx, (wid, esc_ph, w_start_ms, _w_end_ms) in enumerate(units):
            is_suffix = wid >= 0 and wt.vocab_list[wid] in _SUFFIX_SET
            if idx > 0 and not is_suffix:
                cum_exp_ms += flush_pending_dur()

            self._more_tok(io, True)
            self._code_word_id(io, prev_wid, wid)
            if wid < 0:
                self._code_escape_phones(io, oov_cache, esc_ph)
                pending_ph = esc_ph
                pending_text = None
            else:
                tok_str = wt.vocab_list[wid]
                if is_suffix and pending_text is not None:
                    pending_text = _join_suffix(pending_text, tok_str)
                else:
                    pending_text = tok_str
                    pending_ph = None

            # Deterministic sparse anchor at word starts once expected duration >= anchor_interval_ms
            if (idx > 0 and not is_suffix and self.anchor_interval_ms is not None
                    and cum_exp_ms >= self.anchor_interval_ms):
                pred_ms = last_anchor_ms + cum_exp_ms
                delta_grid = int(round((w_start_ms - pred_ms) / g))
                self._code_anchor_delta(io, delta_grid)
                last_anchor_ms = max(last_anchor_ms, pred_ms + delta_grid * g)
                cum_exp_ms = 0

            prev_wid = wid

        self._more_tok(io, False)
        cum_exp_ms += flush_pending_dur()

        # In stream mode, also pin the utterance end time
        if self.packet_bytes is None:
            pred_end = last_anchor_ms + cum_exp_ms
            delta_end = int(round((end_ms - pred_end) / g))
            self._code_anchor_delta(io, delta_end)

        return io.c.finish()

    def _read_units(self, data: bytes):
        io = _In(data)
        g = self.anchor_grid_ms
        wt = self._wt

        if io.c.target() < _VALID[0]:
            raise CorruptPayload("no packet here")
        io.pick(*_VALID)

        if self.packet_bytes is not None:
            wrap = _WRAP_MS // g
            first_grid = io.bits((wrap - 1).bit_length()) % wrap
        else:
            first_grid = _golomb(io, None, 0)

        prev_wid = -1
        oov_cache: list[tuple[int, ...]] = []
        last_anchor_ms = 0      # relative to first_grid * g
        cum_exp_ms = 0

        # List of [text_or_None, ph_ids_or_None, anchor_rel_ms_or_None]
        words: list[list] = []
        max_toks = _MAX_PACKET_TOKS if self.packet_bytes is not None else _MAX_STREAM_TOKS
        n_toks = 0

        while self._more_tok(io):
            n_toks += 1
            if n_toks > max_toks or io.c.overrun:
                raise CorruptPayload("too many tokens or overrun")
            wid = self._code_word_id(io, prev_wid)
            if wid < 0:
                ph = self._code_escape_phones(io, oov_cache)
                if words:
                    cum_exp_ms += _expected_word_ms(self._word_schedule_phones(words[-1]))
                anchor_rel = None
                if (words and self.anchor_interval_ms is not None
                        and cum_exp_ms >= self.anchor_interval_ms):
                    pred = last_anchor_ms + cum_exp_ms
                    delta = self._code_anchor_delta(io)
                    last_anchor_ms = max(last_anchor_ms, pred + delta * g)
                    anchor_rel = last_anchor_ms
                    cum_exp_ms = 0
                words.append([None, ph, anchor_rel])
            else:
                tok_str = wt.vocab_list[wid]
                is_suffix = tok_str in _SUFFIX_SET
                if is_suffix and words and words[-1][0] is not None:
                    words[-1][0] = _join_suffix(words[-1][0], tok_str)
                else:
                    if words:
                        cum_exp_ms += _expected_word_ms(self._word_schedule_phones(words[-1]))
                    anchor_rel = None
                    if (words and self.anchor_interval_ms is not None
                            and cum_exp_ms >= self.anchor_interval_ms):
                        pred = last_anchor_ms + cum_exp_ms
                        delta = self._code_anchor_delta(io)
                        last_anchor_ms = max(last_anchor_ms, pred + delta * g)
                        anchor_rel = last_anchor_ms
                        cum_exp_ms = 0
                    words.append([tok_str, None, anchor_rel])
            prev_wid = wid

        if words:
            cum_exp_ms += _expected_word_ms(self._word_schedule_phones(words[-1]))

        end_rel = None
        if self.packet_bytes is None:
            pred_end = last_anchor_ms + cum_exp_ms
            delta_end = self._code_anchor_delta(io)
            end_rel = max(last_anchor_ms + 20, pred_end + delta_end * g)

        if io.c.overrun:
            raise CorruptPayload("payload overrun")

        return first_grid, end_rel, words

    @staticmethod
    def _word_schedule_phones(item: list) -> tuple[int, ...]:
        """Deterministic phone lookup used for the TX/RX shared anchor schedule (independent of espeak-ng)."""
        if item[1] is not None:
            return item[1]
        return _spell_fallback(item[0])

    def _word_phones(self, item: list) -> tuple[int, ...]:
        if item[1] is not None:
            return item[1]
        return spell_words([item[0]], espeak=self.espeak)[0]

    # -------------------------------------------------------------- expansion to PhonemeEvents
    def _words_to_events(
        self,
        words: list[list],
        start_ms: int,
        end_ms: int | None,
        add_bos: bool = True,
        add_eos: bool = True,
    ) -> list[PhonemeEvent]:
        """Expand decoded words + sparse anchors into timed PhonemeEvents."""
        if not words:
            return []

        # Batch-spell all text words at once
        text_words = [w[0] for w in words if w[0] is not None]
        if text_words:
            spell_words(text_words, espeak=self.espeak)

        word_phs: list[tuple[int, ...]] = [self._word_phones(w) for w in words]
        word_exp: list[int] = [_expected_word_ms(ph) for ph in word_phs]

        # Build anchor list: (word_idx, abs_ms)
        anchors: list[tuple[int, int]] = [(0, start_ms)]
        for i, w in enumerate(words):
            if i > 0 and w[2] is not None:
                anchors.append((i, start_ms + int(w[2])))
        total_end = end_ms if end_ms is not None else (anchors[-1][1] + sum(word_exp[anchors[-1][0]:]))
        total_end = max(total_end, anchors[-1][1] + 20)
        anchors.append((len(words), total_end))

        # Interpolate word boundaries between consecutive anchors using expected durations
        word_bounds = [0] * (len(words) + 1)
        anchored_word = [False] * len(words)
        for (ia, ta), (ib, tb) in zip(anchors, anchors[1:]):
            if ia < len(words):
                anchored_word[ia] = True
            word_bounds[ia] = ta
            if ib <= ia:
                continue
            seg_exp = word_exp[ia:ib]
            tot_exp = max(1, sum(seg_exp))
            span = max(0, tb - ta)
            acc = 0
            for k in range(ia, ib):
                acc += seg_exp[k - ia]
                word_bounds[k + 1] = ta + round(span * acc / tot_exp)
        word_bounds[-1] = max(word_bounds[-1], total_end)

        # Build PhonemeEvent list with BOS, word spaces, stress marks, and EOS
        events: list[PhonemeEvent] = []
        if add_bos:
            bos_dur = max(1, start_ms) if start_ms > 0 else 1
            events.append(PhonemeEvent(S.BOS, 0, bos_dur, ANCHOR_CONF_Q8))

        for wi, ph in enumerate(word_phs):
            if not ph:
                continue
            ws, we = word_bounds[wi], max(word_bounds[wi] + 2, word_bounds[wi + 1])
            if wi > 0:
                events.append(PhonemeEvent(S.SPACE, ws, 1, UNTIMED_CONF_Q8))
            el = timeline.parse(ph)
            el_exp = []
            for k, e in enumerate(el):
                if e.is_break:
                    el_exp.append(0)
                else:
                    el_exp.append(self._pt.mean_ms(
                        _features_safe(ph, el[k - 1] if k else None, e, el[k + 1] if k + 1 < len(el) else None)
                    ))
            tot_e = max(1, sum(el_exp))
            ends = []
            acc = 0
            for x in el_exp:
                acc += x
                ends.append(ws + round((we - ws) * acc / tot_e))
            w_ev = timeline.build(ph, el, ends, ws)
            # Mark first actual phone of an anchored word with ANCHOR_CONF_Q8, rest with UNTIMED_CONF_Q8
            pinned = False
            for e in w_ev:
                if anchored_word[wi] and not pinned and e.ph_id in S.PHONES:
                    c = ANCHOR_CONF_Q8
                    pinned = True
                else:
                    c = UNTIMED_CONF_Q8
                events.append(PhonemeEvent(e.ph_id, e.start_ms, e.dur_ms, c))

        if add_eos:
            eos_t = max(word_bounds[-1], events[-1].start_ms + events[-1].dur_ms) if events else total_end
            events.append(PhonemeEvent(S.EOS, eos_t, 1, ANCHOR_CONF_Q8))

        return events

    # -------------------------------------------------------------- public API
    def pack_words(self, words: Sequence[TimedWord], end_ms: int | None = None) -> bytes:
        """Pack timed words into a stream or concatenated N-byte standalone packets."""
        if not words:
            return b""
        if self.packet_bytes is None:
            units = self._prepare_units(words)
            if not units:
                return b""
            end = end_ms if end_ms is not None else max(u[3] for u in units)
            return _to_bytes(self._write_units(units, end))
        return b"".join(self.packets_words(words, end_ms))

    def packets_words(self, words: Sequence[TimedWord], end_ms: int | None = None) -> list[bytes]:
        """Pack timed words into standalone N-byte packets, cut only at word boundaries."""
        if self.packet_bytes is None:
            raise ValueError("packet_bytes must be set to use packets_words()")
        if not words:
            return []
        wt = self._wt
        units = self._prepare_units(words)
        if not units:
            return []
        # Valid cut points: never cut right before a suffix token
        cuts = [
            j for j in range(1, len(units) + 1)
            if j == len(units) or not (units[j][0] >= 0 and wt.vocab_list[units[j][0]] in _SUFFIX_SET)
        ]
        size = 8 * self.packet_bytes
        out: list[bytes] = []
        a, k = 0, 0
        while a < len(units):
            best = None
            n = k
            miss = 0
            while n < len(cuts) and miss < 2:
                sl = units[a:cuts[n]]
                sl_end = sl[-1][3]
                bits = self._write_units(sl, sl_end)
                if len(bits) <= size:
                    best, miss = (bits, n), 0
                else:
                    miss += 1
                n += 1
            if best is None:
                raise ValueError(f"{self.packet_bytes}-byte packets are too small for one word")
            out.append(_to_bytes(best[0]).ljust(self.packet_bytes, b"\0"))
            a, k = cuts[best[1]], best[1] + 1
        return out

    def pack_text(
        self,
        text: str,
        word_times: Sequence[tuple[int, int]] | None = None,
        end_ms: int | None = None,
    ) -> bytes:
        """Convenience: pack raw text (auto-expanding callsigns/numbers) with optional word times."""
        ws = _expand_text_to_words(text)
        if not ws:
            return b""
        if word_times is not None:
            if len(word_times) != len(ws):
                raise ValueError(f"{len(ws)} expanded words but {len(word_times)} word_times")
            tws = [TimedWord(w, int(s), int(e)) for w, (s, e) in zip(ws, word_times)]
            end = end_ms if end_ms is not None else max(e for _, e in word_times)
        else:
            # Uniformly space using expected durations
            phs = spell_words(ws, espeak=self.espeak)
            t = 0
            tws = []
            for w, ph in zip(ws, phs):
                d = _expected_word_ms(ph)
                tws.append(TimedWord(w, t, t + d))
                t += d
            end = end_ms if end_ms is not None else t
        return self.pack_words(tws, end_ms=end)

    def pack(self, events: Sequence[PhonemeEvent]) -> bytes:
        """Pack arbitrary PhonemeEvents (WordCodec drop-in for TokenCodec)."""
        ev = list(events)
        for e in ev:
            e.validate()
        if not ev:
            return b""
        words, end_ms = _events_to_timed_words(ev)
        return self.pack_words(words, end_ms=end_ms)

    def packets(self, events: Sequence[PhonemeEvent]) -> list[bytes]:
        """Pack arbitrary PhonemeEvents into standalone N-byte packets."""
        ev = list(events)
        for e in ev:
            e.validate()
        if not ev:
            return []
        words, end_ms = _events_to_timed_words(ev)
        return self.packets_words(words, end_ms=end_ms)

    def unpack(self, payload: bytes) -> list[PhonemeEvent]:
        """Unpack a stream or concatenated N-byte packets into sparse-anchored PhonemeEvents."""
        if not payload:
            return []
        if self.packet_bytes is None:
            first_grid, end_rel, words = self._read_units(payload)
            start_ms = first_grid * self.anchor_grid_ms
            end_ms = start_ms + end_rel if end_rel is not None else None
            return self._words_to_events(words, start_ms, end_ms, add_bos=True, add_eos=True)
        n = self.packet_bytes
        return self.unpack_packets([payload[k:k + n] for k in range(0, len(payload), n)])

    def unpack_packets(self, packets: Sequence[bytes | None]) -> list[PhonemeEvent]:
        """Unpack N-byte packets; None or all-zero packets are treated as lost."""
        read = []
        for p in packets:
            try:
                read.append(self._read_units(p) if p else None)
            except CorruptPayload:
                read.append(None)

        g = self.anchor_grid_ms
        wrap = _WRAP_MS // g
        got = [k for k, r in enumerate(read) if r is not None]
        if not got:
            return []

        diffs = [(read[b][0] - read[a][0]) % wrap for a, b in zip(got, got[1:]) if b == a + 1]
        typical = float(np.median(diffs)) if diffs else (self.packet_bytes * 8 / 30.0) * 1000.0 / g

        shift: dict[int, int] = {}
        last = None
        for k in got:
            fg = read[k][0]
            expect = k * typical if last is None else last[1] + (k - last[0]) * typical
            if last is not None and k == last[0] + 1:
                at = last[1] + (fg - last[1]) % wrap
            else:
                at = fg + wrap * max(0, round((expect - fg) / wrap))
                if last is not None and at < last[1]:
                    at += wrap
            shift[k] = at - fg
            last = (k, at)

        out: list[PhonemeEvent] = []
        for idx, k in enumerate(got):
            fg, _end_rel, words = read[k]
            start_ms = (fg + shift[k]) * g
            nxt_ms = (read[k + 1][0] + shift[k + 1]) * g if (k + 1) in shift else None
            ev = self._words_to_events(
                words,
                start_ms,
                nxt_ms,
                add_bos=(idx == 0),
                add_eos=(idx == len(got) - 1),
            )
            if idx > 0 and out and ev:
                # Insert word space between consecutive packets if needed
                if ev[0].ph_id not in S.BREAKS:
                    out.append(PhonemeEvent(S.SPACE, ev[0].start_ms, 1, ANCHOR_CONF_Q8))
            out.extend(ev)
        return out
