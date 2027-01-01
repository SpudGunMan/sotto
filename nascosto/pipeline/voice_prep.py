"""Compress and level the voice before it is marked. SPDX-License-Identifier: MIT

An SSB transmitter is limited by its peaks, and the hidden signal rides at a fixed distance under the voice. Speech
peaks 18 to 25 dB over its own mean, so without this nearly all of the transmitter goes unused, by the voice and the
marks alike. Three gains, multiplied, all measured on the envelope of the 300 to 2800 Hz that goes on the air:

    levelling    slow: brings each stretch of speech to one loudness, near or far from the microphone
    compression  syllable by syllable: loud ones down, quiet ones up
    limiting     looks ahead and holds the last peaks down, without clipping

All of it is a smooth gain on the whole voice, so harmonics keep their phases, and it comes before marking, so the
marks are never squeezed. Pauses are not brought up: gain stops rising where there is only the room.

Then everything over 2800 Hz goes, and the rumble under 100. The gain follows what the transmitter sends, so in an "s"
it is high while most of the sound lies at 4 to 8 kHz. Left in, that peaks up to 30 dB over all the rest, and the voice
gets what little of the sound card's range is over. The transmitter would filter it out anyway.
finish_gain() then sets the marked audio to one peak level, whatever came in.
"""
from __future__ import annotations

from dataclasses import dataclass

import numpy as np

from nascosto.contracts import SAMPLE_RATE_HZ as SR

MS = SR // 1000
LOW_HZ, HIGH_HZ, EDGE_HZ = 300.0, 2800.0, 50.0
BASS_HZ = 150.0         # what is kept of the voice starts here, for transmitters set to a wide filter


@dataclass(frozen=True)
class PrepConfig:
    level_window_ms: int = 1500         # levelling follows speech over about this long
    level_max_db: float = 12.0          # and moves no more than this either way
    threshold_db: float = -6.0          # compression starts here, dB from the talker's mean speech level
    ratio: float = 4.0
    attack_ms: int = 5                  # half-width of the gain's smoothing round a loud onset
    release_ms: int = 80
    limit_db: float = 7.0               # no envelope peak over this, dB from the levelled mean
    floor_db: float = -30.0             # under this it's a pause: gain follows the speech next to it
    level: float = -24.0                # mean speech power to mark at, dB of full scale: C3 finds fewer voiced slots in a
    #                                     quiet recording (116 at -24, 72 forty dB under it)
    peak: float = 0.85                  # of full scale, for the loudest peak of what is sent


def envelope(x: np.ndarray) -> np.ndarray:
    """What the transmitter's power follows: the size of the band-limited analytic signal."""
    return np.abs(_band(x, LOW_HZ))


def _band(x: np.ndarray, low_hz: float) -> np.ndarray:
    """The analytic signal from low_hz to HIGH_HZ; its real part is x so filtered, with no delay."""
    n = len(x) + SR // 4
    f = np.fft.fftfreq(n, 1 / SR)
    w = np.clip((f - low_hz + EDGE_HZ) / EDGE_HZ, 0, 1) * np.clip((HIGH_HZ + EDGE_HZ - f) / EDGE_HZ, 0, 1)
    return np.fft.ifft(np.fft.fft(x, n) * 2 * w)[:len(x)]


def _hann(n: int) -> np.ndarray:
    w = np.hanning(max(1, n) + 2)[1:-1]
    return w / w.sum()


def _smooth(v: np.ndarray, n: int) -> np.ndarray:
    n |= 1
    return np.convolve(np.pad(v, n // 2, "edge"), _hann(n), "valid")


def _lowest(v: np.ndarray, before: int, after: int) -> np.ndarray:
    """The least of v from `before` steps back to `after` steps on."""
    p = np.concatenate([np.full(before, np.inf), v, np.full(after, np.inf)])
    return np.lib.stride_tricks.sliding_window_view(p, before + after + 1).min(1)


def _release(g: np.ndarray, ms: float) -> np.ndarray:
    """Falls at once, rises with this time constant."""
    out, k, s = np.empty_like(g), 1 - np.exp(-1 / ms), g[0]
    for i, v in enumerate(g):
        s = v if v < s else s + (v - s) * k
        out[i] = s
    return out


def gain_db(x: np.ndarray, cfg: PrepConfig = PrepConfig()) -> np.ndarray:
    """The gain, one value a millisecond, without a limit on the total: a quiet recording comes up as far as it needs."""
    n = len(x) // MS
    e = envelope(x)[:n * MS].reshape(n, MS)
    peak_db = 20 * np.log10(e.max(1) + 1e-9)
    power = _smooth((e ** 2).mean(1), 20)
    db = 10 * np.log10(power + 1e-18)
    top = np.percentile(db, 98)
    speech = db > top + cfg.floor_db
    if top < -100 or not speech.any():
        return np.zeros(n)
    mean = 10 * np.log10(power[speech].mean())
    speech = db > mean + cfg.floor_db + 6

    # levelling: the mean over speech nearby, against the whole take's
    w = cfg.level_window_ms
    near = _smooth(np.where(speech, power, 0.0), w) / np.maximum(_smooth(speech.astype(float), w), 1e-3)
    known = _smooth(speech.astype(float), w) > 0.05
    t = np.arange(n)
    level = np.interp(t, t[known], 10 * np.log10(near[known] + 1e-18)) if known.any() else np.full(n, mean)
    g = np.clip(mean - level, -cfg.level_max_db, cfg.level_max_db)

    # compression above the threshold; under it, the same gain for all
    over = np.maximum(db + g - mean - cfg.threshold_db, 0.0)
    c = _lowest(-over * (1 - 1 / cfg.ratio), cfg.attack_ms, cfg.attack_ms)
    g = g + _smooth(_release(c, cfg.release_ms), 2 * cfg.attack_ms)
    p = 10 ** ((db + g) / 10)
    g = g + mean - 10 * np.log10(p[speech].mean())       # the same mean as before

    # in a pause no more gain than the speech round it has
    loudest = _smooth(np.interp(t, t[speech], g[speech]), 40)
    g = np.where(speech, g, np.minimum(loudest, g))
    g = _smooth(g, 10)

    # the last peaks: least gain over the look-ahead, smoothed within it
    cut = np.minimum(mean + cfg.limit_db - (peak_db + g), 0.0)
    a = 3
    return g + _smooth(_release(_lowest(cut, a, a), 30), 2 * a) + cfg.level - mean + 3


def prepare(x: np.ndarray, cfg: PrepConfig = PrepConfig()) -> np.ndarray:
    """The voice, compressed, levelled and band-limited, as long as it was."""
    x = np.asarray(x, float)
    if len(x) < 100 * MS:
        return x
    g = gain_db(x, cfg)
    y = x * 10 ** (np.interp(np.arange(len(x)), np.arange(len(g)) * MS + MS / 2, g) / 20)
    return _band(y, BASS_HZ).real


def finish_gain(x: np.ndarray, cfg: PrepConfig = PrepConfig()) -> float:
    """One loudness for whatever is sent: what brings the highest peak to cfg.peak of full scale."""
    top = float(np.max(np.abs(x))) if len(x) else 0.0
    return cfg.peak / top if top > 1e-5 else 1.0
