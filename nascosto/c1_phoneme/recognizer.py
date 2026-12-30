"""Streaming phoneme recognizers: speech in, timed SottoTTS phoneme events out as they settle.

Everything downstream sees only `Recognizer` (reset, accept, finish). A small custom model takes
the place of these three by filling in `_decode` (or the whole class):

  CtcPhones    any CTC phone model in ONNX, fed a sliding window. Built for ZIPA small, int8.
  CtcWords     a cache-aware streaming CTC word model (NVIDIA FastConformer, 80 ms), then the
               SottoTTS front end turns each word into phonemes. Needs sherpa-onnx.
  TinyPhones   a 3-million-weight streaming transducer over ARPAbet phones. Needs sherpa-onnx.

The models are not in this repository; README.md lists where each comes from, its size and its
licence. Each class takes the folder that the model's archive unpacks to.

A recognizer says roughly when it heard each phone. `_Placer` then puts the phone boundaries
where the spectrum changes, weighed against each phone's usual length (model.py), and gives
silences to breaks. Models that hear only phones get word spaces and stress from spelling.py.
SPDX-License-Identifier: MIT
"""
from __future__ import annotations

import glob
import os
import re
from typing import NamedTuple, Protocol, Sequence, runtime_checkable

import numpy as np

from nascosto.contracts import SAMPLE_RATE_HZ, PhonemeEvent
from tts import stts_frontend, stts_ref
from tts.phones import from_arpabet

from . import symbols as S
from . import timeline
from .spelling import spell
from .model import features, tables

HOP = SAMPLE_RATE_HZ // 100


@runtime_checkable
class Recognizer(Protocol):
    def reset(self) -> None:
        """Start a new utterance at time 0."""

    def accept(self, pcm: np.ndarray) -> list[PhonemeEvent]:
        """Take the next 16 kHz samples; return the events that will not change any more."""

    def finish(self) -> list[PhonemeEvent]:
        """End of the utterance: return the rest."""


class Heard(NamedTuple):
    """One phone as a model reports it."""
    marks: tuple[int, ...]      # stress marks and breaks before it
    ids: tuple[int, ...]        # its one or two symbols
    at_ms: float                # about where it starts
    conf: int = 255


class _Placer:
    """Puts boundaries between phones whose rough starts are known, a stretch at a time."""
    HOLD = 3                    # phones kept back until more is heard
    SILENCE, SILENCE_MS = 0.3, 120      # quiet: this far up from the noise floor to the speech level

    def __init__(self, spread_ms: float, bare: bool = False):
        self.spread, self.bare = spread_ms, bare        # bare: the model gives no stress or spaces
        self.sent: list[int] = []
        self.pcm = np.zeros(0, np.float32)
        self.items: list[Heard] = []
        self.t0, self.begun = 0, False
        self.last = ""              # symbol before the next phone

    def add(self, heard: Sequence[Heard]) -> None:
        for h in heard:
            # two phones that would read as one ("t" + "ʃ" in "that she") have a word space between
            if not h.marks and self.last + S.PHONEME_SYMBOLS[h.ids[0]] in S.DIGRAPHS and self.last:
                h = h._replace(marks=(S.SPACE,))
            self.last = S.PHONEME_SYMBOLS[h.ids[-1]] if len(h.ids) == 1 else ""
            self.items.append(h)

    def _frames(self):
        n = len(self.pcm) // HOP
        x = np.concatenate([self.pcm[:n * HOP], np.zeros(400 - HOP, np.float32)])
        f = np.lib.stride_tricks.sliding_window_view(x, 400)[::HOP][:n] * np.hanning(400)
        p = np.abs(np.fft.rfft(f, 512)) ** 2
        edge = np.unique(np.round(np.geomspace(4, 220, 21)).astype(int))
        band = 10 * np.log10(np.add.reduceat(p[:, :221], edge[:-1], axis=1) + 1e-7)
        return band, 10 * np.log10(p.sum(1) + 1e-7)

    def _speech(self, level, upto) -> list[tuple[int, int]]:
        """Stretches of frames [a, b) that aren't silence, from t0 on."""
        a = self.t0 // 10
        lv = level[a:upto]
        if not len(lv):
            return []
        floor, loud = np.percentile(level, (3, 95))
        quiet = lv < floor + self.SILENCE * (loud - floor)
        out, k = [], 0
        while k < len(quiet):
            if quiet[k]:
                e = k
                while e < len(quiet) and quiet[e]:
                    e += 1
                if (e - k) * 10 >= self.SILENCE_MS or k == 0 and not self.begun:
                    k = e
                    if out:
                        out.append(None)
                    continue
            if not out or out[-1] is None:
                if out:
                    out.pop()
                out.append([k, k])
            out[-1][1] = k = k + 1
        return [(a + r[0], a + r[1]) for r in out if r]

    def _tile(self, change, items, feats, a, b) -> list[int]:
        """Starts of `items` (frames) that tile [a, b)."""
        n = len(items)
        if b - a < 2 * n:
            return [a + (b - a) * k // n for k in range(n)]
        t = tables()
        mu = [np.log(max(20, t.mean_ms(f))) for f in feats]
        size = b - a + 1
        d = np.arange(size)
        best = np.full(size, np.inf)
        best[0] = 0
        back = []
        pos = (a + d) * 10.0
        for k in range(n):
            lc = np.where(d >= 2, (np.log(np.maximum(d, 1) * 10.0) - mu[k]) ** 2 / (2 * 0.4 ** 2), np.inf)
            m = best[None, :] + np.where(d[:, None] >= d[None, :], lc[np.abs(d[:, None] - d[None, :])], np.inf)
            frm = np.argmin(m, 1)
            best = m[d, frm]
            back.append(frm)
            if k + 1 < n:
                best = best + (pos - items[k + 1].at_ms) ** 2 / (2 * self.spread ** 2) - change[a:b + 1][:size]
        q, starts = size - 1, []
        for k in range(n - 1, -1, -1):
            q = int(back[k][q])
            starts.append(a + q)
        return starts[::-1]

    def settle(self, final: bool) -> list[PhonemeEvent]:
        """Events for the phones that are certain."""
        keep = 0 if final else self.HOLD
        items = self.items
        if len(items) <= keep and not final:
            return []
        band, level = self._frames()
        upto = len(level) if final else min(len(level), int(items[-1].at_ms) // 10 + 1)
        speech = self._speech(level, upto)
        if not speech or not items:
            speech = [(self.t0 // 10, max(upto, self.t0 // 10 + 1))]
        ahead = np.roll(band, -2, 0)
        behind = np.roll(band, 2, 0)
        change = np.abs(ahead - behind).mean(1)
        change[:2] = change[-2:] = 0
        change = np.append(change / (change.mean() + 1e-6), 0)
        # every phone goes to the stretch nearest to where it was heard, in order
        group: list[list[int]] = [[] for _ in speech]
        g = 0
        for k, h in enumerate(items):
            f = h.at_ms / 10 + 3
            while g + 1 < len(speech) and f - speech[g][1] > speech[g + 1][0] - f:
                g += 1
            group[g].append(k)
        starts, ends = [0] * len(items), [0] * len(items)
        full, elem_of = [], []
        for h in items:
            elem_of.append(len(full) + len(h.marks))
            full += [*h.marks, *h.ids]
        el = timeline.parse(full)
        where = {e.a: k for k, e in enumerate(el)}
        feats = []
        for k in range(len(items)):
            j = where[elem_of[k]]
            feats.append(features(full, el[j - 1] if j else None, el[j], el[j + 1] if j + 1 < len(el) else None))
        used = [(r, m) for r, m in zip(speech, group) if m]
        for (a, b), m in used:
            s = self._tile(change, [items[k] for k in m], [feats[k] for k in m], a, b)
            for j, k in enumerate(m):
                starts[k] = s[j] * 10
                ends[k] = (s[j + 1] if j + 1 < len(m) else b) * 10
        n = len(items) - keep
        if self.bare and items:
            pause = [False] + [starts[k] > ends[k - 1] for k in range(1, len(items))]
            pause[0] = self.begun and starts[0] > self.t0
            items = [h._replace(marks=m, ids=i) for h, (m, i) in
                     zip(items, spell(self.sent, [h.ids for h in items], pause))]
        ids, stops, confs, t = [], [], [], self.t0
        for k in range(n):
            h, marks = items[k], list(items[k].marks)
            if starts[k] > t and not (marks and marks[0] in S.BREAKS):
                marks.insert(0, S.ID[","] if self.begun else S.BOS)
            elif not self.begun and not (marks and marks[0] == S.BOS):
                marks.insert(0, S.BOS)
            self.begun = True
            if marks and marks[0] in S.BREAKS:
                stops.append(max(t, starts[k]))
                confs.append(255)
                t = stops[-1]
            ids += [*marks, *h.ids]
            nxt = starts[k + 1] if k + 1 < len(items) else ends[k]
            gap = k + 1 < len(items) and nxt > ends[k]
            t = max(t + 2 * len(h.ids), ends[k] if gap or k + 1 == len(items) else nxt)
            stops.append(t)
            confs.append(h.conf)
        if final:
            if not self.begun:
                ids.append(S.BOS)
            else:
                ids.append(S.ID["."])
            ids.append(S.EOS)
            stops.append(max(t, len(self.pcm) * 1000 // SAMPLE_RATE_HZ))
            confs.append(255)
        out = timeline.build(ids, timeline.parse(ids), stops, self.t0, confs)
        self.t0, self.items = t, self.items[n:]
        self.sent = (self.sent + ids)[-4:]
        return out


class _Base:
    spread_ms = 25.0            # how far a reported start is usually off
    lead_ms = 0.0               # how much later than its start a phone is reported; measured on
                                # data/duration_clips.json, as was _Placer.SILENCE
    bare = False                # the model gives phones with no stress marks or word spaces
    tail_ms = 0                 # silence fed at the end so that the last sounds come out

    def reset(self) -> None:
        self._place = _Placer(self.spread_ms, self.bare)
        self._start()

    def accept(self, pcm: np.ndarray) -> list[PhonemeEvent]:
        pcm = np.asarray(pcm, np.float32)
        self._place.pcm = np.concatenate([self._place.pcm, pcm])
        self._place.add(self._decode(pcm, False))
        return self._place.settle(False)

    def finish(self) -> list[PhonemeEvent]:
        self._place.add(self._decode(np.zeros(self.tail_ms * SAMPLE_RATE_HZ // 1000, np.float32), True))
        return self._place.settle(True)

    def _start(self) -> None:
        raise NotImplementedError

    def _decode(self, pcm: np.ndarray, final: bool) -> list[Heard]:
        """Feed samples to the model; return the phones it is now sure of."""
        raise NotImplementedError


class CtcPhones(_Base):
    """A CTC phone model run over a sliding window, for models that aren't streaming themselves.

    Each step takes `step` new frames of 10 ms with `ahead` frames after them and `back` before.
    A phone comes out at most (step + ahead) * 10 ms after it was said, plus what _Placer holds.
    """
    ALIAS = {"g": "ɡ"}
    bare = True

    def __init__(self, folder: str, back: int = 400, step: int = 32, ahead: int = 64, threads: int = 2):
        import kaldi_native_fbank
        import onnxruntime
        self._knf = kaldi_native_fbank
        opt = onnxruntime.SessionOptions()
        opt.intra_op_num_threads = threads
        self._net = onnxruntime.InferenceSession(_one(folder, "model*.onnx"), opt)
        with open(_one(folder, "tokens.txt"), encoding="utf-8") as f:
            self._tok = {int(n): s for s, n in (line.split() for line in f)}
        self.back, self.step, self.ahead = back, step, ahead

    def _start(self):
        o = self._knf.FbankOptions()
        o.frame_opts.dither, o.frame_opts.snip_edges, o.frame_opts.samp_freq = 0, False, SAMPLE_RATE_HZ
        o.mel_opts.num_bins, o.mel_opts.high_freq = 80, -400
        self._fb = self._knf.OnlineFbank(o)
        self._feat: list[np.ndarray] = []
        self._done, self._last = 0, 0
        self._phones: list[list] = []           # [symbol ids, start ms, confidence], newest last
        self._space = False

    def _decode(self, pcm, final):
        if len(pcm):
            self._fb.accept_waveform(SAMPLE_RATE_HZ, pcm.tolist())
        if final:
            self._fb.input_finished()
        for k in range(len(self._feat), self._fb.num_frames_ready):
            self._feat.append(self._fb.get_frame(k))
        n = len(self._feat)
        while self._done < n and (final or n >= self._done + self.step + self.ahead):
            a, end = max(0, self._done - self.back), min(n, self._done + self.step)
            x = np.stack(self._feat[a:min(n, end + self.ahead)]).astype(np.float32)
            if len(x) < 20:                     # too short for the model
                x = np.concatenate([x, np.repeat(x[-1:], 20 - len(x), 0)])
            lp = self._net.run(None, {"x": x[None], "x_lens": np.array([len(x)], np.int64)})[0][0]
            stop = min((end - a) // 2, len(lp)) if end < n else len(lp)
            for i in range((self._done - a) // 2, stop):
                self._frame(lp[i], (a + 2 * i) * 10)
            self._done = end
        return self._take(final)

    def _frame(self, lp, ms):
        k = int(lp.argmax())
        if k != self._last and k > 2:
            s = self.ALIAS.get(self._tok[k], self._tok[k])
            conf = int(round(255 * float(np.exp(lp[k]))))
            if s == "˞" and self._phones:       # r-colouring: əʴ is ɚ, any other vowel gains an ɹ
                if self._phones[-1][0] in ([S.ID["ə"]], [S.ID["ʌ"]], [S.ID["ɜ"]]):
                    self._phones[-1][0] = [S.ID["ɚ"]]
                else:
                    self._phones.append([[S.ID["ɹ"]], ms, conf])
            elif s == "ː" and self._phones and len(self._phones[-1][0]) == 1:
                self._phones[-1][0].append(S.LONG)
            elif s in S.ID and S.ID[s] in S.PHONES:
                last = self._phones[-1][0] if self._phones else []
                if len(last) == 1 and S.PHONEME_SYMBOLS[last[0]] + s in (*S.DIGRAPHS, "əʊ"):
                    last[:] = [S.ID["o"] if s == "ʊ" and last[0] == S.ID["ə"] else last[0], S.ID[s]]
                else:
                    self._phones.append([[S.ID[s]], ms, conf])
        self._last = k

    def _take(self, final):
        n = len(self._phones) if final else max(0, len(self._phones) - 1)       # the last may still grow
        out = [Heard((), tuple(i), t - self.lead_ms, c) for i, t, c in self._phones[:n]]
        del self._phones[:n]
        return out


class _Sherpa(_Base):
    tail_ms = 800

    def _start(self):
        self._s = self._rec.create_stream()
        self._seen = 0

    def _new_tokens(self, pcm, final):
        """[(token, ms)] that appeared with these samples."""
        self._s.accept_waveform(SAMPLE_RATE_HZ, pcm)
        if final:
            self._s.input_finished()
        while self._rec.is_ready(self._s):
            self._rec.decode_stream(self._s)
        tok, at = self._rec.tokens(self._s), self._rec.timestamps(self._s)
        new = [(t, 1000 * a) for t, a in zip(tok[self._seen:], at[self._seen:])]
        self._seen = len(tok)
        return new


class TinyPhones(_Sherpa):
    """The zh-en 3M keyword spotter of the sherpa-onnx project, decoded as a phone recognizer."""
    lead_ms = 110.0
    bare = True                 # it does give stress, but no word spaces

    def __init__(self, folder: str, threads: int = 2):
        import sherpa_onnx
        part = {p: _one(folder, f"{p}-*chunk-16*[0-9].onnx") for p in ("encoder", "decoder", "joiner")}
        self._rec = sherpa_onnx.OnlineRecognizer.from_transducer(
            tokens=_one(folder, "tokens.txt"), num_threads=threads,
            decoding_method="modified_beam_search", **part)

    def _start(self):
        super()._start()
        self._wait: list[tuple[str, float]] = []

    def _decode(self, pcm, final):
        # beam search may still rewrite the last few phones
        self._s.accept_waveform(SAMPLE_RATE_HZ, pcm)
        if final:
            self._s.input_finished()
        while self._rec.is_ready(self._s):
            self._rec.decode_stream(self._s)
        tok, at = self._rec.tokens(self._s), self._rec.timestamps(self._s)
        n = len(tok) if final else max(self._seen, len(tok) - 6)
        out = []
        for t, a in zip(tok[self._seen:n], at[self._seen:n]):
            if re.fullmatch(r"[A-Z]{1,2}[012]?", t):                    # the rest is Mandarin
                ids = stts_ref.ipa_to_ids(stts_frontend.word_ipa([from_arpabet(t)]))[0][1:-1]
                out.append(Heard((), tuple(i for i in ids if i not in S.STRESS), 1000 * a - self.lead_ms))
        self._seen = n
        return out


class CtcWords(_Sherpa):
    """Words from a streaming CTC model, spelled as phonemes by the SottoTTS front end.

    This gives stress marks and word spaces too, and pronunciations the voices were trained on.
    What it can't spell right it gets wrong as a whole word: call signs, names, rare words.
    """
    spread_ms = 60.0
    lead_ms = 240.0

    def __init__(self, folder: str, threads: int = 2):
        import sherpa_onnx
        self._rec = sherpa_onnx.OnlineRecognizer.from_nemo_ctc(
            tokens=_one(folder, "tokens.txt"), model=_one(folder, "model*.onnx"), num_threads=threads)

    def _start(self):
        super()._start()
        self._words: list[list] = []            # [text, start ms]
        self._first = True

    def _decode(self, pcm, final):
        for t, ms in self._new_tokens(pcm, final):
            if t[0] in "▁ " or not self._words:
                self._words.append([t.strip("▁ "), ms])
            else:
                self._words[-1][0] += t
        # the last word may still grow, and "the" changes how the word before it is said
        n = len(self._words) if final else len(self._words) - 1
        while 0 < n < len(self._words) and self._words[n][0] == "the":
            n -= 1
        if n <= 0:
            return []
        words, self._words = self._words[:n], self._words[n:]
        end = self._words[0][1] if self._words else words[-1][1] + 400
        return self._spell([w for w in words if w[0]], end)

    def _spell(self, words, end):
        ids = stts_frontend.text_to_ids(" ".join(w for w, _ in words))[0][1:-1]
        while ids and ids[-1] in S.BREAKS:
            ids.pop()
        heard: list[Heard] = []
        chunks, marks = [], []
        for e in timeline.parse(ids):           # chunks: phones between word spaces
            if e.is_break:
                marks = [ids[e.a]]
            else:
                before = [i for i in ids[(chunks[-1][-1][2] if chunks else 0):e.a] if i in S.STRESS]
                if marks or not chunks:
                    chunks.append([])
                chunks[-1].append((marks + before, ids[e.a:e.b], e.b))
                marks = []
        at = []                                 # when each chunk starts: "in the" is one chunk
        for k, (w, ms) in enumerate(words):
            if not (k and w == "the" and words[k - 1][0] in stts_frontend.JOIN_THE):
                at.append(ms)
        if len(at) != len(chunks):              # a word the front end splits or drops
            at = np.interp(np.linspace(0, 1, len(chunks) + 1)[:-1], np.linspace(0, 1, len(words) + 1),
                           [ms for _, ms in words] + [end]).tolist()
        for k, c in enumerate(chunks):
            stop = at[k + 1] if k + 1 < len(at) else end
            usual = [tables().mean_ms(["phone", "n:" + S.to_phones(p)[0]]) for _, p, _ in c]
            # a pause may follow, so a word gets no more than one and a half times its usual length
            scale = min(1.5, max(1.0, stop - at[k]) / sum(usual))
            t = at[k]
            for (m, p, _), u in zip(c, usual):
                m = list(m)
                if k == 0 and not heard and not self._first and not (m and m[0] in S.BREAKS):
                    m.insert(0, S.SPACE)
                self._first = False
                heard.append(Heard(tuple(m), tuple(p), t - self.lead_ms))
                t += u * scale
        return heard


def writes_words(folder: str) -> bool:
    """Whether the model in folder writes words (CtcWords) or phones (CtcPhones)."""
    with open(_one(folder, "tokens.txt"), encoding="utf-8") as f:
        return sum(line.startswith("▁") for line in f) > 100


def open_recognizer(folder: str, threads: int = 2) -> Recognizer:
    """The recognizer for the model in folder: CtcWords for one that writes words, CtcPhones for one that writes phones."""
    return (CtcWords if writes_words(folder) else CtcPhones)(folder, threads=threads)


def _one(folder: str, pattern: str) -> str:
    got = sorted(glob.glob(os.path.join(folder, pattern)))
    if not got:
        raise FileNotFoundError(f"no {pattern} in {folder}; see nascosto/c1_phoneme/README.md for the model")
    return got[0]


def recognize(rec: Recognizer, pcm: np.ndarray, step_ms: int = 100) -> list[PhonemeEvent]:
    """Run a whole recording through a recognizer in the pieces a microphone would give."""
    rec.reset()
    n = SAMPLE_RATE_HZ * step_ms // 1000
    out: list[PhonemeEvent] = []
    for k in range(0, len(pcm), n):
        out += rec.accept(pcm[k:k + n])
    return out + rec.finish()
