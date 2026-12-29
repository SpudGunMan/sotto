"""SSB roofing filters for the C4 channel simulator. SPDX-License-Identifier: MIT

Two presets, both 300-2700 Hz at audio (the SSB filter seen from the speaker side):

ssb_dsp
    Linear-phase FIR (Kaiser-window design, 60 dB stopband), like the DSP filters in modern
    SDR transceivers. Group delay is constant, so it changes no harmonic phase relation.

ssb_crystal8
    8-pole crystal ladder IF filter, modelled by its low-pass equivalent: an 8th-order
    Chebyshev type I low-pass (1 dB ripple, 1200 Hz edge) shifted up to centre 1500 Hz as a
    complex filter on the analytic signal. That keeps the IF filter's symmetric skirts
    (-17 dB at 200/2800 Hz, -37 dB at 0/3000 Hz) and its rippled, edge-peaking group delay
    (about 14-20 samples across the band, 28+ at the edges). It runs causally (no filtfilt),
    so this is the "phase bend" that C5 must estimate blindly.

Each preset reports its bulk delay in whole samples: the mean group delay across 500-2600 Hz
(the watermark band). The channel removes that delay so its output stays sample-aligned with
its input; what remains is the filter's dispersion, which is the part that matters.
"""
from __future__ import annotations

from dataclasses import dataclass
from functools import lru_cache

import numpy as np
from scipy import signal

PASS_LO_HZ = 300.0
PASS_HI_HZ = 2700.0
WM_LO_HZ = 500.0
WM_HI_HZ = 2600.0

DSP_TRANSITION_HZ = 150.0

PRESETS = (
    "none",
    "ssb_dsp",
    "ssb_crystal8",
)


@dataclass(frozen=True)
class SsbFilter:
    name: str
    sr: int
    kind: str                      # "fir" (real taps) or "iq" (complex b, a on the analytic signal)
    taps: np.ndarray | None        # FIR taps (kind == "fir")
    ba: tuple[np.ndarray, np.ndarray] | None  # complex numerator, denominator (kind == "iq")
    bulk_delay: int                # whole samples removed after filtering

    def apply(self, x: np.ndarray) -> np.ndarray:
        """Filter causally, then advance by bulk_delay (output keeps the input's length)."""
        n = len(x)
        pad = np.concatenate([x, np.zeros(self.bulk_delay, dtype=x.dtype)])
        if self.kind == "fir":
            y = signal.lfilter(self.taps, [1.0], pad)
        else:
            y = np.real(signal.lfilter(self.ba[0], self.ba[1], analytic(pad)))
        return y[self.bulk_delay:self.bulk_delay + n]

    def response(self, freqs_hz: np.ndarray) -> np.ndarray:
        """Complex frequency response at freqs_hz, including the bulk-delay advance."""
        w = 2.0 * np.pi * np.asarray(freqs_hz, float) / self.sr
        b, a = (self.taps, np.array([1.0])) if self.kind == "fir" else self.ba
        _, h = signal.freqz(b, a, worN=w)
        return h * np.exp(1j * w * self.bulk_delay)

    def group_delay_s(self, freqs_hz: np.ndarray) -> np.ndarray:
        """Group delay in seconds at freqs_hz (positive audio frequencies), before the advance."""
        w = 2.0 * np.pi * np.asarray(freqs_hz, float) / self.sr
        b, a = (self.taps, np.array([1.0])) if self.kind == "fir" else self.ba
        return _group_delay(b, a, w) / self.sr


def analytic(x: np.ndarray) -> np.ndarray:
    """Analytic signal by FFT (exact Hilbert transform of the zero-padded block)."""
    n = len(x)
    m = 1 << int(np.ceil(np.log2(max(2, 2 * n))))
    spec = np.fft.fft(x, m)
    h = np.zeros(m)
    h[0] = 1.0
    h[1:m // 2] = 2.0
    h[m // 2] = 1.0
    return np.fft.ifft(spec * h)[:n]


def _group_delay(b, a, w: np.ndarray) -> np.ndarray:
    """Group delay in samples of (possibly complex) b/a at angular frequencies w.

    Uses d(phase)/dw = Re(z B'(z) / B(z)) - Re(z A'(z) / A(z)) form, exact for any w.
    """
    def term(c):
        c = np.asarray(c, complex)
        k = np.arange(len(c))
        zinv = np.exp(-1j * np.outer(w, k))
        num = zinv @ (k * c)
        den = zinv @ c
        return np.real(num / den)
    return term(b) - term(a)


def _bulk_delay(b, a, sr: int) -> int:
    f = np.linspace(WM_LO_HZ, WM_HI_HZ, 512)
    return int(round(float(np.mean(_group_delay(b, a, 2.0 * np.pi * f / sr)))))


@lru_cache(maxsize=None)
def get_filter(name: str, sr: int = 16000) -> SsbFilter | None:
    """Return the preset's filter at sample rate sr, or None for "none"."""
    if name == "none":
        return None
    nyq = sr / 2.0
    if name == "ssb_dsp":
        # Kaiser bandpass, 150 Hz transition bands, 60 dB stopband; cutoffs sit half a
        # transition outside 300/2700 so the whole 300-2700 Hz band is flat.
        ntaps, beta = signal.kaiserord(60.0, DSP_TRANSITION_HZ / nyq)
        ntaps |= 1  # odd length: type I, integer group delay
        half = DSP_TRANSITION_HZ / 2.0
        taps = signal.firwin(ntaps, [PASS_LO_HZ - half, PASS_HI_HZ + half],
                             window=("kaiser", beta), pass_zero=False, fs=sr)
        taps = taps.astype(np.float64)
        return SsbFilter(name, sr, "fir", taps, None, (ntaps - 1) // 2)
    if name == "ssb_crystal8":
        centre = (PASS_LO_HZ + PASS_HI_HZ) / 2.0
        z, p, k = signal.cheby1(8, 1.0, (PASS_HI_HZ - PASS_LO_HZ) / 2.0, fs=sr, output="zpk")
        rot = np.exp(2j * np.pi * centre / sr)
        b, a = signal.zpk2tf(z * rot, p * rot, k)
        return SsbFilter(name, sr, "iq", None, (b, a), _bulk_delay(b, a, sr))
    raise ValueError(f"unknown filter_preset {name!r}; expected one of {PRESETS}")
