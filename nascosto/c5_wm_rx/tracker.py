"""Blind joint (f0, df) tracker for SSB voice.

An SSB receiver tuned off by df shifts every audio component by df, so harmonic k of a voice
with pitch f0 lands at k f0 + df: the comb is no longer harmonic. Within one frame the comb is
ambiguous (df and df + f0 give the same set of partials in the passband), but df is fixed for
a whole over while the pitch moves, so summing the best per-frame comb score over many frames
leaves a single peak at the true df.

Steps:
1. Spectrogram (64 ms Hann, 10 ms hop) and a per-bin noise floor; every bin becomes a
   log-SNR value, so loud bins don't swamp the comb and the noise floor reads zero.
2. Coarse df: for each candidate df, sum over frames of max over f0 of the comb score
   (mean log-SNR on k f0 + df minus mean on the half-way points).
3. Fine df: the instantaneous frequency of every harmonic is measured from its heterodyned
   phasor; per frame, a weighted line f_k = k f0 + df across k gives the intercept, and the
   weighted median over voiced frames refines df to a fraction of a hertz.
4. With df removed (Hilbert shift), a dynamic-programming pitch track over the comb scores,
   then the same phasor fit refines f0 frame by frame.

SPDX-License-Identifier: MIT
"""
from __future__ import annotations

import numpy as np
from scipy import signal

SR = 16000
HOP = 160
WIN = 1024
NFFT = 8192
BAND = (300.0, 2700.0)      # SSB audio passband
COMB_BAND = (150.0, 2900.0)  # what the comb reads: the filter skirts still carry SNR (the RX
                             # filter cuts signal and noise alike)
F0_MIN = 70.0
F0_MAX = 400.0
DF_MAX = 100.0


def freq_shift(x: np.ndarray, df: float, sr: int = SR) -> np.ndarray:
    """Shift every component of real audio x by df Hz (single-sideband, exact Hilbert)."""
    if df == 0.0:
        return np.asarray(x, float).copy()
    n = len(x)
    a = signal.hilbert(np.asarray(x, float))
    return np.real(a * np.exp(2j * np.pi * df * np.arange(n) / sr))


def spectrogram(x: np.ndarray, sr: int = SR):
    """Power spectrogram, frames centred at k*HOP + HOP/2 (frame k covers samples k*160..+159).
    Returns (P [frames x bins], bin frequency step in Hz)."""
    x = np.asarray(x, float)
    nfr = len(x) // HOP
    pad = WIN // 2
    xp = np.concatenate([np.zeros(pad), x, np.zeros(pad + WIN)])
    w = np.hanning(WIN)
    idx = (np.arange(nfr) * HOP + HOP // 2)[:, None] + np.arange(WIN)[None, :]
    frames = xp[idx] * w[None, :]
    X = np.fft.rfft(frames, NFFT, axis=1)
    return np.abs(X) ** 2, sr / NFFT


def noise_floor(P: np.ndarray, q: float = 0.15) -> np.ndarray:
    """Per-bin noise power: a low percentile across frames, corrected to the mean of an
    exponential (chi-square 2 dof) distribution, lightly smoothed across frequency."""
    lo = np.quantile(P, q, axis=0) / (-np.log(1.0 - q))
    k = np.hanning(9)
    k /= k.sum()
    return np.convolve(lo, k, "same") + 1e-30


def log_snr(P: np.ndarray, N: np.ndarray) -> np.ndarray:
    """log(1 + positive SNR) per bin: 0 on noise, grows slowly on strong partials."""
    return np.log1p(np.maximum(P / N[None, :] - 1.0, 0.0))


def _f0_grid(step: float = 0.01) -> np.ndarray:
    return np.exp(np.arange(np.log(F0_MIN), np.log(F0_MAX), step))


def _comb_tables(f0s: np.ndarray, df: float, dbin: float, nbins: int, band=COMB_BAND):
    """Bin indices of harmonic and half-way points for every f0 (rows), with validity masks."""
    kmax = int(band[1] / F0_MIN) + 2
    k = np.arange(1, kmax + 1)[None, :]
    fh = k * f0s[:, None] + df
    fm = (k + 0.5) * f0s[:, None] + df
    mh = (fh >= band[0]) & (fh <= band[1])
    mm = (fm >= band[0]) & (fm <= band[1])
    ih = np.clip(np.round(fh / dbin).astype(int), 0, nbins - 1)
    im = np.clip(np.round(fm / dbin).astype(int), 0, nbins - 1)
    return ih, mh, im, mm


def comb_scores(L: np.ndarray, f0s: np.ndarray, df: float, dbin: float,
                weighted: bool = True) -> np.ndarray:
    """Comb score [frames x f0]: mean log-SNR on harmonics minus mean on half-way points,
    times sqrt(number of harmonics in band) when weighted. The half-way points rule out 2 f0
    and the square-root count rules out 3 f0 (a third of the harmonics) and f0/2 (half of its
    harmonics empty): relative to the true pitch they score 0, 0.58 and 0.71."""
    ih, mh, im, mm = _comb_tables(f0s, df, dbin, L.shape[1])
    # max over +-1 bin so a partial between bins still counts in full
    Lm = np.maximum(L, np.maximum(np.roll(L, 1, axis=1), np.roll(L, -1, axis=1)))
    H = (Lm[:, ih] * mh[None]).sum(2) / np.maximum(mh.sum(1), 1)[None]
    M = (L[:, im] * mm[None]).sum(2) / np.maximum(mm.sum(1), 1)[None]
    if weighted:
        return (H - M) * np.sqrt(mh.sum(1))[None]
    return H - M


def coarse_df(L: np.ndarray, dbin: float, frames: np.ndarray, step: float = 1.0,
              df_max: float = DF_MAX) -> tuple[float, np.ndarray, np.ndarray]:
    """Global df from the frames given: argmax over df of sum over frames of max over f0."""
    f0s = _f0_grid(0.012)
    Ls = L[frames]
    dfs = np.arange(-df_max, df_max + 1e-9, step)
    score = np.array([comb_scores(Ls, f0s, d, dbin).max(1).sum() for d in dfs])
    i = int(np.argmax(score))
    best = float(dfs[i])
    if 0 < i < len(dfs) - 1:                       # parabolic peak
        a, b, c = score[i - 1], score[i], score[i + 1]
        den = a - 2 * b + c
        if den < 0:
            best += step * 0.5 * (a - c) / den
    return best, dfs, score


def pitch_dp(C: np.ndarray, f0s: np.ndarray, lam: float = 20.0) -> np.ndarray:
    """Viterbi path through comb scores C [frames x f0] with a penalty lam per octave of jump
    between frames (one per 10 ms). Returns grid index per frame."""
    T, F = C.shape
    lf = np.log2(f0s)
    jump = lam * np.abs(lf[:, None] - lf[None, :])       # from x to
    acc = C[0].copy()
    back = np.zeros((T, F), np.int32)
    for t in range(1, T):
        m = acc[:, None] - jump
        back[t] = np.argmax(m, 0)
        acc = m[back[t], np.arange(F)] + C[t]
    path = np.zeros(T, np.int32)
    path[-1] = int(np.argmax(acc))
    for t in range(T - 1, 0, -1):
        path[t - 1] = back[t, path[t]]
    return path


def harmonic_phasors(xa: np.ndarray, f0_s: np.ndarray, ks, lpf: float = 30.0, sr: int = SR,
                     df: float = 0.0):
    """Analytic audio xa, per-sample pitch f0_s -> {k: low-passed phasor of harmonic k},
    mixer at k Phi(t) + 2 pi df t."""
    phi = 2 * np.pi * np.cumsum(f0_s) / sr
    sos = signal.butter(2, lpf, "low", fs=sr, output="sos")
    t = np.arange(len(xa)) / sr
    out = {}
    for k in ks:
        out[k] = signal.sosfiltfilt(sos, xa * np.exp(-1j * (k * phi + 2 * np.pi * df * t)))
    return out, phi


def phasor_fit(xa: np.ndarray, f0_s: np.ndarray, voiced_fr: np.ndarray, N_fr_bin, dbin: float,
               sr: int = SR, df: float = 0.0):
    """Per frame, fit the residual instantaneous frequency of each in-band harmonic phasor as
    a + b k (weights: phasor power over noise). a = residual df, b = residual f0.
    Returns (a [frames], b [frames], weight [frames])."""
    nfr = len(voiced_fr)
    fmed = np.median(f0_s[np.repeat(voiced_fr, HOP)[:len(f0_s)]]) if voiced_fr.any() else 120.0
    kmax = int(BAND[1] / F0_MIN) + 2
    ks = list(range(1, kmax + 1))
    Z, _ = harmonic_phasors(xa, f0_s, ks, lpf=40.0, sr=sr, df=df)
    centres = np.arange(nfr) * HOP + HOP // 2
    lag = HOP // 2
    c0 = np.clip(centres - lag, 0, len(xa) - 1)
    c1 = np.clip(centres + lag, 0, len(xa) - 1)
    f0c = f0_s[np.clip(centres, 0, len(f0_s) - 1)]
    A = np.zeros((nfr, len(ks)))
    W = np.zeros((nfr, len(ks)))
    for i, k in enumerate(ks):
        z = Z[k]
        ifreq = np.angle(z[c1] * np.conj(z[c0])) * sr / (2 * np.pi * (c1 - c0 + 1e-9))
        fk = k * f0c + df
        inb = (fk >= BAND[0]) & (fk <= BAND[1])
        nz = N_fr_bin(fk) * 1.0
        snr = np.abs(z[centres.clip(0, len(z) - 1)]) ** 2 / (nz + 1e-30)
        A[:, i] = ifreq
        W[:, i] = np.where(inb, np.clip(snr - 1.0, 0, 1e4), 0.0)
    kk = np.array(ks, float)[None, :]
    sw = W.sum(1) + 1e-30
    mk = (W * kk).sum(1) / sw
    mf = (W * A).sum(1) / sw
    vk = (W * (kk - mk[:, None]) ** 2).sum(1) / sw
    cov = (W * (kk - mk[:, None]) * (A - mf[:, None])).sum(1) / sw
    b = np.where(vk > 1e-6, cov / (vk + 1e-12), 0.0)
    a = mf - b * mk
    return a, b, sw * voiced_fr


def spectral_peaks(P: np.ndarray, N: np.ndarray, dbin: float, min_snr: float = 4.0):
    """Every local spectral maximum in the SSB band with SNR over min_snr: (frame, Hz, snr),
    the frequency refined by a parabola through the log power of the peak and its neighbours
    (Hann window, 8x zero padding: well under a bin)."""
    b0, b1 = int(BAND[0] / dbin), int(BAND[1] / dbin) + 1
    S = P[:, b0 - 1:b1 + 1]
    c = S[:, 1:-1]
    pk = (c > S[:, :-2]) & (c >= S[:, 2:]) & (c > min_snr * N[None, b0:b1])
    t, j = np.nonzero(pk)
    lm = np.log(S[t, j] + 1e-30)
    l0 = np.log(S[t, j + 1] + 1e-30)
    lp = np.log(S[t, j + 2] + 1e-30)
    den = lm - 2 * l0 + lp
    d = np.where(den < 0, 0.5 * (lm - lp) / np.where(den < 0, den, -1.0), 0.0)
    f = (b0 + j + np.clip(d, -0.5, 0.5)) * dbin
    snr = S[t, j + 1] / N[b0 + j]
    return t, f, snr


def fit_df(t, f, snr, f0_fr, df0, voiced, iters: int = 40, scale: float = 6.0,
           even_only: bool = False):
    """Joint least squares f = k f0_t + df over every peak of every voiced frame, harmonic
    numbers assigned from the current estimate; one df shared by all frames, one f0 per frame.
    Iteratively reweighted (Cauchy) against peaks that belong to no harmonic.
    Returns (df, f0 per frame, number of peaks used)."""
    df = float(df0)
    f0 = f0_fr.astype(float).copy()
    keep = voiced[t]
    t, f, snr = t[keep], f[keep], snr[keep]
    if len(t) < 20:
        return df, f0, 0
    w0 = np.minimum(snr, 100.0)
    nfr = len(f0_fr)
    for it in range(iters):
        k = np.round((f - df) / f0[t])
        ok = (k >= 1) & (np.abs(f - df - k * f0[t]) < 0.25 * f0[t])
        if even_only:
            ok &= (k % 2 == 0)
        r = f - df - k * f0[t]
        sc = scale if it else 2 * scale
        w = w0 * ok / (1.0 + (r / sc) ** 2)
        # per frame: f0_t = sum w k (f - df) / sum w k^2 ; substitute -> solve for df
        Skk = np.bincount(t, w * k * k, nfr) + 1e-12
        Skf = np.bincount(t, w * k * f, nfr)
        Sk = np.bincount(t, w * k, nfr)
        Sf = np.bincount(t, w * f, nfr)
        Sw = np.bincount(t, w, nfr)
        # residual sum over frames: sum_t [Sw df^2 - 2 df Sf + ...] with f0_t = (Skf - df Sk)/Skk
        num = (Sf - Sk * Skf / Skk).sum()
        den = (Sw - Sk * Sk / Skk).sum()
        if den <= 0:
            break
        prev = df
        df = float(num / den)
        has = Sw > 0
        f0 = np.where(has, (Skf - df * Sk) / Skk, f0)
        if it > 2 and abs(df - prev) < 0.005:
            break
    k = np.round((f - df) / f0[t])
    r = f - df - k * f0[t]
    ok = (k >= 1) & (np.abs(r) < 0.25 * f0[t])
    if even_only:
        ok &= (k % 2 == 0)
    fit_df.objective = float(np.sum(w0 * ok / (1.0 + (r / scale) ** 2)))
    return df, f0, int(ok.sum())


def fit_df_multi(t, f, snr, f0_fr, df0, voiced, starts=(-4.0, -2.0, 0.0, 2.0, 4.0)):
    """fit_df from several starting offsets around df0; the fit that explains the peaks
    best (robust Cauchy objective) wins. The joint fit has shallow local optima when the
    coarse estimate is a few hertz off."""
    best = None
    for s0 in starts:
        df, f0, n = fit_df(t, f, snr, f0_fr, df0 + s0, voiced)
        obj = fit_df.objective if n else -1.0
        if best is None or obj > best[0]:
            best = (obj, df, f0, n)
    return best[1], best[2], best[3]


def _parabolic(C: np.ndarray, path: np.ndarray) -> np.ndarray:
    nfr = len(path)
    il, ir = np.clip(path - 1, 0, C.shape[1] - 1), np.clip(path + 1, 0, C.shape[1] - 1)
    a, b, c = C[np.arange(nfr), il], C[np.arange(nfr), path], C[np.arange(nfr), ir]
    den = a - 2 * b + c
    return np.clip(np.where(den < 0, 0.5 * (a - c) / np.where(den < 0, den, -1), 0.0), -1, 1)


def refine_f0(t, f, snr, f0_fr, df, voiced, iters: int = 4) -> np.ndarray:
    """Per voiced frame, least squares f = k f0 + df over the frame's spectral peaks with df
    fixed (harmonic numbers from the current pitch, Cauchy weights). Frames with too little
    support keep their pitch; the change is capped at 3%."""
    keep = voiced[t]
    t, f, snr = t[keep], f[keep], snr[keep]
    nfr = len(f0_fr)
    f0 = f0_fr.astype(float).copy()
    if not len(t):
        return f0
    w0 = np.minimum(snr, 100.0)
    for it in range(iters):
        k = np.round((f - df) / f0[t])
        r = f - df - k * f0[t]
        ok = (k >= 1) & (np.abs(r) < 0.25 * f0[t])
        w = w0 * ok / (1.0 + (r / 3.0) ** 2)
        Skk = np.bincount(t, w * k * k, nfr)
        Skf = np.bincount(t, w * k * (f - df), nfr)
        n = np.bincount(t, ok.astype(float), nfr)
        new = np.where((n >= 2) & (Skk > 0), Skf / np.maximum(Skk, 1e-12), f0)
        f0 = np.where(np.abs(np.log(new / f0_fr)) < 0.03, new, f0)
    return f0


def refine_f0_phasors(xa, f0_fr, df, voiced, N, dbin, sr: int = SR, iters: int = 2) -> np.ndarray:
    """Pitch correction from the harmonics' own phase drift: with the mixer at k Phi + df t,
    a pitch error delta turns harmonic k at k delta; per frame the slope of the residual
    instantaneous frequency over k is delta (phasor_fit), median-filtered over 5 frames."""
    wss = np.sum(np.hanning(WIN) ** 2)
    fr = np.arange(len(N)) * dbin

    def nz(f, lpf=40.0):
        return np.interp(f, fr, N) / wss * 4.0 / sr * (2 * lpf * 1.1)

    f0 = f0_fr.copy()
    if voiced.sum() < 5:
        return f0
    for _ in range(iters):
        f0_s = _per_sample(f0, len(xa))
        _, b, w = phasor_fit(xa, f0_s, voiced, nz, dbin, sr, df=df)
        corr = np.where(w > 0, b, 0.0)
        corr = np.clip(signal.medfilt(corr, 5), -0.03 * f0, 0.03 * f0)
        f0 = f0 + np.where(voiced, corr, 0.0)
    return f0


def refine_f0_coherent(xa, f0_fr, df, voiced, sr: int = SR, half: int = 256, span: float = 0.03,
                       nstep: int = 25, lpf: float = 120.0, dec: int = 8) -> np.ndarray:
    """Per voiced frame, the pitch scale (within +-span) that gathers the most harmonic energy
    coherently over +-half samples: harmonics heterodyned by k Phi with a wide low-pass, then
    turned by k (a - 1) (Phi(t) - Phi(t_c)) for each candidate a and summed over the window.
    This is what the phase demodulator needs: every harmonic up to 2.6 kHz inside its 30 Hz
    low-pass at once."""
    n = len(xa)
    nfr = len(f0_fr)
    t = np.arange(n) / sr
    xc = xa * np.exp(-2j * np.pi * df * t)
    f0_s = _per_sample(f0_fr, n)
    phi = 2 * np.pi * np.cumsum(f0_s) / sr
    sos = signal.butter(2, lpf, "low", fs=sr, output="sos")
    fmed = float(np.median(f0_fr[voiced])) if voiced.any() else 120.0
    kmax = int(BAND[1] / max(F0_MIN, 0.8 * fmed))
    ks = np.arange(2, kmax + 1)
    Zw = np.array([signal.sosfiltfilt(sos, xc * np.exp(-1j * k * phi))[::dec] for k in ks])
    phd = phi[::dec]
    alphas = np.linspace(-span, span, nstep)
    out = f0_fr.copy()
    h = half // dec
    win = np.hanning(2 * h + 1)
    for i in np.nonzero(voiced)[0]:
        c = (i * HOP + HOP // 2) // dec
        a, b = c - h, c + h + 1
        if a < 0 or b > Zw.shape[1]:
            continue
        dphi = phd[a:b] - phd[c]
        fk = ks * f0_fr[i]
        use = (fk + df >= BAND[0]) & (fk + df <= BAND[1])
        if use.sum() < 3:
            continue
        Zs = Zw[use, a:b] * win[None, :]
        kk = ks[use][:, None, None]
        # [k, alpha, t]
        rot = np.exp(-1j * kk * alphas[None, :, None] * dphi[None, None, :])
        E = np.abs((Zs[:, None, :] * rot).sum(2)) ** 2
        Et = E.sum(0)
        j = int(np.argmax(Et))
        aj = alphas[j]
        if 0 < j < nstep - 1:
            y0, y1, y2 = Et[j - 1], Et[j], Et[j + 1]
            den = y0 - 2 * y1 + y2
            if den < 0:
                aj += (alphas[1] - alphas[0]) * 0.5 * (y0 - y2) / den
        out[i] = f0_fr[i] * (1.0 + aj)
    return out


def weighted_median(v: np.ndarray, w: np.ndarray) -> float:
    o = np.argsort(v)
    c = np.cumsum(w[o])
    if c[-1] <= 0:
        return 0.0
    return float(v[o][np.searchsorted(c, 0.5 * c[-1])])


class Track:
    """Result of track(): per-frame pitch (Hz, true pitch with df removed), comb score,
    voicing probability, global df, the noise floor and the df-corrected analytic audio."""

    def __init__(self, **kw):
        self.__dict__.update(kw)


def _voicing(C_best: np.ndarray, snr_fr: np.ndarray) -> np.ndarray:
    """Voicing probability from the comb score at the tracked pitch and the frame's SNR."""
    z = (C_best - 0.35) / 0.12
    return 1.0 / (1.0 + np.exp(-np.clip(z, -30, 30)))


def track(x: np.ndarray, sr: int = SR, df_max: float = DF_MAX, df_known: float | None = None,
          refine: bool = True, df_init: float | None = None) -> Track:
    """Blind (f0, df) track of received SSB audio x (16 kHz float). df_known fixes the tuning
    error; df_init skips the coarse search and refines from there."""
    assert sr == SR, "C5 runs at 16 kHz"
    x = np.asarray(x, float)
    nfr = len(x) // HOP
    P, dbin = spectrogram(x, sr)
    N = noise_floor(P)
    L = log_snr(P, N)
    b0, b1 = int(BAND[0] / dbin), int(BAND[1] / dbin)
    snr_fr = 10 * np.log10(np.maximum(P[:, b0:b1].sum(1) / N[b0:b1].sum() - 1.0, 1e-3))

    # coarse df from the strongest frames
    if df_init is not None and df_known is None:
        df1, dfs, dscore = float(df_init), None, None
    elif df_known is None:
        act = np.argsort(-L[:, b0:b1].mean(1))[:min(nfr, 300)]
        act = np.sort(act)
        df0, dfs, dscore = coarse_df(L, dbin, act, step=2.0, df_max=df_max)
        # fine grid around the coarse peak
        f0s = _f0_grid(0.006)
        fine = np.arange(df0 - 3.0, df0 + 3.0 + 1e-9, 0.25)
        fs_ = np.array([comb_scores(L[act], f0s, d, dbin).max(1).sum() for d in fine])
        df1 = float(fine[int(np.argmax(fs_))])
    else:
        df1, dfs, dscore = float(df_known), None, None

    # pitch track on the df-corrected spectrum (comb at offset df1, no need to re-FFT)
    f0s = _f0_grid(0.005)
    C = comb_scores(L, f0s, df1, dbin)
    path = pitch_dp(C, f0s)
    i = path
    Cb = C[np.arange(nfr), i]
    Cu = comb_scores(L, f0s, df1, dbin, weighted=False)[np.arange(nfr), i]
    # parabolic refinement on the log-f0 grid
    f0 = np.exp(np.log(f0s[i]) + 0.005 * _parabolic(C, i))
    vprob = _voicing(Cu, snr_fr)

    xa = signal.hilbert(x)
    df = df1
    voiced = vprob > 0.5
    npk = 0
    t_, f_, s_ = spectral_peaks(P, N, dbin)
    if refine and df_known is None:
        df, _, npk = fit_df_multi(t_, f_, s_, f0, df1, voiced)
        if npk:
            # re-track the pitch on the refined offset
            C = comb_scores(L, f0s, df, dbin)
            path = pitch_dp(C, f0s)
            Cb = C[np.arange(nfr), path]
            Cu = comb_scores(L, f0s, df, dbin, weighted=False)[np.arange(nfr), path]
            vprob = _voicing(Cu, snr_fr)
            voiced = vprob > 0.5
            off = _parabolic(C, path)
            f0 = np.exp(np.log(f0s[path]) + 0.005 * off)
    if refine:
        f0 = refine_f0(t_, f_, s_, f0, df, voiced)
        f0 = refine_f0_phasors(xa, f0, df, voiced, N, dbin, sr)
        f0 = refine_f0_coherent(xa, f0, df, voiced, sr)
    return Track(npk=npk, f0=f0, vprob=vprob, comb=Cb, df=df, df_coarse=df1, P=P, N=N, dbin=dbin,
                 xa=xa, snr_fr=snr_fr, dfs=dfs, dscore=dscore)


def _per_sample(f0_fr: np.ndarray, n: int) -> np.ndarray:
    """Frame-rate pitch (centres k*HOP + HOP/2) to a per-sample track."""
    tc = np.arange(len(f0_fr)) * HOP + HOP // 2
    return np.interp(np.arange(n), tc, f0_fr)
