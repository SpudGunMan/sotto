"""How a SottoTTS token stream lies in time. Aligner, recognizers and packer share this one rule.

  * Phones and silences tile the utterance from 0 with no gaps.
  * A phone that the table spells with two symbols ("tʃ", "eɪ", "iː") is split at its middle.
  * A silence belongs to the first break symbol of the run it falls in ("^", ",", " " ...).
  * A phone lasts at least 2 ms per symbol, because dur_ms = 1 stands for no time.
  * Every other mark (stress, further breaks, breaks with no silence) takes no time: it gets
    dur_ms = 1 at the running time, on top of whatever starts there. A synthesiser gives these
    whatever its voice needs.
SPDX-License-Identifier: MIT
"""
from __future__ import annotations

from typing import NamedTuple, Sequence

from nascosto.contracts import PhonemeEvent

from . import symbols as S


class Elem(NamedTuple):
    """Tokens [a, b) that can take time: a spoken phone, or the first break of a run."""
    a: int
    b: int
    is_break: bool


def parse(ids: Sequence[int]) -> list[Elem]:
    out: list[Elem] = []
    prev, in_run = "", False
    for k, i in enumerate(ids):
        s = S.PHONEME_SYMBOLS[i]
        if prev and (prev + s in S.DIGRAPHS or i == S.LONG):
            out[-1] = out[-1]._replace(b=k + 1)
            prev, in_run = "", False
        elif i in S.PHONES:
            out.append(Elem(k, k + 1, False))
            prev, in_run = s, False
        elif i in S.BREAKS and not in_run:
            out.append(Elem(k, k + 1, True))
            prev, in_run = "", True
        else:
            prev = ""                           # stress, or a further break: the run goes on
    return out


def build(ids: Sequence[int], elems: Sequence[Elem], ends: Sequence[int], start: int = 0,
          conf: Sequence[int] | None = None) -> list[PhonemeEvent]:
    """Events from each element's end time; an untimed break ends where it starts."""
    ev: list[PhonemeEvent] = []
    t, k = start, 0
    j = 0
    while j < len(ids):
        if k < len(elems) and elems[k].a == j:
            (a, b, _), end, n = elems[k], max(t, ends[k]), elems[k].b - elems[k].a
            c = 255 if conf is None else int(conf[k])
            cuts = [t + (end - t) * m // n for m in range(n + 1)]
            ev += [PhonemeEvent(int(ids[a + m]), cuts[m], max(1, cuts[m + 1] - cuts[m]), c)
                   for m in range(n)]
            t, j, k = end, b, k + 1
        else:
            ev.append(PhonemeEvent(int(ids[j]), t, 1))
            j += 1
    return ev


def from_phone_spans(ids: Sequence[int], spans: Sequence[tuple[int, int]], end_ms: int,
                     conf: Sequence[int] | None = None) -> list[PhonemeEvent]:
    """Events from (start, end) in ms of each spoken phone in `ids`, in order.

    Time between two phones goes to the break between them, or to the phone before if there is none.
    """
    elems = parse(ids)
    n = sum(not e.is_break for e in elems)
    if n != len(spans):
        raise ValueError(f"{n} phones but {len(spans)} spans")
    nexts = [int(s) for s, _ in spans] + [end_ms]
    ends, confs, k, t = [], [], 0, 0
    for m, e in enumerate(elems):
        if e.is_break:
            t = max(t, nexts[k])
            confs.append(255)
        else:
            follows = m + 1 < len(elems) and elems[m + 1].is_break
            t = max(t + 2 * (e.b - e.a), int(spans[k][1]) if follows else nexts[k + 1])
            confs.append(255 if conf is None else conf[k])
            k += 1
        ends.append(t)
    return build(ids, elems, ends, 0, confs)


def bounds(events: Sequence[PhonemeEvent], elems: Sequence[Elem]) -> list[int]:
    """End time of each element, read back from events."""
    out = []
    for e in elems:
        first, last = events[e.a], events[e.b - 1]
        end = last.start_ms + last.dur_ms
        if end - first.start_ms <= 1:           # dur_ms = 1 stands for no time
            end = first.start_ms
        out.append(end)
    return out
