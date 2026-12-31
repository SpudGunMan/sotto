"""Training batches from prepare.py's pickles. SPDX-License-Identifier: MIT"""
from __future__ import annotations

import pickle

import numpy as np
from scipy.signal import lfilter
import torch

from nascosto.c6_neural.features import FPS, HOP
from nascosto.c6_neural.place import UNKNOWN, frames, phones
from nascosto.contracts import PhonemeEvent

QUIET_MEL = -11.5


def roughen(x: np.ndarray, rng) -> np.ndarray:
    """More noise and another tone, so that no recording is ever heard twice the same."""
    if rng.random() < 0.5:
        x = lfilter([1, rng.uniform(-0.5, 0.5)], [1, rng.uniform(-0.3, 0.3)], x)
    if rng.random() < 0.6:
        x = x + rng.normal(0, 1, len(x)) * x.std() * 10 ** (rng.uniform(-14, 1) / 20)
    return x


def spans_of(said) -> np.ndarray:
    return np.round(np.array([[p.start_ms, p.end_ms] for p in said]) * FPS / 1000).astype(int)


def shaken(said, rng) -> np.ndarray:
    """The true times with every border moved a little."""
    ms = rng.choice([5.0, 15.0, 30.0])
    start = np.maximum.accumulate([p.start_ms + rng.normal(0, ms) for p in said])
    end = np.array([p.end_ms + rng.normal(0, ms) for p in said])
    after = np.maximum(np.append(start[1:], np.inf), start + 5)
    out = np.stack([start, np.minimum(np.maximum(end, start + 5), after)], 1)
    return np.maximum(np.round(out * FPS / 1000), 0).astype(int)


def forget(ids: np.ndarray, flags: np.ndarray, rng) -> None:
    """All of the phonemes, or a stretch, as when a message is lost."""
    r = rng.random()
    if r < 0.12:
        a, b = 0, len(ids)
    elif r < 0.24:
        a = int(rng.integers(len(ids)))
        b = a + int(rng.integers(30, 250))
    else:
        return
    ids[a:b], flags[a:b] = UNKNOWN, 0


class Speech:
    def __init__(self, paths, train: bool = True):
        self.train, self.items = train, []
        for path in paths:
            with open(path, "rb") as f:
                self.items += pickle.load(f)
        for u in self.items:
            u["said"] = phones(PhonemeEvent(*map(int, e), 255) for e in u.pop("events"))
        self.length = np.array([u["mel"].shape[1] for u in self.items], float)

    def hours(self) -> float:
        return self.length.sum() / FPS / 3600

    def _cut(self, rng, batch, n_frames):
        for i in rng.choice(len(self.items), batch, p=self.length / self.length.sum()):
            u = self.items[i]
            t = int(rng.integers(max(1, int(self.length[i]) - n_frames + 1)))
            n, v = min(n_frames, int(self.length[i]) - t), int(rng.integers(len(u["received"])))
            x = u["received"][v][t * HOP:(t + n_frames) * HOP - 1] / 32000
            x = roughen(x, rng) if self.train else x
            yield u, v, t, n, np.pad(x, (0, n_frames * HOP - 1 - len(x))).astype(np.float32)

    def place_batch(self, rng, batch: int = 10, n_frames: int = 470):
        """audio, ids, marks, mask, target (phoneme of each frame, last: silence), log frames"""
        cut = list(self._cut(rng, batch, n_frames))
        k = max(len(u["said"]) for u, *_ in cut)
        ids, marks, mask = np.zeros((batch, k), np.int64), np.zeros((batch, k, 4), np.float32), np.zeros((batch, k), np.float32)
        target, log_frames = np.full((batch, n_frames), -100, np.int64), np.zeros((batch, k), np.float32)
        for b, (u, _, t, n, _) in enumerate(cut):
            whose = np.full(u["mel"].shape[1], k)
            for j, (p, (start, end)) in enumerate(zip(u["said"], spans_of(u["said"]))):
                ids[b, j], marks[b, j], mask[b, j] = p.ph_id, p[1:5], 1
                whose[start:max(end, start + 1)] = j
                log_frames[b, j] = np.log(max(1.0, (p.end_ms - p.start_ms) * FPS / 1000))
            target[b, :n] = whose[t:t + n]
        return [torch.from_numpy(a) for a in (np.stack([c[-1] for c in cut]), ids, marks, mask, target, log_frames)]

    def mel_batch(self, rng, batch: int = 16, n_frames: int = 280):
        """audio, mel, ids, flags, true ids, mask. Phonemes are mostly where the receiver would place them ("placed", from
        fit.py), sometimes at their true times, shaken; some are forgotten."""
        ids, true = np.full((2, batch, n_frames), 2, np.int64)
        flags, mask = np.zeros((batch, n_frames, 6), np.float32), np.zeros((batch, n_frames), np.float32)
        mel, audio = np.full((batch, 100, n_frames), QUIET_MEL, np.float32), []
        for b, (u, v, t, n, x) in enumerate(self._cut(rng, batch, n_frames)):
            audio.append(x)
            mel[b, :, :n], mask[b, :n] = u["mel"][:, t:t + n], 1
            whole = u["mel"].shape[1]
            true[b, :n] = frames(u["said"], spans_of(u["said"]), whole)[0][t:t + n]
            placed = "placed" in u and rng.random() < 0.7
            i, f = frames(u["said"], u["placed"][v] if placed else shaken(u["said"], rng), whole)
            i, f = i[t:t + n], f[t:t + n]
            if self.train:
                forget(i, f, rng)
            ids[b, :n], flags[b, :n] = i, f
        return [torch.from_numpy(a) for a in (np.stack(audio), mel, ids, flags, true, mask)]
