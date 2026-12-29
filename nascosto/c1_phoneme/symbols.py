"""Symbol classes over the 64-symbol SottoTTS table, and the folding used to score phone errors.

A token stream (PhonemeEvent.ph_id) mixes four kinds of symbol: phones, the length mark, stress
marks, and breaks (word space, punctuation, BOS/EOS). `to_phones` reads such a stream as spoken
phones: affricates and diphthongs, which the table spells with two symbols, become one phone each,
and marks and breaks vanish. `FOLD` then merges the phones that phone error rates customarily merge
(the 39-phone TIMIT set of Lee and Hon, 1989).
SPDX-License-Identifier: MIT
"""
from __future__ import annotations

from typing import Iterable, Sequence

from nascosto.contracts import PHONEME_SYMBOLS

ID = {s: i for i, s in enumerate(PHONEME_SYMBOLS)}
BOS, EOS, SPACE = ID["^"], ID["$"], ID[" "]
STRESS1, STRESS2, LONG = ID["ˈ"], ID["ˌ"], ID["ː"]
BREAKS = frozenset(list(range(0, 10)) + list(range(60, 64)))   # BOS EOS space . , ? ! : ; - ( ) " —
STRESS = frozenset((STRESS1, STRESS2))
CONSONANTS = frozenset(range(13, 41))
VOWELS = frozenset(range(41, 60))
PHONES = CONSONANTS | VOWELS
PAUSES = frozenset(ID[c] for c in "^$.,?!:;-—")               # breaks that can hold silence

# two-symbol phones of the table's espeak spelling
DIGRAPHS = {"tʃ": "CH", "dʒ": "JH", "eɪ": "EY", "aɪ": "AY", "aʊ": "AW", "oʊ": "OW", "ɔɪ": "OY"}
_SINGLE = {
    "p": "P", "b": "B", "t": "T", "d": "D", "k": "K", "ɡ": "G", "g": "G", "c": "K", "ʔ": "Q",
    "ɾ": "DX", "f": "F", "v": "V", "θ": "TH", "ð": "DH", "s": "S", "z": "Z", "ʃ": "SH", "ʒ": "ZH",
    "h": "HH", "x": "HH", "m": "M", "n": "N", "ŋ": "NG", "l": "L", "ɹ": "R", "r": "R", "w": "W",
    "j": "Y", "i": "IY", "ɪ": "IH", "e": "EY", "ɛ": "EH", "æ": "AE", "a": "AA", "ɑ": "AA",
    "ɒ": "AA", "ɔ": "AO", "o": "OW", "ʊ": "UH", "u": "UW", "ʌ": "AH", "ə": "AX", "ɚ": "AXR",
    "ɜ": "ER", "ɐ": "AX", "ᵻ": "IX", "ᵊ": "AX",
}
# Lee and Hon's merges, as far as these phones need them. The glottal stop is dropped, as there.
FOLD = {"AX": "AH", "AXR": "ER", "IX": "IH", "AO": "AA", "ZH": "SH", "Q": None}


def to_phones(ids: Iterable[int], spans: Sequence[tuple[int, int]] | None = None):
    """Token ids -> phone names; with `spans` [(start, end)] per token, -> [(name, start, end)].

    A length mark, or the second half of a digraph, extends the phone before it. Two symbols form
    a digraph only when nothing stands between them, so "t ʃ" across a word space stays two.
    """
    out: list[list] = []
    prev = ""                                   # symbol just before, "" after a mark or break
    for k, i in enumerate(ids):
        s = PHONEME_SYMBOLS[i]
        a, b = spans[k] if spans is not None else (0, 0)
        if prev + s in DIGRAPHS and prev:
            out[-1][0], out[-1][2] = DIGRAPHS[prev + s], b
            prev = ""
        elif i == LONG and out:
            out[-1][2] = b
        elif i in PHONES:
            out.append([_SINGLE[s], a, b])
            prev = s
        else:
            prev = ""
    return [tuple(p) for p in out] if spans is not None else [p[0] for p in out]


def fold(phones: Iterable[str]) -> list[str]:
    """Phone names folded to the 39-phone scoring set."""
    return [q for q in (FOLD.get(p, p) for p in phones) if q]


def align_ops(ref: Sequence, hyp: Sequence) -> list[tuple[str, int, int]]:
    """Levenshtein alignment: [(op, ref index, hyp index)] with op in "=SDI" (index -1 if absent)."""
    n, m = len(ref), len(hyp)
    d = [list(range(m + 1))]
    for i in range(1, n + 1):
        row = [i]
        for j in range(1, m + 1):
            row.append(min(d[i - 1][j - 1] + (ref[i - 1] != hyp[j - 1]), d[i - 1][j] + 1, row[-1] + 1))
        d.append(row)
    ops, i, j = [], n, m
    while i or j:
        if i and j and d[i][j] == d[i - 1][j - 1] + (ref[i - 1] != hyp[j - 1]):
            i, j = i - 1, j - 1
            ops.append(("=" if ref[i] == hyp[j] else "S", i, j))
        elif i and d[i][j] == d[i - 1][j] + 1:
            i -= 1
            ops.append(("D", i, -1))
        else:
            j -= 1
            ops.append(("I", -1, j))
    return ops[::-1]


def edits(ref: Sequence, hyp: Sequence) -> int:
    return sum(op != "=" for op, _, _ in align_ops(ref, hyp))
