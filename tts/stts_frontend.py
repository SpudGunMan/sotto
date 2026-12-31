"""Text to SottoTTS phoneme ids: the sotto-tts front end, spelled the way the voices learned.

The neural voices (c/tts/voices, tts/stts_ref.py) were trained on espeak-ng's en-us IPA. This
front end needs no espeak: it takes tts/frontend.py's words and phones (numbers, callsigns in
NATO, letter-to-sound rules), looks content words up first in tts/data/stts_lexicon.txt (CMUdict
pronunciations of the 20,000 most frequent English words that the rules get wrong), and writes
each phone as espeak writes it: stress marks just before the vowel, "ɑː" for a stressed AA, a
flapped t between vowels, "ᵻ" in -ed and -es endings, and espeak's own forms of the function
words ("ɐ", "ðə", "ʌv", "tə"; "ɪnðə" with no space). c/tts/sotto_tts.c sotto_tts_ids is the same
in C (tools/stts_fecheck.py compares them).

    ids, ipa = text_to_ids("Call AG7EW on 440.850.")
SPDX-License-Identifier: MIT
"""
import os
import re

from . import frontend as F
from . import stts_ref as R
from .phones import from_arpabet

HERE = os.path.dirname(os.path.abspath(__file__))
VOWELS = {"AA", "AE", "AH", "AO", "AW", "AY", "EH", "ER", "EY", "IH", "IY", "OW", "OY", "UH", "UW", "AX", "AXR"}
STRESSED = {"AA": "ɑː", "AE": "æ", "AH": "ʌ", "AO": "ɔː", "AW": "aʊ", "AY": "aɪ", "EH": "ɛ", "ER": "ɜː",
            "EY": "eɪ", "IH": "ɪ", "IY": "iː", "OW": "oʊ", "OY": "ɔɪ", "UH": "ʊ", "UW": "uː", "AX": "ə",
            "AXR": "ɚ"}
UNSTRESSED = dict(STRESSED, AA="ə", AH="ə", ER="ɚ", IY="i")
CONSONANTS = {"B": "b", "CH": "tʃ", "D": "d", "DH": "ð", "F": "f", "G": "ɡ", "HH": "h", "JH": "dʒ",
              "K": "k", "L": "l", "M": "m", "N": "n", "NG": "ŋ", "P": "p", "R": "ɹ", "S": "s",
              "SH": "ʃ", "T": "t", "TH": "θ", "V": "v", "W": "w", "Y": "j", "Z": "z", "ZH": "ʒ"}
SIBILANTS = {"S", "Z", "SH", "ZH", "CH", "JH"}
# espeak-ng's forms of the function words (frontend.FUNCTION) in running speech
FUNCTION_IPA = {
    "a": "ɐ",
    "an": "æn",
    "the": "ðə",
    "of": "ʌv",
    "to": "tə",
    "in": "ɪn",
    "on": "ɔn",
    "at": "æt",
    "by": "baɪ",
    "for": "fɔːɹ",
    "from": "fɹʌm",
    "with": "wɪð",
    "as": "æz",
    "and": "ænd",
    "or": "ɔːɹ",
    "but": "bˌʌt",
    "nor": "nˈɔːɹ",
    "so": "sˌoʊ",
    "if": "ɪf",
    "than": "ðɐn",
    "then": "ðˈɛn",
    "that": "ðæt",
    "this": "ðɪs",
    "these": "ðiːz",
    "those": "ðoʊz",
    "is": "ɪz",
    "am": "æm",
    "are": "ɑːɹ",
    "was": "wʌz",
    "were": "wɜː",
    "be": "biː",
    "been": "bˌɪn",
    "being": "bˌiːɪŋ",
    "have": "hæv",
    "has": "hɐz",
    "had": "hæd",
    "do": "dˈuː",
    "does": "dˈʌz",
    "did": "dˈɪd",
    "can": "kæn",
    "could": "kʊd",
    "will": "wɪl",
    "would": "wʊd",
    "shall": "ʃˌæl",
    "should": "ʃˌʊd",
    "may": "mˈeɪ",
    "might": "mˌaɪt",
    "must": "mˈʌst",
    "i": "ˈaɪ",
    "me": "mˌiː",
    "my": "maɪ",
    "we": "wiː",
    "us": "ˌʌs",
    "our": "ˌaʊɚ",
    "you": "juː",
    "your": "jʊɹ",
    "he": "hiː",
    "him": "hˌɪm",
    "his": "hɪz",
    "she": "ʃiː",
    "her": "hɜː",
    "it": "ɪt",
    "its": "ɪts",
    "they": "ðeɪ",
    "them": "ðˌɛm",
    "their": "ðɛɹ",
    "there": "ðɛɹ",
    "here": "hˈɪɹ",
    "not": "nˌɑːt",
    "no": "nˈoʊ",
    "what": "wʌt",
    "which": "wˌɪtʃ",
    "who": "hˌuː",
    "whom": "hˈuːm",
    "whose": "hˌuːz",
    "when": "wɛn",
    "where": "wˌɛɹ",
    "how": "hˌaʊ",
    "all": "ˈɔːl",
    "any": "ˌɛni",
    "some": "sˌʌm",
    "each": "ˈiːtʃ",
    "every": "ˈɛvɹi",
    "into": "ˌɪntʊ",
    "onto": "ˌɑːntʊ",
    "up": "ˌʌp",
    "down": "dˌaʊn",
    "out": "ˈaʊt",
    "over": "ˌoʊvɚ",
    "off": "ˈɔf",
    "about": "ɐbˌaʊt",
    "just": "dʒˈʌst",
}
JOIN_THE = {"of", "in", "on", "for", "from", "with", "that", "was"}   # "ɪnðə": no space before "the"
BEFORE_THE = {"for": "fɚ"}

_LEX = None


def lexicon():
    global _LEX
    if _LEX is None:
        _LEX = {}
        for line in open(os.path.join(HERE, "data", "stts_lexicon.txt"), encoding="utf-8"):
            if line.startswith(";") or not line.strip():
                continue
            w, *ph = line.split()
            _LEX[w] = [from_arpabet(s) for s in ph]
    return _LEX


def word_ipa(ph):
    """[(phone, stress)] -> espeak-style IPA"""
    out = []
    n = len(ph)
    for i, (p, s) in enumerate(ph):
        if p in VOWELS:
            out.append("ˈ" if s == 1 else "ˌ" if s == 2 else "")
            v = STRESSED[p] if s else UNSTRESSED[p]
            if (p == "IH" and not s and i == n - 2 and ph[-1][0] in ("D", "Z") and i > 0
                    and ph[i - 1][0] in SIBILANTS | {"T", "D"}):
                v = "ᵻ"                     # "twisted", "wishes"
            out.append(v)
        elif (p == "T" and 0 < i < n - 1 and (ph[i - 1][0] in VOWELS or ph[i - 1][0] == "R")
              and ph[i + 1][0] in VOWELS and not ph[i + 1][1]):
            out.append("ɾ")                 # "city", "better"
        else:
            out.append(CONSONANTS[p])
    return "".join(out)


def text_to_ipa(text):
    out = []
    for phrase in F.text_to_phrases(text):
        words = phrase["words"]
        s = ""
        for i, w in enumerate(words):
            t = w["text"].lower()
            nxt = words[i + 1]["text"].lower() if i + 1 < len(words) else ""
            if t in FUNCTION_IPA and not w["spell"]:
                s += BEFORE_THE.get(t, FUNCTION_IPA[t]) if nxt == "the" else FUNCTION_IPA[t]
                s += "" if nxt == "the" and t in JOIN_THE else " "
                continue
            ph = w["phones"]
            if w["content"]:
                ph = lexicon().get(re.sub(r"[^a-z']", "", t), ph)
            s += word_ipa(ph) + " "
        out.append(s.rstrip() + phrase["end"])
    return " ".join(out)


def text_to_ids(text):
    ipa = text_to_ipa(text)
    return R.ipa_to_ids(ipa)[0], ipa
