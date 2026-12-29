"""Arithmetic coder on 16-bit frequencies, 32-bit integers only (Witten, Neal and Cleary, 1987).

The decoder reads zeros past the end of its input, so the encoder ends with the shortest number
in its last interval and trailing zero bytes can be dropped or padded at will.
SPDX-License-Identifier: MIT
"""
from __future__ import annotations

TOTAL = 1 << 16                 # every frequency table sums to this
_TOP, _HALF, _QUARTER = (1 << 32) - 1, 1 << 31, 1 << 30


def cost_q8(freq: int) -> int:
    """About -log2(freq / TOTAL) in 1/256 bit, in integers both ends agree on (error < 0.09 bit)."""
    n = freq.bit_length() - 1
    return (16 - n) * 256 - (((freq << 8) >> n) - 256)


class Encoder:
    def __init__(self):
        self.lo, self.hi, self.pending = 0, _TOP, 0
        self.bits: list[int] = []
        self.spent_q8 = 0

    def _put(self, b):
        self.bits.append(b)
        self.bits += [1 - b] * self.pending
        self.pending = 0

    def encode(self, cum: int, freq: int) -> None:
        r = self.hi - self.lo + 1
        self.hi = self.lo + (r * (cum + freq) >> 16) - 1
        self.lo += r * cum >> 16
        self.spent_q8 += cost_q8(freq)
        while True:
            if self.hi < _HALF:
                self._put(0)
            elif self.lo >= _HALF:
                self._put(1)
                self.lo -= _HALF
                self.hi -= _HALF
            elif self.lo >= _QUARTER and self.hi < 3 * _QUARTER:
                self.pending += 1
                self.lo -= _QUARTER
                self.hi -= _QUARTER
            else:
                return
            self.lo, self.hi = self.lo * 2, self.hi * 2 + 1

    def finish(self) -> list[int]:
        """All the bits, without trailing zeros."""
        if self.lo > 0:                         # 0... would fall below the interval
            for n in range(1, 33):
                step = 1 << (32 - n)
                v = -(-self.lo // step) * step
                if v <= self.hi:
                    break
            tail = [v >> (31 - k) & 1 for k in range(n)]
            self._put(tail[0])
            self.bits += tail[1:]
        elif self.pending:
            self._put(0)
        out = self.bits
        while out and not out[-1]:
            out.pop()
        return out


class Decoder:
    def __init__(self, data: bytes):
        self._data, self._pos = data, 0
        self.lo, self.hi, self.v = 0, _TOP, 0
        self.spent_q8 = 0
        for _ in range(32):
            self.v = self.v * 2 + self._bit()

    def _bit(self) -> int:
        p, self._pos = self._pos, self._pos + 1
        return self._data[p >> 3] >> (7 - (p & 7)) & 1 if p >> 3 < len(self._data) else 0

    @property
    def overrun(self) -> bool:
        """True once far more bits were read than the data holds: the stream is damaged."""
        return self._pos > 8 * len(self._data) + 256

    def target(self) -> int:
        """A number in [cum, cum + freq) of the symbol that comes next."""
        return ((self.v - self.lo + 1 << 16) - 1) // (self.hi - self.lo + 1)

    def consume(self, cum: int, freq: int) -> None:
        r = self.hi - self.lo + 1
        self.hi = self.lo + (r * (cum + freq) >> 16) - 1
        self.lo += r * cum >> 16
        self.spent_q8 += cost_q8(freq)
        while True:
            if self.hi < _HALF:
                pass
            elif self.lo >= _HALF:
                self.lo, self.hi, self.v = self.lo - _HALF, self.hi - _HALF, self.v - _HALF
            elif self.lo >= _QUARTER and self.hi < 3 * _QUARTER:
                self.lo, self.hi, self.v = self.lo - _QUARTER, self.hi - _QUARTER, self.v - _QUARTER
            else:
                return
            self.lo, self.hi, self.v = self.lo * 2, self.hi * 2 + 1, self.v * 2 + self._bit()
