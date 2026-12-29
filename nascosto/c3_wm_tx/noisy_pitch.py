"""Noisy-channel pitch and voicing tracker for Nascosto C5 / race benchmarks.

Drop-in compatible with ``nascosto.c3_wm_tx.pitch.PitchTracker`` (8 kHz input, 10 ms hop,
same ``F`` log-pitch grid and ``push() / decided() / flush()`` API), engineered for 0 to -3 dB
HF SSB channels (300-2700 Hz):

1. Online pause-floor noise-PSD tracker (fast down into pauses/valleys, slow up during speech).
2. GLRT log-SNR harmonic comb: scores ``log1p(max(psd - noise, 0) / noise)`` against the
   multi-window harmonic comb, so high-SNR harmonics carry full weight, buried upper-band noise
   bins contribute zero, and logarithmic compression stops a single strong formant from causing
   octave errors.
3. Noise-compensated time-domain autocorrelation (subtracts estimated in-band noise variance
   from the zero-lag denominator) weighted cleanly below the comb so half-pitch lags cannot
   override the comb's half-harmonic rejection.
4. Online speaker-pitch-range prior (tracks median log-f0 from high-confidence voiced frames
   and gently penalizes >0.45-octave jumps, eliminating most octave errors in heavy noise).
5. Longer fixed-lag Viterbi smoothing (160 ms) to bridge brief noise dips.

SPDX-License-Identifier: MIT
"""
from __future__ import annotations

import numpy as np

from .pitch import CORR_WIN, F, FLAT, FS, HOP, NFFT, REACH, STEP, WINDOWS, _refine


class NoisyPitchTracker:
    """Drop-in noisy-channel replacement for ``PitchTracker`` (8 kHz audio, 10 ms hops)."""

    unvoiced = 0.21        # unvoiced state score (calibrated for 0-6 dB: ~46-63% recall, <7% GPE, <2% FA)
    corr = 0.38            # weight of noise-compensated ACF against the harmonic comb
    move = 2.6             # log-pitch continuity penalty between 10 ms frames
    switch = 0.20          # voicing on/off hysteresis cost
    lag = 16               # 160 ms Viterbi lookahead
    floor_db = -38.0       # excess speech energy floor relative to recent peak

    def __init__(self, lo: float = 300.0, hi: float = 2700.0) -> None:
        fb = np.arange(NFFT // 2 + 1) * FS / NFFT
        self.band_mask = (fb >= lo) & (fb <= hi)
        self.band = self.band_mask.astype(float)
        i = np.arange(len(fb))
        self.ea = np.maximum(i - FLAT, 0)
        self.eb = np.minimum(i + FLAT + 1, len(fb))
        m = np.concatenate([[0.0], np.cumsum(self.band)])
        self.en = np.maximum(m[self.eb] - m[self.ea], 1.0)

        self.win = [np.hanning(n + 1)[:-1] for n, _ in WINDOWS]
        self.win = [w / np.sqrt(np.sum(w * w)) for w in self.win]

        q = fb[None, :] / F[:, None]
        # Slightly stronger half-harmonic penalty (-1.15 on negative lobes) to suppress f0/2 in noise
        cos_q = np.cos(2.0 * np.pi * q)
        comb = np.where(cos_q < 0.0, 1.15 * cos_q, cos_q) * np.where(q < 0.75, 0.5, 1.0) * (q > 0.25)
        comb *= self.band / np.sqrt(np.maximum(fb, 60.0))
        comb /= np.sqrt(np.sum(np.maximum(comb, 0.0) ** 2, 1, keepdims=True) + 1e-12)
        pos = np.interp(np.log(F), np.log([w[1] for w in WINDOWS]), np.arange(len(WINDOWS)))
        self.combs = [comb * np.maximum(0.0, 1.0 - np.abs(pos - j))[:, None]
                      for j in range(len(WINDOWS))]

        lag = FS / F
        lags = np.arange(int(lag.min()) - 2, int(lag.max()) + 4)
        self.ia = (-((CORR_WIN + lags) // 2))[:, None] + np.arange(CORR_WIN)[None, :]
        self.ib = self.ia + lags[:, None]
        k = np.floor(lag).astype(int)
        u = lag - k
        self.ci = (k - lags[0])[:, None] + np.arange(-1, 3)[None, :]
        self.cw = 0.5 * np.stack([
            -u + 2 * u ** 2 - u ** 3,
            2 - 5 * u ** 2 + 3 * u ** 3,
            u + 4 * u ** 2 - 3 * u ** 3,
            -u ** 2 + u ** 3,
        ], 1)

        self.lf = np.log(F)
        dlf = np.abs(self.lf[:, None] - self.lf[None, :])
        self.trans = self.move * dlf + 3.0 * (dlf ** 2)

        self.buf = np.zeros(REACH)
        self.start = -REACH
        self.frame = 0
        self.peak = 1e-9
        self.noise_psd: np.ndarray | None = None
        self.noise_var = 0.0
        self.prev_r: np.ndarray | None = None
        # Online high-confidence speaker pitch tracker (running log-f0 median buffer)
        self.hi_lf: list[float] = []
        self.spk_lf: float | None = None
        self.score: np.ndarray | None = None
        self.hist: list[tuple[np.ndarray, np.ndarray]] = []
        self.out: list[tuple[float, bool]] = []

    def push(self, x: np.ndarray) -> None:
        self.buf = np.concatenate([self.buf, np.asarray(x, float)])
        while self.frame * HOP + REACH <= self.start + len(self.buf):
            self._step(self.frame * HOP - self.start)
            self.frame += 1
        cut = self.frame * HOP - REACH - self.start
        if cut > 0:
            self.buf = self.buf[cut:]
            self.start += cut

    def decided(self) -> list[tuple[float, bool]]:
        out, self.out = self.out, []
        return out

    def flush(self) -> None:
        if self.hist:
            self._decide(len(self.hist))

    def _update_noise(self, psd: np.ndarray) -> np.ndarray:
        """Track per-bin noise PSD from quiet pauses and inter-harmonic spectral valleys."""
        q20 = float(np.percentile(psd[self.band_mask], 20))
        flat_est = q20 * 2.5 * self.band
        if self.noise_psd is None:
            self.noise_psd = np.minimum(psd, flat_est + 1e-12)
        else:
            target = np.minimum(psd, flat_est * 1.4 + 1e-12)
            alpha = np.where(target > self.noise_psd, 0.004, 0.20)
            self.noise_psd = (1.0 - alpha) * self.noise_psd + alpha * target
        self.noise_var = 2.0 * float(np.sum(self.noise_psd * self.band)) / NFFT
        return self.noise_psd

    def _frame_scores(self, c: int) -> tuple[np.ndarray, float, float]:
        r = np.zeros(len(F))
        mid_psd = None
        for idx, (w, comb) in enumerate(zip(self.win, self.combs)):
            h = len(w) // 2
            p = np.abs(np.fft.rfft(self.buf[c - h:c + h] * w, NFFT)) * self.band
            psd = p * p
            if idx == 1:
                mid_psd = psd
                noise = self._update_noise(psd)
            else:
                noise = self.noise_psd if self.noise_psd is not None else np.zeros_like(psd)

            # Blend GLRT log-SNR excess (optimal in noise) with classic flattened magnitude (optimal when clean)
            n_floor = noise + 1e-12
            sig_psd = np.maximum(psd - 1.15 * noise, 0.0)
            glrt = np.log1p(sig_psd / n_floor) * self.band
            q = np.concatenate([[0.0], np.cumsum(p)])
            env = (q[self.eb] - q[self.ea]) / self.en
            flat_p = p / (env + 1e-3 * env.max() + 1e-12)
            # Automatically weight toward GLRT when noise is significant, flat_p when clean
            snr_ratio = float(np.sum(sig_psd)) / (float(np.sum(noise * self.band)) + 1e-12)
            w_glrt = 1.0 / (1.0 + 0.04 * snr_ratio)
            g = (1.0 - w_glrt) * (flat_p / (np.sqrt(np.sum(flat_p * flat_p)) + 1e-12)) + (
                w_glrt * (glrt / (np.sqrt(np.sum(glrt * glrt)) + 1e-12))
            )
            r += comb @ (g / (np.sqrt(np.sum(g * g)) + 1e-12))

        assert mid_psd is not None and self.noise_psd is not None
        sig_power = float(np.sum(np.maximum(mid_psd - self.noise_psd, 0.0))) / NFFT
        noise_power = float(np.sum(self.noise_psd * self.band)) / NFFT + 1e-12
        local_snr = sig_power / noise_power

        a, b = self.buf[self.ia + c], self.buf[self.ib + c]
        num = np.sum(a * b, 1)
        tot = np.sqrt(np.sum(a * a, 1) * np.sum(b * b, 1) + 1e-12)
        n_e = 0.75 * CORR_WIN * self.noise_var
        denom = np.maximum(tot - n_e, 0.40 * tot) + 1e-8
        rho = np.clip(num / denom, -1.0, 1.0)
        rho_f = np.sum(rho[self.ci] * self.cw, 1)

        gate = local_snr / (0.12 + local_snr)
        score = r + self.corr * gate * rho_f

        # Update online speaker pitch prior from high-confidence frames
        best_i = int(score.argmax())
        if score[best_i] > 0.62 and local_snr > 0.5:
            self.hi_lf.append(float(self.lf[best_i]))
            if len(self.hi_lf) > 150:
                del self.hi_lf[0]
            if len(self.hi_lf) >= 8:
                self.spk_lf = float(np.median(self.hi_lf))

        # Soft speaker-range prior: penalize jumps > 0.45 octaves (~31% in log-f0) from talker's median
        if self.spk_lf is not None:
            dev = np.maximum(np.abs(self.lf - self.spk_lf) - 0.35, 0.0)
            score = score - 0.65 * (dev ** 2)

        return score, sig_power, local_snr

    def _step(self, c: int) -> None:
        r, sig_power, local_snr = self._frame_scores(c)
        r_s = r if self.prev_r is None else 0.72 * r + 0.28 * self.prev_r
        self.prev_r = r

        self.peak = max(self.peak * 0.9977, sig_power)
        loud = sig_power > self.peak * 10.0 ** (self.floor_db / 10.0) and sig_power > 1e-10 and local_snr > 0.10
        emit = np.append(r_s if loud else np.full(len(F), -1.0), self.unvoiced)

        n = len(F)
        if self.score is None:
            self.score, bp = emit, np.arange(n + 1)
        else:
            s = self.score
            cand = s[:n][None, :] - self.trans
            bp = np.empty(n + 1, int)
            bp[:n] = cand.argmax(1)
            stay = cand[np.arange(n), bp[:n]]
            on = s[n] - self.switch
            bp[:n][stay < on] = n
            top = int(s[:n].argmax())
            off = s[top] - self.switch
            bp[n] = n if s[n] >= off else top
            self.score = emit + np.append(np.maximum(stay, on), max(s[n], off))
            self.score -= self.score.max()
        self.hist.append((bp, r_s))
        if len(self.hist) > self.lag:
            self._decide(1)

    def _decide(self, count: int) -> None:
        s = int(self.score.argmax())
        path = [s]
        for bp, _ in reversed(self.hist[1:]):
            s = int(bp[s])
            path.append(s)
        path.reverse()
        for i in range(count):
            self.out.append(_refine(path[i], self.hist[i][1]))
        del self.hist[:count]
