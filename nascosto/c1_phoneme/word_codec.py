"""Word + Phoneme-Escape Arithmetic Codec with Sparse Timing Anchors.

Encodes spoken utterances at ~20-30 bit/s (prose and amateur radio) using:
  1. A word predictor (data/word_tables.npz, made by tools/train_word_tables.py): how likely each of 65,000 words is
     after the two before it, once as books have it and once as talks do, in whole numbers, over the existing 32-bit
     integer arithmetic coder (coder.py). It leans on whichever has foreseen the message better so far.
  2. A list of 150,000 rarer words, mostly names, whose chances don't depend on what stands before them.
  3. Clean phoneme escape (falling back to C1's 5-gram phoneme coder in model.py, with an
     in-utterance OOV recency cache) for all other words, so 100% of arbitrary speech roundtrips losslessly.
  4. Deterministic-schedule sparse timing anchors on a 20-40 ms grid (default every ~800 ms),
     coded as signed residuals relative to expected word durations (~3-5 bit/s).
  5. Both single-stream mode and standalone N-byte packets (e.g. 16 bytes for C2 blocks;
     N zero bytes = lost packet).

Phonemes don't say which of "right", "write" and "rite" was meant, and the listener can't tell either, so pack() sends
whichever is likeliest where it stands.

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
import zlib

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

_ESCAPE = TOTAL // 100                         # chance of a word the predictor doesn't have
_SPELLED = TOTAL * 3 // 8                      # ... and of such a word being spelled in phonemes: not in the list either
_EVEN = 1 << 15                                # a lean halfway between the two tables, of 1 << 16
_ESCAPE_BITS = 40.0                            # about what one costs, for choosing between spellings
_BUCKET = 256                                  # words are coded as a bucket, then a place in it
_SAME_SOUND = 6                                # spellings of one sound that are weighed
_BEAM = 8


@dataclass(frozen=True)
class TimedWord:
    """One timed word (or raw phoneme-escaped chunk) in an utterance."""
    text: str
    start_ms: int
    end_ms: int
    ph_ids: tuple[int, ...] = ()


class _Trigrams:
    """A trigram model with back-off."""

    def __init__(self, z, name: str):
        chance, backoff = z["chance"], z["backoff"]
        get = lambda k: z[f"{name}_{k}"]
        rows = lambda n: np.concatenate([[0], np.cumsum(get(n), dtype=np.int64)])
        self._uni, self._uni_b = chance[get("uni_q")], backoff[get("uni_b")]
        self._bi_at, self._bi_word = rows("bi_n"), np.cumsum(get("bi_step"), dtype=np.uint16)
        self._bi, self._bi_b = get("bi_q"), get("bi_b")
        self._tri_at, self._tri_word = rows("tri_n"), np.cumsum(get("tri_step"), dtype=np.uint16)
        self._tri = get("tri_q")
        self._chance, self._backoff = chance, backoff

    @lru_cache(maxsize=128)
    def weights(self, before: int, last: int) -> tuple[np.ndarray, int]:
        """(a weight for every word, their sum) after the words before and last; -1: not known."""
        w = self._uni
        if last >= 0:
            a, b = self._bi_at[last], self._bi_at[last + 1]
            w = w * self._uni_b[last] >> 16
            w[self._bi_word[a:b]] = self._chance[self._bi[a:b]]
            if before >= 0:
                a, b = self._bi_at[before], self._bi_at[before + 1]
                k = a + int(np.searchsorted(self._bi_word[a:b], last))
                if k < b and self._bi_word[k] == last:
                    a, b = self._tri_at[k], self._tri_at[k + 1]
                    w = w * self._backoff[self._bi_b[k]] >> 16
                    w[self._tri_word[a:b]] = self._chance[self._tri[a:b]]
        w = np.maximum(w, 1)
        return w, int(w.sum())


class WordTables:
    """The word predictor, in integers only, so both ends agree to the last bit.

    A word's number is its place in vocab_list. The first n_vocab are the predictor's; the list of rarer words starts at
    first_rare. lean: how far to believe the books' table rather than the talks', of 1 << 16."""

    def __init__(self, path: str = WORD_TABLES_PATH):
        with np.load(path) as z:
            words = lambda k: z[k].tobytes().decode("utf-8").split("\n")
            known, rare = words("vocab_utf8"), words("rare_utf8")
            self._books, self._talks = _Trigrams(z, "books"), _Trigrams(z, "talks")
            self._rare_w = z["chance"][z["rare_q"]]
            self._rare_sound = z["rare_sound"].astype(np.uint32) @ np.array([1, 1 << 8, 1 << 16], np.uint32)
        self.n_vocab: int = len(known)
        self.start: int = self.n_vocab                  # stands before the first word
        self.first_rare: int = self.n_vocab + 1
        self.vocab_list: list[str] = known + [""] + rare
        self.vocab: dict[str, int] = {w: i for i, w in enumerate(self.vocab_list) if w}
        self._starts = np.arange(0, self.n_vocab, _BUCKET)
        self._rare_sums = np.add.reduceat(self._rare_w, np.arange(0, len(rare), _BUCKET))
        self._by_sound = np.argsort(self._rare_sound, kind="stable")

    def _known(self, wid: int) -> int:
        return wid if wid <= self.n_vocab else -1

    @lru_cache(maxsize=128)
    def weights(self, before: int, last: int, lean: int = _EVEN) -> tuple[np.ndarray, np.ndarray]:
        """(a weight for every word, their sums by bucket) after the words before and last; -1: not known."""
        before, last = self._known(before), self._known(last)
        (a, na), (b, nb) = self._books.weights(before, last), self._talks.weights(before, last)
        fa = ((lean + (1 << 10)) >> 11) + 1             # in 33 steps of nearly equal size, so that tables can be kept
        w = np.maximum(a * (fa * nb >> 24) + b * ((34 - fa) * na >> 24) >> 8, 1)
        return w, np.add.reduceat(w, self._starts)

    def learn(self, before: int, last: int, wid: int, lean: int) -> int:
        """The lean after a word: by how likely each table had held it, and a little back to the middle."""
        if not 0 <= wid < self.n_vocab:
            return lean
        before, last = self._known(before), self._known(last)
        (a, na), (b, nb) = self._books.weights(before, last), self._talks.weights(before, last)
        pa, pb = lean * int(a[wid]) * nb, ((1 << 16) - lean) * int(b[wid]) * na
        return (31 * (pa << 16) // (pa + pb) + _EVEN) >> 5

    def bits(self, before: int, last: int, wid: int, lean: int = _EVEN) -> float:
        """About what a word costs."""
        if wid >= self.first_rare:
            k = wid - self.first_rare
            return math.log2(TOTAL / _ESCAPE * TOTAL / (TOTAL - _SPELLED) * int(self._rare_sums.sum()) / int(self._rare_w[k]))
        w, sums = self.weights(before, last, lean)
        return math.log2(int(sums.sum()) / int(w[wid]))

    @staticmethod
    def _shares(w: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
        """Weights as (cum, freq) of a table for the coder: every one at least 1, all of them TOTAL."""
        freq = 1 + w * (TOTAL - len(w)) // int(w.sum())
        freq[int(np.argmax(w))] += TOTAL - int(freq.sum())
        return np.cumsum(freq) - freq, freq

    @lru_cache(maxsize=4096)
    def table(self, before: int, last: int, bucket: int = -1, lean: int = _EVEN) -> tuple[np.ndarray, np.ndarray]:
        """The coder's table for the bucket, or with one given, for the words in it."""
        w, sums = self.weights(before, last, lean)
        return self._shares(sums if bucket < 0 else w[bucket * _BUCKET:(bucket + 1) * _BUCKET])

    @lru_cache(maxsize=1024)
    def rare_table(self, bucket: int = -1) -> tuple[np.ndarray, np.ndarray]:
        """The same for the list of rarer words."""
        return self._shares(self._rare_sums if bucket < 0 else self._rare_w[bucket * _BUCKET:(bucket + 1) * _BUCKET])

    @lru_cache(maxsize=4096)
    def rare_words(self, sound: tuple[str, ...]) -> list[str]:
        """The rarer words that sound like this, commonest first."""
        h = sound_hash(sound)
        a, b = (np.searchsorted(self._rare_sound, h, side, sorter=self._by_sound) for side in ("left", "right"))
        words = [self.vocab_list[self.first_rare + int(k)] for k in self._by_sound[a:b]]
        return [w for w in words if sound_of(w) == sound]


def sound_hash(sound: Sequence[str]) -> int:
    return zlib.crc32(" ".join(sound).encode()) & 0xFFFFFF


def sound_of(word: str) -> tuple[str, ...]:
    """The phones it is known by here, whatever espeak-ng makes of it."""
    return tuple(S.fold(S.to_phones(_spell_fallback(word))))


@lru_cache(maxsize=1)
def word_tables() -> WordTables:
    return WordTables()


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
def _reverse_phone_map() -> dict[tuple[str, ...], list[tuple[str, ...]]]:
    """Folded phone tuple -> the words that sound like it, commonest first."""
    wt = word_tables()
    rev: dict[tuple[str, ...], list[tuple[str, ...]]] = {}
    for w in wt.vocab_list[:wt.n_vocab]:
        key = sound_of(w)
        if key and len(rev.setdefault(key, [])) < _SAME_SOUND:
            rev[key].append((w,))
    # Also map stts_frontend's JOIN_THE compounds ("in the", "of the", ...) to 2 vocab words
    the_toks = _spell_fallback("the")
    for w in stts_frontend.JOIN_THE:
        w_ipa = stts_frontend.BEFORE_THE.get(w, stts_frontend.FUNCTION_IPA.get(w, ""))
        if w not in wt.vocab or not w_ipa:
            continue
        w_toks = _strip_edge_tokens(R.ipa_to_ids(w_ipa)[0])
        key = tuple(S.fold(S.to_phones(w_toks + the_toks)))
        if key:
            rev.setdefault(key, []).append((w, "the"))
    return rev


def _events_to_timed_words(events: Sequence[PhonemeEvent]) -> tuple[list[TimedWord], int]:
    """Split a PhonemeEvent sequence into word chunks (matching vocab words or raw phoneme escape)."""
    ev = list(events)
    if not ev:
        return [], 0
    end_ms = max(e.start_ms + e.dur_ms for e in ev)
    chunks: list[list[PhonemeEvent]] = [[]]
    for e in ev:
        if e.ph_id not in S.BREAKS:
            chunks[-1].append(e)
        elif chunks[-1]:
            chunks.append([])
    chunks = [c for c in chunks if c]
    rev = _reverse_phone_map()
    wt = word_tables()
    said = []
    for c in chunks:
        sound = tuple(S.fold(S.to_phones(tuple(e.ph_id for e in c))))
        said.append(rev.get(sound) or [(w,) for w in wt.rare_words(sound)[:_SAME_SOUND]])

    words: list[TimedWord] = []
    for ch, text in zip(chunks, _likeliest(said)):
        start = ch[0].start_ms
        end = max(start + 1, ch[-1].start_ms + ch[-1].dur_ms)
        if not text:
            words.append(TimedWord(text="", start_ms=start, end_ms=end, ph_ids=tuple(e.ph_id for e in ch)))
        elif len(text) == 1:
            words.append(TimedWord(text=text[0], start_ms=start, end_ms=end, ph_ids=tuple(e.ph_id for e in ch)))
        else:
            mid = (start + end) // 2
            words.append(TimedWord(text=text[0], start_ms=start, end_ms=max(start + 1, mid)))
            words.append(TimedWord(text=text[1], start_ms=mid, end_ms=max(mid + 1, end)))
    return words, end_ms


def _likeliest(said: Sequence[Sequence[tuple[str, ...]]]) -> list[tuple[str, ...]]:
    """One choice of words for each chunk, () where there is none: those that together cost the fewest bits."""
    wt = word_tables()
    beam: list[tuple[float, int, int, tuple]] = [(0.0, -1, wt.start, ())]
    for choices in said:
        new: dict[tuple[int, int], tuple] = {}
        for cost, before, last, path in beam:
            for text in choices or [()]:
                c, a, b = cost, before, last
                for w in text:
                    c += wt.bits(a, b, wt.vocab[w])
                    a, b = b, wt.vocab[w]
                if not text:
                    c, a, b = c + _ESCAPE_BITS, b, -1
                if (a, b) not in new or c < new[a, b][0]:
                    new[a, b] = (c, a, b, (path, text))
        beam = sorted(new.values(), key=lambda x: x[0])[:_BEAM]
    out, path = [], beam[0][3]
    while path:
        path, text = path
        out.append(text)
    return out[::-1]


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
    """Word + Phoneme-Escape arithmetic codec with sparse timing anchors.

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
        lm=None,
    ):
        if packet_bytes is not None and packet_bytes < 8:
            raise ValueError("WordCodec packets need at least 8 bytes")
        if anchor_grid_ms < 5 or anchor_grid_ms > 200:
            raise ValueError(f"invalid anchor_grid_ms: {anchor_grid_ms}")
        self.packet_bytes = packet_bytes
        self.anchor_interval_ms = anchor_interval_ms
        self.anchor_grid_ms = anchor_grid_ms
        self.espeak = espeak
        self.lm = lm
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

    def _code_word_id(self, io: _Out, before: int, last: int, lean: int, wid: int | None = None) -> int:
        """Encode or decode a word's number, or -1 for one spelled in phonemes."""
        wt = self._wt
        first, table = 0, lambda *k: wt.table(before, last, *(k or (-1,)), lean)
        if io.flag(_ESCAPE, None if wid is None else not 0 <= wid < wt.n_vocab):
            if io.flag(_SPELLED, None if wid is None else wid < 0):
                return -1
            first, table = wt.first_rare, wt.rare_table
        at = None if wid is None else wid - first
        k = io.index(*table(), None if at is None else at // _BUCKET)
        return first + k * _BUCKET + io.index(*table(k), None if at is None else at % _BUCKET)

    def _first(self) -> tuple[int, int]:
        """The two words before the first: a packet by itself may begin anywhere in a sentence."""
        return -1, self._wt.start if self.packet_bytes is None else -1

    # -------------------------------------------------------------- unit preparation
    def _prepare_units(self, words: Sequence[TimedWord]) -> list[tuple[int | str, tuple[int, ...], int, int]]:
        """TimedWord[] -> [(wid_or_-1, esc_ph_ids, start_ms, end_ms)], or [(text, (), start_ms, end_ms)] for lm."""
        if self.lm is not None:
            lm_units: list[tuple[int | str, tuple[int, ...], int, int]] = []
            for tw in words:
                text = re.sub(r"[^a-z']+", "", tw.text.strip().lower()).strip("'")
                if text:
                    lm_units.append((text, (), tw.start_ms, tw.end_ms))
            return lm_units
        wt = self._wt
        units: list[tuple[int | str, tuple[int, ...], int, int]] = []
        for tw in words:
            text = tw.text.strip().lower()
            if not text:
                if tw.ph_ids:
                    units.append((-1, tuple(tw.ph_ids), tw.start_ms, tw.end_ms))
                continue
            wid = wt.vocab.get(text, -1)
            if wid >= 0:
                units.append((wid, (), tw.start_ms, tw.end_ms))
                continue
            ph = tuple(tw.ph_ids) if tw.ph_ids else spell_words([text], espeak=self.espeak)[0]
            if ph:
                units.append((-1, ph, tw.start_ms, tw.end_ms))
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
    def _write_units_lm(self, units: Sequence[tuple[int | str, tuple[int, ...], int, int]],
                        end_ms: int) -> list[int]:
        io = _Out()
        g = self.anchor_grid_ms
        io.pick(*_VALID)
        first_ms = units[0][2] if units else 0
        first_grid = (first_ms + g // 2) // g
        if self.packet_bytes is not None:
            wrap = _WRAP_MS // g
            io.bits((wrap - 1).bit_length(), first_grid % wrap)
        else:
            _golomb(io, first_grid, 0)

        words = [str(u[0]) for u in units]
        self.lm.encode_text(io, " ".join(words))

        if self.packet_bytes is None:
            cum_exp_ms = sum(_expected_word_ms(_spell_fallback(w)) for w in words)
            pred_end = first_grid * g + cum_exp_ms
            delta_end = int(round((end_ms - pred_end) / g))
            self._code_anchor_delta(io, delta_end)
        return io.c.finish()

    def _read_units_lm(self, data: bytes):
        io = _In(data)
        g = self.anchor_grid_ms
        if io.c.target() < _VALID[0]:
            raise CorruptPayload("no packet here")
        io.pick(*_VALID)

        if self.packet_bytes is not None:
            wrap = _WRAP_MS // g
            first_grid = io.bits((wrap - 1).bit_length()) % wrap
        else:
            first_grid = _golomb(io, None, 0)

        text = self.lm.decode_text(io)
        words = [[w, None, None] for w in text.split() if w]

        end_rel = None
        if self.packet_bytes is None:
            cum_exp_ms = sum(_expected_word_ms(_spell_fallback(w[0])) for w in words)
            delta_end = self._code_anchor_delta(io)
            end_rel = max(20, cum_exp_ms + delta_end * g)

        if io.c.overrun:
            raise CorruptPayload("payload overrun")
        return first_grid, end_rel, words

    def _write_units(self, units: Sequence[tuple[int | str, tuple[int, ...], int, int]],
                     end_ms: int) -> list[int]:
        if self.lm is not None:
            return self._write_units_lm(units, end_ms)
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

        before, last = self._first()
        lean = _EVEN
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
            if idx > 0:
                cum_exp_ms += flush_pending_dur()

            self._more_tok(io, True)
            self._code_word_id(io, before, last, lean, wid)
            lean = wt.learn(before, last, wid, lean)
            if wid < 0:
                self._code_escape_phones(io, oov_cache, esc_ph)
                pending_ph = esc_ph
                pending_text = None
            else:
                pending_text = wt.vocab_list[wid]
                pending_ph = None

            # Deterministic sparse anchor at word starts once expected duration >= anchor_interval_ms
            if (idx > 0 and self.anchor_interval_ms is not None
                    and cum_exp_ms >= self.anchor_interval_ms):
                pred_ms = last_anchor_ms + cum_exp_ms
                delta_grid = int(round((w_start_ms - pred_ms) / g))
                self._code_anchor_delta(io, delta_grid)
                last_anchor_ms = max(last_anchor_ms, pred_ms + delta_grid * g)
                cum_exp_ms = 0

            before, last = last, wid

        self._more_tok(io, False)
        cum_exp_ms += flush_pending_dur()

        # In stream mode, also pin the utterance end time
        if self.packet_bytes is None:
            pred_end = last_anchor_ms + cum_exp_ms
            delta_end = int(round((end_ms - pred_end) / g))
            self._code_anchor_delta(io, delta_end)

        return io.c.finish()

    def _read_units(self, data: bytes):
        if self.lm is not None:
            return self._read_units_lm(data)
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

        before, last = self._first()
        lean = _EVEN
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
            wid = self._code_word_id(io, before, last, lean)
            lean = wt.learn(before, last, wid, lean)
            text, ph = (wt.vocab_list[wid], None) if wid >= 0 else (None, self._code_escape_phones(io, oov_cache))
            if words:
                cum_exp_ms += _expected_word_ms(self._word_schedule_phones(words[-1]))
            anchor_rel = None
            if words and self.anchor_interval_ms is not None and cum_exp_ms >= self.anchor_interval_ms:
                pred = last_anchor_ms + cum_exp_ms
                delta = self._code_anchor_delta(io)
                last_anchor_ms = max(last_anchor_ms, pred + delta * g)
                anchor_rel = last_anchor_ms
                cum_exp_ms = 0
            words.append([text, ph, anchor_rel])
            before, last = last, wid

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
        units = self._prepare_units(words)
        if not units:
            return []
        cuts = range(1, len(units) + 1)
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
