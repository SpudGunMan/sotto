"""Watterson HF fading (ITU-R F.1487 two-path model) for the C4 channel. SPDX-License-Identifier: MIT

Two independent Rayleigh paths of equal mean power, the second delayed by the profile's
differential delay. Each path's complex gain is a zero-mean Gaussian process with a Gaussian
Doppler spectrum; following F.1487, the profile's "frequency spread" is 2*sigma of that
spectrum. Total mean power gain is 1.

The gains act on the analytic (complex) form of the audio, which is exactly how an RF fading
channel acts on an SSB signal seen at audio: a delay of the RF signal is a delay of the
envelope plus a carrier phase that the random path phase already covers.

Profile values (F.1487 table 1, mid-latitude; also CCIR 520 Good/Moderate/Poor):
    watterson_good  0.5 ms, 0.1 Hz
    watterson_mod   1.0 ms, 0.5 Hz
    watterson_poor  2.0 ms, 1.0 Hz
"""
from __future__ import annotations

from dataclasses import dataclass

import numpy as np
from scipy.interpolate import CubicSpline


@dataclass(frozen=True)
class WattersonProfile:
    name: str
    delay_s: float          # differential delay of path 2
    spread_hz: float        # frequency spread, 2 * sigma of the Gaussian Doppler spectrum


PROFILES = {
    "watterson_good": WattersonProfile("watterson_good", 0.5e-3, 0.1),
    "watterson_mod": WattersonProfile("watterson_mod", 1.0e-3, 0.5),
    "watterson_poor": WattersonProfile("watterson_poor", 2.0e-3, 1.0),
}

TAP_RATE_HZ = 200.0     # rate the tap processes are drawn at before spline upsampling
PAD_S = 60.0            # extra process length so the circular FFT draw never wraps into the clip


def gaussian_tap(n: int, sr: int, spread_hz: float, rng: np.random.Generator) -> np.ndarray:
    """Unit-variance complex Gaussian process with a Gaussian Doppler spectrum, n samples at sr."""
    dur = n / sr
    m = int(np.ceil((dur + PAD_S) * TAP_RATE_HZ)) + 4
    m += m & 1
    w = (rng.standard_normal(m) + 1j * rng.standard_normal(m)) / np.sqrt(2.0)
    sigma = spread_hz / 2.0
    f = np.fft.fftfreq(m, d=1.0 / TAP_RATE_HZ)
    shape = np.exp(-0.25 * (f / sigma) ** 2)          # sqrt of exp(-f^2 / (2 sigma^2))
    shape /= np.sqrt(np.mean(shape ** 2))             # unit expected variance
    g = np.fft.ifft(np.fft.fft(w) * shape)
    start = (m - int(np.ceil(dur * TAP_RATE_HZ)) - 2) // 2
    seg = g[start:start + int(np.ceil(dur * TAP_RATE_HZ)) + 3]
    t_tap = np.arange(len(seg)) / TAP_RATE_HZ
    t = np.arange(n) / sr
    re = CubicSpline(t_tap, seg.real)(t)
    im = CubicSpline(t_tap, seg.imag)(t)
    return re + 1j * im


def frac_delay(xa: np.ndarray, delay_samples: float) -> np.ndarray:
    """Delay a complex signal by a possibly fractional number of samples (zero-padded FFT)."""
    if delay_samples == 0:
        return xa.copy()
    n = len(xa)
    pad = int(np.ceil(delay_samples)) + 16
    m = n + pad
    f = np.fft.fftfreq(m)
    y = np.fft.ifft(np.fft.fft(xa, m) * np.exp(-2j * np.pi * f * delay_samples))
    return y[:n]


def apply_watterson(xa: np.ndarray, sr: int, profile: WattersonProfile,
                    rng: np.random.Generator) -> tuple[np.ndarray, np.ndarray]:
    """Fade analytic signal xa. Returns (faded analytic signal, gains[2, n])."""
    n = len(xa)
    g1 = gaussian_tap(n, sr, profile.spread_hz, rng) / np.sqrt(2.0)
    g2 = gaussian_tap(n, sr, profile.spread_hz, rng) / np.sqrt(2.0)
    y = g1 * xa + g2 * frac_delay(xa, profile.delay_s * sr)
    return y, np.vstack([g1, g2])
