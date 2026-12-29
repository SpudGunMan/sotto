"""PhonemeEvent[] <-> bytes: the token packer.

One arithmetic-coded stream holds the symbols (n-gram, model.py) and, after each phone, its length
in steps of a time grid. Every phone boundary is sent as a point on the grid, so rounding never
adds up. The settings are not in the bytes; both ends must use the same ones:

  timing   "15ms"  grid 30 ms, no boundary moves more than 15 ms  (the C1 gate, default)
           "60ms"  grid 60 ms, up to 60 ms: the sender picks the cheapest path inside that
           "120ms" grid 120 ms, up to 120 ms, likewise
           "none"  no lengths; the receiver gets the start of each packet and guesses the rest
  packet_bytes   None: one stream, smallest, but everything after a lost block is lost
                 N: packets of exactly N bytes, each readable alone. unpack() takes N zero bytes as
                 a lost packet, so a receiver must put zeros in place of blocks that failed.
  order    2..5: how many symbols the predictor looks at (2 = the spec's bigram)

Symbols survive exactly at every setting. Times are given relative to the utterance. The confidence
is not sent: unpack() gives 255. Events that don't follow timeline.py's layout (gaps, overlaps,
stress marks with a length) still go through, at a higher price, with every start and end within
half a grid step.
SPDX-License-Identifier: MIT
"""
from __future__ import annotations

from typing import Sequence

import numpy as np

from nascosto.contracts import PhonemeEvent

from . import symbols as S
from . import timeline
from .coder import TOTAL, Decoder, Encoder, cost_q8
from .model import MAX_ORDER, N_LEN, N_SYM, features, tables

TIMINGS = {"15ms": (30, 15), "60ms": (60, 60), "120ms": (120, 120), "none": (60, None)}
_WRAP_MS = 15360                # packet start times are sent modulo this
_LAID, _FREE = (TOTAL >> 8, TOTAL - (TOTAL >> 7)), (TOTAL - (TOTAL >> 8), TOTAL >> 8)   # (cum, freq)
_NEARLY_FULL = 20 << 8          # in a packet with fewer bits left than this, the end is likely
_FAR = 1 << 40


class CorruptPayload(ValueError):
    """The bytes don't decode: damaged, or packed with other settings."""


class _Out:
    """Coding steps shared by both directions; here each value is given and gets written."""

    def __init__(self):
        self.c = Encoder()

    def pick(self, cum: int, freq: int) -> None:
        self.c.encode(cum, freq)

    def flag(self, p: int, v: bool) -> bool:
        """p: chance of True, of 65536."""
        self.c.encode(*((0, p) if v else (p, TOTAL - p)))
        return v

    def index(self, cum, freq, v: int) -> int:
        self.c.encode(int(cum[v]), int(freq[v]))
        return v

    def bits(self, n: int, v: int) -> int:
        for k in range(n - 1, -1, -1):
            self.flag(TOTAL // 2, bool(v >> k & 1))
        return v


class _In(_Out):
    """The same steps; the value argument is ignored and the coded one comes back."""

    def __init__(self, data: bytes):
        self.c = Decoder(data)

    def pick(self, cum, freq):
        self.c.consume(cum, freq)

    def flag(self, p, v=None):
        v = self.c.target() < p
        self.c.consume(*((0, p) if v else (p, TOTAL - p)))
        return v

    def index(self, cum, freq, v=None):
        v = int(np.searchsorted(cum, self.c.target(), side="right")) - 1
        self.c.consume(int(cum[v]), int(freq[v]))
        if self.c.overrun:
            raise CorruptPayload("the payload ends too soon")
        return v

    def bits(self, n, v=None):
        v = 0
        for _ in range(n):
            v = v * 2 + self.flag(TOTAL // 2)
        return v


def _golomb(io, v=None, k: int = 2):
    """Exp-Golomb code for v >= 0 of any size."""
    n = 0
    while io.flag(TOTAL // 2, v is not None and v >> k >= (2 << n) - 1):
        n += 1
        if n > 40:
            raise CorruptPayload("bad length")
    base = (1 << n) - 1 << k
    return base + io.bits(n + k, None if v is None else v - base)


def _signed(io, v=None):
    if io.flag(TOTAL * 7 // 8, v == 0):
        return 0
    neg = io.flag(TOTAL // 2, v is not None and v < 0)
    m = 1 + _golomb(io, None if v is None else abs(v) - 1)
    return -m if neg else m


class TokenCodec:
    def __init__(self, timing: str = "15ms", packet_bytes: int | None = None, order: int = MAX_ORDER):
        if timing not in TIMINGS or not 2 <= order <= MAX_ORDER:
            raise ValueError(f"unknown timing or order: {timing}, {order}")
        if packet_bytes is not None and packet_bytes < 4:
            raise ValueError("packets need at least 4 bytes")
        self.timing, self.packet_bytes, self.order = timing, packet_bytes, order
        self.grid, self.tol = TIMINGS[timing]
        self._t = tables()

    # ------------------------------------------------------------------ the stream, both ways
    def _more(self, io, more=None) -> bool:
        """Is there another symbol? In a packet the odds follow how full it is."""
        p = TOTAL >> 9
        if self.packet_bytes is not None:
            p = TOTAL >> 2 if 8 * 256 * self.packet_bytes - io.c.spent_q8 < _NEARLY_FULL else TOTAL >> 10
        return not io.flag(p, None if more is None else not more)

    def _symbol(self, io, ids, v=None) -> int:
        cum, freq = self._t.symbol_table(ids, self.order)
        return io.index(cum, freq, v)

    def _length(self, io, feats, is_break, v=None) -> int:
        f = self._t.length_table(self.grid, feats, is_break)
        cum = np.concatenate([[0], np.cumsum(f)[:-1]])
        n = io.index(cum, f, None if v is None else min(v, N_LEN - 1))
        return n + _golomb(io, None if v is None else v - n) if n == N_LEN - 1 else n

    def _laid(self, io, ids=None, held=None, steps=None):
        """Symbols with breaks' "holds silence" flags and lengths in grid steps, woven together.

        A phone's length waits until the next phone is known, since that shifts what is likely.
        Writes the arguments, or returns the same three things read.
        """
        out: list[int] = []
        flags: dict[int, bool] = {}             # element number -> holds silence
        lens: dict[int, int] = {}
        timed = self.tol is not None
        done = 0

        def settle(upto, el):
            nonlocal done
            while done < upto:
                e = el[done]
                if not e.is_break and timed:
                    f = features(out, el[done - 1] if done else None, e, el[done + 1] if done + 1 < len(el) else None)
                    lens[done] = self._length(io, f, False, None if steps is None else steps[done])
                done += 1

        while self._more(io, None if ids is None else len(out) < len(ids)):
            out.append(self._symbol(io, out, None if ids is None else ids[len(out)]))
            el = timeline.parse(out)
            if el and el[-1].b == len(out) and el[-1].a == len(out) - 1:       # a new element
                k = len(el) - 1
                if el[k].is_break and timed:
                    flags[k] = io.flag(self._t.held[out[-1]], None if held is None else held[k])
                    if flags[k]:
                        lens[k] = self._length(io, features(out, None, el[k], None), True,
                                               None if steps is None else steps[k])
                settle(next((j for j in range(k - 1, -1, -1) if not el[j].is_break), -1) + 1
                       if not el[k].is_break else 0, el)
        el = timeline.parse(out)
        settle(len(el), el)
        return out, flags, lens

    # -------------------------------------------------------------------------- sending
    def _layout(self, ev):
        """(ids, elements, end of each) when `ev` follows timeline.py's rules, else None."""
        ids = [e.ph_id for e in ev]
        el = timeline.parse(ids)
        if not el or el[0].a:
            return None
        ends = timeline.bounds(ev, el)
        start = ev[0].start_ms
        if any(b < a for a, b in zip([start] + ends, ends)):
            return None
        again = timeline.build(ids, el, ends, start)
        if any(a.start_ms != b.start_ms or a.dur_ms != b.dur_ms for a, b in zip(ev, again)):
            return None
        return ids, el, ends

    def _steps(self, ids, el, ends, start):
        """The cheapest lengths on the grid that keep every boundary within the tolerance."""
        g, prev = self.grid, start
        first = (start + g // 2) // g
        paths, back = {first: 0}, []
        for k, e in enumerate(el):
            held = ends[k] > prev
            prev = ends[k]
            if e.is_break and not held:
                back.append({p: p for p in paths})
                continue
            f = self._t.length_table(g, features(ids, el[k - 1] if k else None, e, el[k + 1] if k + 1 < len(el) else None), e.is_break)
            cost = [cost_q8(int(x)) for x in f]
            lo, hi = -((self.tol - ends[k]) // g), (ends[k] + self.tol) // g
            if self.packet_bytes is not None and ends[k] == ends[-1]:
                lo = hi = (ends[k] + g // 2) // g       # just where the next packet will start
            new, frm = {}, {}
            for q in range(max(0, lo), hi + 1):
                c, p = min(((c + (cost[min(q - p, N_LEN - 1)] if q >= p else _FAR + (p - q) * _FAR), p)
                            for p, c in paths.items()))
                new[q], frm[q] = c, p
            paths = new
            back.append(frm)
        q = min(paths, key=paths.get)
        steps = [0] * len(el)
        for k in range(len(el) - 1, -1, -1):
            p = back[k][q]
            steps[k], q = q - p, p
        return first, steps

    def _write(self, ev: Sequence[PhonemeEvent]) -> list[int]:
        io, g = _Out(), self.grid
        laid = self._layout(ev) if ev else None
        first = (ev[0].start_ms + g // 2) // g if ev else 0
        steps = held = None
        if laid:
            ids, el, ends = laid
            starts = [ev[0].start_ms] + ends
            held = [ends[k] > starts[k] for k in range(len(el))]
            if self.tol is not None:
                first, steps = self._steps(ids, el, ends, ev[0].start_ms)
                if min(steps) < 0:
                    laid = None
        io.pick(*(_LAID if laid else _FREE))
        if self.packet_bytes is not None:
            io.bits((_WRAP_MS // g - 1).bit_length(), first % (_WRAP_MS // g))
        else:
            _golomb(io, first, 0)
        if laid:
            if self.tol is None and self.packet_bytes is None:
                _golomb(io, (ends[-1] + g // 2) // g, 5)
            self._laid(io, ids, held, steps)
        else:
            seen, at = [], first
            for e in ev:
                self._more(io, True)
                self._symbol(io, seen, e.ph_id)
                seen.append(e.ph_id)
                a, b = (e.start_ms + g // 2) // g, (e.start_ms + e.dur_ms + g // 2) // g
                _signed(io, a - at)
                _golomb(io, b - a, 1)
                at = b
            self._more(io, False)
        return io.c.finish()

    def pack(self, events: Sequence[PhonemeEvent]) -> bytes:
        ev = list(events)
        for e in ev:
            e.validate()
        if not ev:
            return b""
        if self.packet_bytes is None:
            return _to_bytes(self._write(ev))
        return b"".join(self.packets(ev))

    def packets(self, events: Sequence[PhonemeEvent]) -> list[bytes]:
        """The packets that pack() joins: each as full as it gets, cut only between phones."""
        ev, out, a = list(events), [], 0
        el = timeline.parse([e.ph_id for e in ev])
        inside = {j for e in el for j in range(e.a + 1, e.b)}
        cuts = [j for j in range(1, len(ev) + 1) if j not in inside]
        size = 8 * self.packet_bytes
        k = 0
        while a < len(ev):
            best, n = None, k
            miss = 0
            while n < len(cuts) and miss < 3:   # one more symbol can make a packet shorter
                bits = self._write(ev[a:cuts[n]])
                if len(bits) <= size:
                    best, miss = (bits, n), 0
                else:
                    miss += 1
                n += 1
            if best is None:
                raise ValueError(f"{self.packet_bytes}-byte packets are too small for one event")
            out.append(_to_bytes(best[0]).ljust(self.packet_bytes, b"\0"))
            a, k = cuts[best[1]], best[1] + 1
        return out

    # ------------------------------------------------------------------------ receiving
    def _read(self, data: bytes):
        """(start on the grid, end or None, ids, flags, lengths) or (start, None, events)."""
        io, g = _In(data), self.grid
        t = io.c.target()
        if t < _LAID[0]:
            raise CorruptPayload("no packet here")
        laid = t < _FREE[0]
        io.pick(*(_LAID if laid else _FREE))
        if self.packet_bytes is not None:
            first = io.bits((_WRAP_MS // g - 1).bit_length()) % (_WRAP_MS // g)
        else:
            first = _golomb(io, None, 0)
        if laid:
            end = _golomb(io, None, 5) if self.tol is None and self.packet_bytes is None else None
            return (first, end) + self._laid(io)
        seen, ev, at = [], [], 0
        while self._more(io):
            seen.append(self._symbol(io, seen))
            a = at + _signed(io)
            at = a + _golomb(io, None, 1)
            ev.append((seen[-1], a, at))
        return first, None, ev

    def _events(self, r, shift: int, end_ms: int | None = None) -> list[PhonemeEvent]:
        """What _read gave, on the clock. `shift`: grid steps to add to undo the wrap."""
        g, start = self.grid, (r[0] + shift) * self.grid
        if len(r) == 3:
            base = start
            return [PhonemeEvent(i, max(0, base + a * g), max(1, (b - a) * g)) for i, a, b in r[2]]
        _, end, ids, flags, lens = r
        el, ends, t = timeline.parse(ids), [], start
        if self.tol is not None:
            for k in range(len(el)):
                t += lens.get(k, 0) * g
                ends.append(t)
            return timeline.build(ids, el, ends, start)
        guess = []                              # no lengths sent: expected ones, scaled to fit
        for k, e in enumerate(el):
            f = features(ids, el[k - 1] if k else None, e, el[k + 1] if k + 1 < len(el) else None)
            guess.append(self._t.mean_ms(f) if not e.is_break or self._t.held[ids[e.a]] > TOTAL // 2 else 0)
        if end is not None:
            end_ms = end * g
        total = max(1, sum(guess))
        scale = min(2.0, max(0.5, (end_ms - start) / total)) if end_ms is not None else 1.0
        done = 0
        for x in guess:
            done += x
            ends.append(start + round(done * scale))
        return timeline.build(ids, el, ends, start)

    def unpack(self, payload: bytes) -> list[PhonemeEvent]:
        """Inverse of pack(). With packets, a lost or damaged one leaves a gap in the events."""
        if not payload:
            return []
        if self.packet_bytes is None:
            return self._events(self._read(payload), 0)
        n = self.packet_bytes
        return self.unpack_packets([payload[k:k + n] for k in range(0, len(payload), n)])

    def unpack_packets(self, packets: Sequence[bytes | None]) -> list[PhonemeEvent]:
        """`packets` in order, None (or zeros) where one was lost.

        Start times come modulo 15.36 s. They are unwrapped by assuming that lost packets were
        about as long as the ones that arrived, which holds for gaps of up to about 10 s.
        """
        read = []
        for p in packets:
            try:
                read.append(self._read(p) if p else None)
            except CorruptPayload:
                read.append(None)
        wrap = _WRAP_MS // self.grid
        got = [k for k, r in enumerate(read) if r]
        if not got:
            return []
        # typical length of a packet, from neighbours that both arrived
        diffs = [(read[b][0] - read[a][0]) % wrap for a, b in zip(got, got[1:]) if b == a + 1]
        typical = float(np.median(diffs)) if diffs else self.packet_bytes * 8 / 60 * 1000 / self.grid
        shift, last = {}, None
        for k in got:
            expect = k * typical if last is None else last[1] + (k - last[0]) * typical
            if last is not None and k == last[0] + 1:
                at = last[1] + (read[k][0] - last[1]) % wrap
            else:
                at = read[k][0] + wrap * max(0, round((expect - read[k][0]) / wrap))
                if last is not None and at < last[1]:
                    at += wrap
            shift[k], last = at - read[k][0], (k, at)
        out: list[PhonemeEvent] = []
        for k in got:
            nxt = (read[k + 1][0] + shift[k + 1]) * self.grid if k + 1 in shift else None
            out += self._events(read[k], shift[k], nxt)
        return out


def _to_bytes(bits: list[int]) -> bytes:
    bits = bits + [0] * (-len(bits) % 8)
    return bytes(int("".join(map(str, bits[k:k + 8])), 2) for k in range(0, len(bits), 8))
