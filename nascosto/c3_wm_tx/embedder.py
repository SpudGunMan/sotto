"""C3: hides bits in the phase of a live voice's harmonics (layouts: MODULATION.md).

StreamingEmbedder takes audio in blocks of any size and gives it back marked, DELAY samples later.
PitchPhaseEmbedder is the frozen PhaseEmbedder protocol on top of it: whole clips, same samples.
SPDX-License-Identifier: MIT
"""
from __future__ import annotations

from typing import Callable, Sequence

import numpy as np

from nascosto.contracts import SAMPLE_RATE_HZ, WM_SLOT_SAMPLES_16K, WmSlotTx

from . import dsp, pitch
from .hiss import BITS as HISS_BITS, Hiss
from .layout import BITS_V2, angles_v2, carriers

SLOT = WM_SLOT_SAMPLES_16K
AGREE = 0.03                       # the two pitch tracks agree within this (log)
JUMP = 0.10                        # a pitch step between frames above this is not one voice
GLIDE = 1.0                        # share of a slot the angle takes to move between two slots
KMAX = 42                          # 2700 Hz at the lowest pitch

SlotSource = Callable[[int], "WmSlotTx | None"]
HissSource = Callable[[int], "np.ndarray | None"]


class PitchPath:
    """What sender and reader both need from 8 kHz audio: per-sample pitch phase and which slots
    are safely voiced. gate=True (the sender) also tracks the full band and wants both tracks to
    agree; the pitch itself is always the 300-2700 Hz one, which a receiver gets."""

    def __init__(self, gate: bool) -> None:
        self.voice = dsp.Fir(dsp.VOICE)
        self.band = pitch.PitchTracker(300.0, 2700.0)
        self.full = pitch.PitchTracker() if gate else None
        self.fb: list[tuple[float, bool]] = []
        self.ff: list[tuple[float, bool]] = []
        self.f0: list[float] = []                 # per frame, 0 where not safely voiced
        self.f = np.zeros(0)                      # per sample from self.base
        self.base = 0                             # first sample kept
        self.first = 0                            # frame number of self.f0[0]
        self.hold = 120.0

    def push(self, x8: np.ndarray, end: bool = False) -> None:
        y = self.voice.push(x8)
        self.band.push(y)
        if self.full:
            self.full.push(x8)
        if end:
            self.band.flush()
            if self.full:
                self.full.flush()
        self.fb += self.band.decided()
        self.ff += self.full.decided() if self.full else []
        n = min(len(self.fb), len(self.ff)) if self.full else len(self.fb)
        for i in range(n):
            f, v = self.fb[i]
            if self.full:
                g, w = self.ff[i]
                v = v and w and abs(np.log(f / g)) < AGREE
            self._frame(f if v else 0.0)
        self.fb, self.ff = self.fb[n:], self.ff[n:]

    def _frame(self, f: float) -> None:
        """Frame number first + len(f0) is settled: fill in the samples since the one before."""
        if self.f0:
            a, b = self.f0[-1], f
            if a and b:
                seg = a + (b - a) * np.arange(pitch.HOP) / pitch.HOP
            else:
                seg = np.full(pitch.HOP, a or b or self.hold)
            self.f = np.concatenate([self.f, seg])
        self.f0.append(f)
        self.hold = f or self.hold

    def ready(self) -> int:
        """Samples whose pitch is settled."""
        return self.base + len(self.f)

    def slot(self, j: int) -> float:
        """Median pitch over slot j when every frame that touches it is voiced, else 0."""
        a = (j * dsp.SLOT8 + pitch.HOP // 2) // pitch.HOP
        b = ((j + 1) * dsp.SLOT8 - 1 + pitch.HOP // 2) // pitch.HOP
        f = np.array(self.f0[a - self.first:b + 1 - self.first])
        if not f.all() or np.any(np.abs(np.diff(np.log(f))) > JUMP):
            return 0.0
        i = j * dsp.SLOT8 - self.base
        return float(np.median(self.f[i:i + dsp.SLOT8]))

    def drop(self, sample: int) -> None:
        """Forget everything before this sample."""
        n = min(sample - self.base, len(self.f))
        if n > 0:
            self.f = self.f[n:]
            self.base += n
        k = self.base // pitch.HOP - 1 - self.first
        if k > 0:
            del self.f0[:k]
            self.first += k


def _step(n: int) -> np.ndarray:
    """0 to 1 over n points from one slot's middle to the next, smooth to the second derivative."""
    t = np.clip((np.arange(n) / n - 0.5) / GLIDE + 0.5, 0, 1)
    return t - np.sin(2 * np.pi * t) / (2 * np.pi)


class StreamingEmbedder:
    """push(pcm) returns the marked samples that are ready; flush() returns the rest. Output
    sample n is input sample n, marked.

    source(slot_idx) is asked, in order, for the bits of each slot that can be marked. It may
    return None, or a slot with voiced False or n_bits 0, to leave that slot alone.

    hiss(slot_idx), if given, is asked for the 120 bits of every slot's hiss (hiss.py, HISS.md), voiced
    or not, or None for a slot without. It goes on top of whatever the slot's own bits do to the voice."""

    #: most samples push() can be behind (16 kHz)
    DELAY = 2 * (dsp.SLOT8 // 2 + dsp.SLOT8 + dsp.HALF + pitch.HOP
                 + pitch.LAG * pitch.HOP + pitch.REACH + 80) + 32

    def __init__(self, source: SlotSource, hiss: HissSource | None = None) -> None:
        self.source = source
        self.hiss = Hiss(hiss) if hiss else None
        self.dec = dsp.Fir(dsp.DECIMATE, 2)
        self.path = PitchPath(gate=True)
        self.x = np.zeros(SLOT)                   # 16 kHz input from sample self.xs
        self.xs = -SLOT
        self.x8 = np.zeros(dsp.SLOT8 + dsp.HALF)  # 8 kHz audio from sample self.x8s
        self.x8s = -dsp.SLOT8 - dsp.HALF
        self.phi = np.zeros(0)                    # pitch phase at 8 kHz, same start as x8
        self.phi_next = 0.0
        self._extend(np.full(dsp.SLOT8 + dsp.HALF, self.path.hold))
        self.j = 0                                # next slot to settle
        self.angle = np.zeros(KMAX + 1)           # rotation of each harmonic at the last middle
        self.z = np.zeros((KMAX + 1, dsp.SLOTZ // 2), complex)   # second half of the last slot
        self.marked: list[bool] = []              # per settled slot
        self.pushed = 0
        self.sent = 0

    def _extend(self, f: np.ndarray) -> None:
        inc = 2 * np.pi * f / dsp.FS8
        p = self.phi_next + np.concatenate([[0.0], np.cumsum(inc)])
        self.phi = np.concatenate([self.phi, p[:-1]])
        self.phi_next = p[-1]

    def push(self, pcm: np.ndarray) -> np.ndarray:
        pcm = np.asarray(pcm, float)
        self.pushed += len(pcm)
        return self._run(pcm, False)

    def flush(self) -> np.ndarray:
        """The audio ended: everything still inside, to exactly as many samples as went in."""
        pad = np.zeros(self.DELAY + 2 * SLOT)
        y = self._run(pad, True)
        return y[:len(y) - (self.sent - self.pushed)] if self.sent > self.pushed else y

    def _run(self, pcm: np.ndarray, end: bool) -> np.ndarray:
        if self.hiss:
            self.hiss.push(np.concatenate([pcm, np.zeros(Hiss.LEAD)]) if end else pcm)
        self.x = np.concatenate([self.x, pcm])
        x8 = self.dec.push(pcm)
        self.x8 = np.concatenate([self.x8, x8])
        self.path.push(x8, end)
        have = self.x8s + len(self.phi)
        self._extend(self.path.f[have - self.path.base:])
        out = []
        while True:
            need = (self.j + 1) * dsp.SLOT8 + dsp.HALF + 1
            if need > min(self.x8s + len(self.x8), self.x8s + len(self.phi) - 1):
                break
            out.append(self._slot())
        y = np.concatenate(out) if out else np.zeros(0)
        if self.hiss:
            y = self.hiss.add(y)
        self.sent += len(y)
        return y

    def _slot(self) -> np.ndarray:
        """Settle slot j; return the marked audio from the middle of slot j - 1 to its own."""
        j = self.j
        f = self.path.slot(j)
        s = self.source(j) if f else None
        cs, to = [], {}
        if s is not None and s.voiced and s.n_bits == BITS_V2:
            to = angles_v2(f, s.bits)
        elif s is not None and s.voiced and s.n_bits:
            cs = carriers(f, s.n_bits)
        self.marked.append(bool(cs or to))
        old = self.angle
        new = 2 * np.pi * np.round(old / (2 * np.pi))        # back to the voice as spoken
        z = np.zeros((KMAX + 1, dsp.SLOTZ + 1), complex)
        busy = set(np.flatnonzero(old - new)) | {k for k, _ in cs} | set(to)
        if busy:
            ks = np.array(sorted({k + d for k in busy for d in (-1, 0, 1)} & set(range(1, KMAX + 1))))
            i = j * dsp.SLOT8 - dsp.HALF - self.x8s
            z[ks] = dsp.harmonics(self.x8[i:], self.phi[i:], ks, dsp.SLOTZ + 1)
        for k, b in cs:
            r, _ = dsp.triplet(z[k - 1, :-1], z[k, :-1], z[k + 1, :-1])
            a = np.angle(r * (1 - 2 * s.bits[b])) / 2        # sets D to the bit's phase; so does
            new[k] = a + np.pi * np.round((old[k] - a) / np.pi)      # a + 180, so go the short way
        for k, want in to.items():
            a = want - np.angle(z[k, :-1] @ dsp.CORE)
            new[k] = a + 2 * np.pi * np.round((old[k] - a) / (2 * np.pi))

        a0 = j * SLOT - SLOT // 2                            # output: slot middle to slot middle
        y = self.x[a0 - self.xs:a0 - self.xs + SLOT].copy()
        turn = np.flatnonzero((old % (2 * np.pi) != 0) | (new % (2 * np.pi) != 0))
        if len(turn):
            zz = np.concatenate([self.z[turn], z[turn, :dsp.SLOTZ // 2 + 1]], 1)
            t = np.arange(SLOT) / (SLOT // dsp.SLOTZ)        # 1 kHz values -> 16 kHz, linear
            m, u = t.astype(int), t % 1
            zz = zz[:, m] * (1 - u) + zz[:, m + 1] * u
            th = old[turn, None] + (new - old)[turn, None] * _step(SLOT)[None, :]
            i = a0 // 2 - self.x8s
            p8 = self.phi[i:i + SLOT // 2 + 1]
            ph = np.empty(SLOT)
            ph[::2], ph[1::2] = p8[:-1], (p8[:-1] + p8[1:]) / 2
            y += 2 * np.sum(np.real(zz * (np.exp(1j * th) - 1) * np.exp(1j * turn[:, None] * ph)), 0)
        self.angle = new - 2 * np.pi * np.round(new / (2 * np.pi))
        self.z = z[:, dsp.SLOTZ // 2:dsp.SLOTZ]
        self.j += 1
        self._drop()
        return y[SLOT // 2:] if j == 0 else y                # nothing before the first sample

    def _drop(self) -> None:
        keep = self.j * SLOT - SLOT // 2                     # next output starts here
        self.x = self.x[keep - self.xs:]
        self.xs = keep
        n = keep // 2 - dsp.HALF - self.x8s
        if n > 0:
            self.x8, self.phi = self.x8[n:], self.phi[n:]
            self.x8s += n
        turns = 2 * np.pi * np.floor(self.phi_next / (2 * np.pi))
        self.phi -= turns                                    # whole turns: no harmonic notices
        self.phi_next -= turns
        self.path.drop(self.j * dsp.SLOT8)


class PitchPhaseEmbedder:
    """The PhaseEmbedder contract: pcm in, marked pcm of the same length out."""

    def embed(self, pcm: np.ndarray, slots: Sequence[WmSlotTx],
              sr: int = SAMPLE_RATE_HZ, hiss: np.ndarray | None = None) -> np.ndarray:
        """Mark pcm with the bits of slots (any order, matched by slot_idx). marked() then says
        which slots carry them: a slot that isn't safely voiced is left as spoken.

        hiss, if given, holds the hiss's bits, [slots from the first, 120]; slots past its end get none."""
        _check(sr)
        by_idx = {}
        for s in slots:
            s.validate()
            by_idx[s.slot_idx] = s
        if hiss is not None and np.shape(hiss)[1:] != (HISS_BITS,):
            raise ValueError(f"hiss bits must be [slots, {HISS_BITS}], got {np.shape(hiss)}")
        st = StreamingEmbedder(by_idx.get, None if hiss is None else
                               lambda j: hiss[j] if j < len(hiss) else None)
        y = np.concatenate([st.push(pcm), st.flush()])
        self._marked = st.marked[:len(pcm) // SLOT]
        return y.astype(np.float32)

    def marked(self) -> list[bool]:
        """Per whole slot of the last embed(): did it get its bits?"""
        return list(self._marked)

    def voiced_mask(self, pcm: np.ndarray, sr: int = SAMPLE_RATE_HZ) -> list[bool]:
        """Per whole slot: can embed() mark it? This is the mask to hand to C2's encode_slots()."""
        _check(sr)
        st = StreamingEmbedder(lambda j: None)
        ok: list[bool] = []
        st.source = lambda j: ok.append(j)            # asked only for slots it could mark
        st.push(pcm)
        st.flush()
        n = len(pcm) // SLOT
        can = set(ok)
        return [j in can for j in range(n)]


def _check(sr: int) -> None:
    if sr != SAMPLE_RATE_HZ:
        raise ValueError(f"Nascosto audio is {SAMPLE_RATE_HZ} Hz, got {sr}")
