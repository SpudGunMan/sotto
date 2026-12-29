"""Oracle aligner: speech whose words are known -> timed SottoTTS phoneme events.

The words go through SottoTTS's own front end (tts/stts_frontend.py), so an event stream names
exactly the symbols the voices were trained on. PocketSphinx (pip install pocketsphinx; code and
bundled US English model under BSD-style licences) then finds where each phone lies. It serves only
as the aligner: it never picks a phone, and it is unrelated to the recognizers in recognizer.py.

timeline.py says how the tokens, stress marks and word spaces included, are laid on the clock.
SPDX-License-Identifier: MIT
"""
from __future__ import annotations

import json
import os
import re
import tempfile
from typing import Sequence

import numpy as np

from nascosto.contracts import SAMPLE_RATE_HZ, PhonemeEvent
from tts import stts_frontend, stts_ref
from tts.phones import from_arpabet

from . import symbols as S
from . import timeline

HERE = os.path.dirname(os.path.abspath(__file__))
# PocketSphinx places phone starts this much before the hand labels of the TIMIT sample
# (median over the matching phones of its 160 sentences; tools/measure.py --timit)
ALIGNER_BIAS_MS = 8
PAD_MS = 250
_ARPA = {"AX": "AH", "AXR": "ER", "IX": "IH", "DX": "T", "Q": "T"}     # to PocketSphinx's phones


def corpus_text() -> dict:
    with open(os.path.join(HERE, "data", "corpus_text.json"), encoding="utf-8") as f:
        return json.load(f)


def text_to_tokens(text: str, say: dict[str, str] | None = None) -> list[int]:
    """Words -> SottoTTS token ids. `say` overrides pronunciations: {word: "AA1 R M"}."""
    lex = stts_frontend.lexicon()
    old = {w: lex.get(w) for w in say or {}}
    try:
        for w, ph in (say or {}).items():
            lex[w] = [from_arpabet(p) for p in ph.split()]
        return stts_frontend.text_to_ids(text)[0]
    finally:
        for w, ph in old.items():
            if ph is None:
                lex.pop(w, None)
            else:
                lex[w] = ph


class OracleAligner:
    """Forced aligner. `align(pcm, text)` -> events; needs PocketSphinx."""

    def __init__(self):
        import pocketsphinx                     # fail here, not at the first clip
        self._ps = pocketsphinx

    def phone_spans(self, pcm: np.ndarray, words: Sequence[Sequence[str]]) -> list[tuple[int, int]]:
        """(start, end) in ms of every phone of `words`, each word a list of PocketSphinx phones."""
        names = [f"w{k}" for k in range(len(words))]
        with tempfile.NamedTemporaryFile("w", suffix=".dict") as f:     # these words and no others
            f.write("".join(f"{n} {' '.join(w)}\n" for n, w in zip(names, words)))
            f.flush()
            wide = 1e-100                       # a known sentence: keep every path alive
            d = self._ps.Decoder(lm=None, loglevel="FATAL", samprate=SAMPLE_RATE_HZ, dict=f.name,
                                 bestpath=False, beam=wide, pbeam=wide, wbeam=wide)
        pad = np.zeros(SAMPLE_RATE_HZ * PAD_MS // 1000, np.float32)
        x = np.concatenate([pad, np.asarray(pcm, np.float32), pad])
        x = x + np.random.default_rng(0).normal(0, 2e-4, len(x))        # digital silence upsets it
        raw = (np.clip(x, -1, 1) * 32767).astype("<i2").tobytes()
        d.set_align_text(" ".join(names))
        for stage in range(2):                  # words, then phones inside them
            if stage:
                d.set_alignment()
            d.start_utt()
            d.process_raw(raw, full_utt=True)
            d.end_utt()
            if not stage and d.hyp() is None:   # (asking again after the second pass crashes it)
                raise RuntimeError("the text does not fit the speech")
        shift = ALIGNER_BIAS_MS - PAD_MS
        out = [(p.start * 10 + shift, (p.start + p.duration) * 10 + shift)
               for w in d.get_alignment() if re.match(r"w\d", w.name) for p in w]
        if len(out) != sum(map(len, words)):
            raise RuntimeError("the aligner lost a phone")
        return out

    def align(self, pcm: np.ndarray, text: str, say: dict[str, str] | None = None) -> list[PhonemeEvent]:
        return self.align_tokens(pcm, text_to_tokens(text, say))

    def align_tokens(self, pcm: np.ndarray, ids: Sequence[int]) -> list[PhonemeEvent]:
        words: list[list[str]] = []
        new = True
        for e in timeline.parse(ids):
            if e.is_break:
                new = True
                continue
            if new:
                words.append([])
                new = False
            name = S.to_phones(ids[e.a:e.b])[0]
            words[-1].append(_ARPA.get(name, name))
        end = len(pcm) * 1000 // SAMPLE_RATE_HZ
        spans = [(max(0, min(s, end - 1)), max(1, min(e, end))) for s, e in self.phone_spans(pcm, words)]
        return timeline.from_phone_spans(ids, spans, end)


def reference_events() -> dict[str, list[PhonemeEvent]]:
    """The committed oracle events of the eight manifest clips (tools/make_reference.py)."""
    with open(os.path.join(HERE, "data", "reference_events.json"), encoding="utf-8") as f:
        d = json.load(f)
    return {c: [PhonemeEvent(*e) for e in ev] for c, ev in d["clips"].items()}
