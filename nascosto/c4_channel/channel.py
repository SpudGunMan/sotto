"""C4: seeded HF SSB channel simulator (nascosto.contracts.ChannelSim). SPDX-License-Identifier: MIT

Signal chain, in the order a real link applies it:

    TX audio -> TX SSB filter -> Watterson fading -> carrier offset (cfo_hz, carrier phase)
             -> + AWGN (calibrated in the 300-2700 Hz, 2.4 kHz band) -> RX SSB filter
             -> optional RX AGC + soft clip -> RX audio

* Filters: ChannelConfig.filter_preset picks the SSB filter ("none", "ssb_dsp",
  "ssb_crystal8", see filters.py). By default it sits in both the transmitter and the receiver,
  as on a real link; pass filter_stages=("rx",) for the receiver alone. Each filter's bulk
  delay is removed, so output sample n lines up with input sample n.
* Carrier offset: exact frequency shift of the analytic signal (FFT Hilbert transform), so
  every component at f lands at f + cfo_hz. When cfo_hz != 0 the receiver's carrier phase is
  also drawn from the seed (a receiver that is off frequency has no phase lock); with
  cfo_hz == 0 it is 0 unless random_carrier_phase="always".
* Noise: real white Gaussian noise, scaled so that its power inside 300-2700 Hz is exactly
  S / 10^(snr_db / 10), where S is the transmitted signal's power inside the same band
  (measured after the TX filter, before fading: the long-term mean, as fading has unit mean
  power gain). snr_ref="active" measures S over active speech frames only. snr_db >= 100 means
  no noise at all.
* AGC: with agc_clip_db set, a slow AGC (5 ms attack, 300 ms release) levels the output to
  -20 dBFS RMS and a tanh soft clip limits peaks to agc_clip_db above that level.

Everything random (fading paths, carrier phase, noise) comes from separate streams of
numpy's SeedSequence(cfg.seed), so one seed always gives the same output, bit for bit.
"""
from __future__ import annotations

from dataclasses import asdict
from typing import Any

import numpy as np

from nascosto.contracts import ChannelConfig

from .fading import PROFILES, apply_watterson
from .filters import PASS_HI_HZ, PASS_LO_HZ, analytic, get_filter

CLEAN_SNR_DB = 100.0
AGC_TARGET_RMS = 0.1          # -20 dBFS
AGC_ATTACK_S = 0.005
AGC_RELEASE_S = 0.300
AGC_BLOCK_S = 0.001

FADING_PROFILES = (
    "none",
    "watterson_good",
    "watterson_mod",
    "watterson_poor",
)

# RNG stream numbers (never renumber: that would change every seeded output)
_STREAM_FADING = 1
_STREAM_PHASE = 2
_STREAM_NOISE = 3


def _rng(seed: int, stream: int) -> np.random.Generator:
    return np.random.default_rng(np.random.SeedSequence([int(seed) % (1 << 63), stream]))


def band_power(x: np.ndarray, sr: int, lo_hz: float = PASS_LO_HZ,
               hi_hz: float = PASS_HI_HZ) -> float:
    """Mean power of real signal x inside [lo_hz, hi_hz] (Parseval over an FFT)."""
    x = np.asarray(x, np.float64)
    n = len(x)
    if n == 0:
        return 0.0
    spec = np.fft.rfft(x)
    f = np.fft.rfftfreq(n, 1.0 / sr)
    sel = (f >= lo_hz) & (f <= hi_hz)
    weight = np.where((f == 0) | ((n % 2 == 0) & (f == sr / 2)), 1.0, 2.0)
    return float(np.sum(weight[sel] * np.abs(spec[sel]) ** 2) / n ** 2)


def active_band_power(x: np.ndarray, sr: int, frame_s: float = 0.010,
                      floor_db: float = 40.0) -> float:
    """In-band power over active frames: frames within floor_db of the loudest 1%.

    A simple energy VAD, not ITU-T P.56; enough to keep pauses from diluting speech power.
    """
    from scipy import signal as sps

    sos = sps.butter(6, [PASS_LO_HZ, PASS_HI_HZ], btype="bandpass", fs=sr, output="sos")
    y = sps.sosfiltfilt(sos, np.asarray(x, np.float64))
    hop = max(1, int(round(frame_s * sr)))
    nfr = len(y) // hop
    if nfr == 0:
        return band_power(x, sr)
    fp = np.mean(y[:nfr * hop].reshape(nfr, hop) ** 2, axis=1)
    top = np.percentile(fp, 99.0)
    if top <= 0:
        return 0.0
    act = fp >= top * 10 ** (-floor_db / 10)
    return float(np.mean(fp[act]))


def _agc(y: np.ndarray, sr: int, clip_db: float) -> np.ndarray:
    blk = max(1, int(round(AGC_BLOCK_S * sr)))
    nb = int(np.ceil(len(y) / blk))
    padded = np.concatenate([y, np.zeros(nb * blk - len(y))])
    pw = np.mean(padded.reshape(nb, blk) ** 2, axis=1)
    a_att = np.exp(-AGC_BLOCK_S / AGC_ATTACK_S)
    a_rel = np.exp(-AGC_BLOCK_S / AGC_RELEASE_S)
    env = np.empty(nb)
    e = float(np.mean(pw[: max(1, int(0.05 / AGC_BLOCK_S))]))  # settle on the first 50 ms
    for i in range(nb):
        a = a_att if pw[i] > e else a_rel
        e = a * e + (1.0 - a) * pw[i]
        env[i] = e
    gain_blk = AGC_TARGET_RMS / np.sqrt(np.maximum(env, 1e-12))
    t_blk = (np.arange(nb) + 0.5) * blk
    gain = np.interp(np.arange(len(y)), t_blk, gain_blk)
    lim = AGC_TARGET_RMS * 10 ** (clip_db / 20.0)
    return lim * np.tanh(y * gain / lim)


class HfSsbChannel:
    """Deterministic HF SSB channel. Implements nascosto.contracts.ChannelSim."""

    def __init__(self, filter_stages: tuple[str, ...] = ("tx", "rx"), snr_ref: str = "mean",
                 random_carrier_phase: str = "when_offset"):
        for s in filter_stages:
            if s not in ("tx", "rx"):
                raise ValueError(f"filter stage must be 'tx' or 'rx': {s!r}")
        if snr_ref not in ("mean", "active"):
            raise ValueError(f"snr_ref must be 'mean' or 'active': {snr_ref!r}")
        if random_carrier_phase not in ("when_offset", "always", "never"):
            raise ValueError(f"bad random_carrier_phase: {random_carrier_phase!r}")
        self.filter_stages = tuple(filter_stages)
        self.snr_ref = snr_ref
        self.random_carrier_phase = random_carrier_phase
        self.last_info: dict[str, Any] = {}

    def apply(self, pcm: np.ndarray, cfg: ChannelConfig, sr: int = 16000) -> np.ndarray:
        """Apply calibrated HF SSB impairments and return mono float32 PCM of equal length."""
        return self.apply_parts(pcm, cfg, sr)["out"].astype(np.float32)

    def apply_parts(self, pcm: np.ndarray, cfg: ChannelConfig, sr: int = 16000) -> dict[str, Any]:
        """Run the channel and return every stage.

        Keys: "out" (final audio, float64), "signal" (signal part at the noise point),
        "noise" (noise at the noise point), "rx_signal" / "rx_noise" (each after the RX
        filter, before AGC), "gains" (fading path gains or None), "info" (dict, also kept
        in self.last_info).
        """
        x = np.asarray(pcm, np.float64)
        if x.ndim != 1:
            raise ValueError("pcm must be mono (1-D)")
        if cfg.fading_profile not in FADING_PROFILES:
            raise ValueError(f"unknown fading_profile {cfg.fading_profile!r}; "
                             f"expected one of {FADING_PROFILES}")
        flt = get_filter(cfg.filter_preset, sr)
        n = len(x)

        tx = flt.apply(x) if (flt is not None and "tx" in self.filter_stages) else x
        if self.snr_ref == "active":
            s_pow = active_band_power(tx, sr)
        else:
            s_pow = band_power(tx, sr)

        need_analytic = cfg.fading_profile != "none" or cfg.cfo_hz != 0.0 or \
            self.random_carrier_phase == "always"
        gains = None
        theta0 = 0.0
        if need_analytic:
            xa = analytic(tx)
            if cfg.fading_profile != "none":
                xa, gains = apply_watterson(xa, sr, PROFILES[cfg.fading_profile],
                                            _rng(cfg.seed, _STREAM_FADING))
            rand_phase = self.random_carrier_phase == "always" or (
                self.random_carrier_phase == "when_offset" and cfg.cfo_hz != 0.0)
            if rand_phase:
                theta0 = float(_rng(cfg.seed, _STREAM_PHASE).uniform(0.0, 2.0 * np.pi))
            t = np.arange(n) / sr
            sig = np.real(xa * np.exp(1j * (2.0 * np.pi * cfg.cfo_hz * t + theta0)))
        else:
            sig = tx.copy()

        if cfg.snr_db >= CLEAN_SNR_DB:
            noise = np.zeros(n)
            n_pow = 0.0
        else:
            w = _rng(cfg.seed, _STREAM_NOISE).standard_normal(n)
            n_pow = s_pow / 10 ** (cfg.snr_db / 10.0)
            wb = band_power(w, sr)
            noise = w * np.sqrt(n_pow / wb) if wb > 0 else w * 0.0

        if flt is not None and "rx" in self.filter_stages:
            rx_sig = flt.apply(sig)
            rx_noise = flt.apply(noise)
        else:
            rx_sig, rx_noise = sig, noise
        out = rx_sig + rx_noise
        if cfg.agc_clip_db is not None:
            out = _agc(out, sr, float(cfg.agc_clip_db))

        sig_band = active_band_power(sig, sr) if self.snr_ref == "active" else band_power(sig, sr)
        info = {
            "config": asdict(cfg),
            "sr": sr,
            "filter_stages": list(self.filter_stages) if flt is not None else [],
            "filter_bulk_delay_samples": flt.bulk_delay if flt is not None else 0,
            "snr_ref": self.snr_ref,
            "signal_band_power": s_pow,
            "noise_band_power": n_pow,
            "snr_db_realized": (10 * np.log10(sig_band / n_pow)
                                if n_pow > 0 and sig_band > 0 else None),
            "carrier_phase_rad": theta0,
            "fading_delay_s": PROFILES[cfg.fading_profile].delay_s
            if cfg.fading_profile != "none" else 0.0,
        }
        self.last_info = info
        return {
            "out": out,
            "signal": sig,
            "noise": noise,
            "rx_signal": rx_sig,
            "rx_noise": rx_noise,
            "gains": gains,
            "info": info,
        }
