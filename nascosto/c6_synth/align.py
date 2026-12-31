"""Oracle phoneme events for test speech: text + audio -> timed PhonemeEvents (stand-in for C1).

C1 owns the real oracle forced aligner. Until it lands, C6's gate gets its oracle phonemes here:
the words are spelled in the 64-symbol set (espeak-ng en-us when installed, as the voices were
trained, else tts/stts_frontend.py), the SottoTTS voice reads them at its own pace, and dynamic
time warping of the voice's spectra against the real speech's (log mel bands, per-utterance
mean removed, slopes between 1/2 and 2) carries each token's boundaries over to the real audio.
SPDX-License-Identifier: MIT
"""
from __future__ import annotations

import re
import shutil
import subprocess

import numpy as np

from nascosto.contracts import PhonemeEvent
from tts import stts_ref as R

from . import analysis as A
from . import sotto_raw
from . import stts_drive as D


def word_ipa(word: str, espeak: bool = False) -> str:
    """One word in the voices' IPA: espeak-ng (as they were trained) when asked and installed,
    else tts/stts_frontend.py (no system dependency, the same on every machine)."""
    if espeak and shutil.which("espeak-ng"):
        r = subprocess.run(["espeak-ng", "-v", "en-us", "-q", "--ipa"], input=word, capture_output=True,
                           text=True, check=True)
        return r.stdout.strip().replace("\n", " ")
    from tts import stts_frontend
    return stts_frontend.text_to_ipa(word).rstrip(".")


def text_ids(text: str, espeak: bool = False) -> list[int]:
    """Sentence -> [BOS, phoneme ids with word spaces, EOS], spelled word by word."""
    words = re.sub(r"[^a-z' ]", " ", text.lower()).split()
    if espeak and shutil.which("espeak-ng"):
        ipa = " ".join(word_ipa(w, True) for w in words)
    else:
        from tts import stts_frontend
        ipa = stts_frontend.text_to_ipa(" ".join(words)).rstrip(".")
    ids, _ = R.ipa_to_ids(ipa)
    return ids


def band_features(x16: np.ndarray, n: int | None = None) -> np.ndarray:
    """[n, 21] log mel-band energies (20 KFREQ triangles + total) with per-band mean removed."""
    n = n or A.n_frames(len(x16))
    P = np.abs(A.spectra8(A.to8k(x16), n)) ** 2
    f = np.arange(A.NFFT // 2) * A.FS8 / A.NFFT
    edges = np.concatenate([[100.0], A.KFREQ, [3900.0]])
    fb = np.zeros((A.K, A.NFFT // 2))
    for k in range(A.K):
        lo, c, hi = edges[k], edges[k + 1], edges[k + 2]
        fb[k] = np.clip(np.minimum((f - lo) / (c - lo), (hi - f) / (hi - c)), 0, None)
    E = np.log10(P[:, :A.NFFT // 2] @ fb.T + 1e-3)
    tot = np.log10(P[:, :A.NFFT // 2].sum(1) + 1e-3)[:, None]
    F = np.concatenate([E, tot], 1)
    return F - F.mean(0)


def dtw_path(C: np.ndarray) -> np.ndarray:
    """Symmetric DTW with local slopes 1/2..2 over cost C[i, j]: path as [(i, j)] from (0,0) to end."""
    n, m = C.shape
    INF = 1e18
    Dm = np.full((n, m), INF)
    Bk = np.zeros((n, m), np.int8)
    Dm[0, 0] = C[0, 0]
    for i in range(1, n):
        a = np.full(m, INF)
        b = np.full(m, INF)
        c = np.full(m, INF)
        a[1:] = Dm[i - 1, :-1]                               # (i-1, j-1)
        if i >= 2:
            b[1:] = Dm[i - 2, :-1] + C[i - 1, 1:]            # (i-2, j-1) via (i-1, j)
        c[2:] = Dm[i - 1, :-2] + C[i, 1:-1]                  # (i-1, j-2) via (i, j-1)
        st = np.stack([a, b, c])
        k = np.argmin(st, 0)
        Dm[i] = C[i] + st[k, np.arange(m)]
        Bk[i] = k
    i, j = n - 1, m - 1
    path = [(i, j)]
    while i > 0 or j > 0:
        k = Bk[i, j]
        if k == 0:
            i, j = i - 1, j - 1
            path.append((i, j))
        elif k == 1:
            path.append((i - 1, j))
            i, j = i - 2, j - 1
            path.append((i, j))
        else:
            path.append((i, j - 1))
            i, j = i - 1, j - 2
            path.append((i, j))
        if i < 0 or j < 0:
            break
    return np.array(path[::-1])


def tts_render(ids, frames=None, name: str = D.DEFAULT_VOICE):
    """Phoneme ids (+ frames per token, default the voice's own) -> (16 kHz speech, frames)."""
    x, dur = D.token_states(ids, name)
    frames = dur if frames is None else np.asarray(frames)
    p = D.head_to_params(D.head_frames(x, frames, name))
    y = A.to16k(sotto_raw.synth(p["f0"], p["en"], p["rk"], p["v"]))
    y = np.r_[y[80:], np.zeros(80)]          # sotto_raw synthesiser delay, 5 ms
    return y, frames


def events_from_bounds(ids, bounds_ms, lag_ms: float = 0.0) -> list[PhonemeEvent]:
    """Token bounds (ms, len(ids) + 1) -> events; lag_ms is taken off every inner bound, to turn the
    voice's frame times into acoustic times (stts_drive.VOICE_LAG_MS)."""
    bounds_ms = np.asarray(bounds_ms, float).copy()
    if lag_ms:
        bounds_ms[1:-1] = np.maximum(bounds_ms[1:-1] - lag_ms, 0.0)
        bounds_ms = np.maximum.accumulate(bounds_ms)
    ev = []
    for k, pid in enumerate(ids):
        s, e = int(round(bounds_ms[k])), int(round(bounds_ms[k + 1]))
        ev.append(PhonemeEvent(ph_id=int(pid), start_ms=s, dur_ms=max(1, e - s), conf_q8=255))
    return ev


def align(x16: np.ndarray, text: str, name: str = D.DEFAULT_VOICE, espeak: bool = False) -> list[PhonemeEvent]:
    """Real speech + its text -> oracle PhonemeEvents (one per token, BOS and EOS included)."""
    ids = text_ids(text, espeak)
    y, frames = tts_render(ids, name=name)
    Fr = band_features(x16)
    Ft = band_features(y)
    C = np.sqrt(((Ft[:, None, :] - Fr[None, :, :]) ** 2).sum(-1))
    path = dtw_path(C)
    # TTS 10 ms frame -> real 10 ms frame (mean over the path's matches)
    m = np.zeros(len(Ft))
    cnt = np.zeros(len(Ft))
    np.add.at(m, path[:, 0], path[:, 1])
    np.add.at(cnt, path[:, 0], 1)
    m = m / np.maximum(cnt, 1)
    tb = np.concatenate([[0], np.cumsum(frames) * 2])       # token bounds in TTS 10 ms frames
    tb = np.minimum(tb, len(Ft))
    rb = np.interp(tb, np.arange(len(Ft) + 1), np.r_[m, len(Fr)]) * 10.0
    rb[0], rb[-1] = 0.0, len(x16) / 16.0
    rb = np.maximum.accumulate(rb)
    return events_from_bounds(ids, rb, lag_ms=D.VOICE_LAG_MS)


# ------------------------------------------------------------------ production RX cue-weighted aligner

ANCHOR_CONF_Q8 = 255
UNTIMED_CONF_Q8 = 254


def is_sparse_anchored(events) -> bool:
    """True if `events` carries sparse timing anchors (UNTIMED_CONF_Q8 on un-anchored tokens)."""
    return any(e.conf_q8 == UNTIMED_CONF_Q8 for e in events)


def _sig(x):
    return 1.0 / (1.0 + np.exp(-np.clip(x, -30.0, 30.0)))


def dtw_path_banded(
    C: np.ndarray,
    band: int | None = None,
    can_hold: np.ndarray | None = None,
    hold_pen: float = 0.5,
) -> np.ndarray:
    """Break-aware, band-constrained DTW over cost matrix C[n, m].

    Spoken phone frames obey local slopes 1/2..2 ((i-1,j-1), (i-2,j-1), (i-1,j-2)) so no phone
    can be crushed to 0 ms or stretched past 2x. Frames where `can_hold[i]` is True (word spaces,
    BOS, punctuation) also permit horizontal steps (i, j-1) so silent pauses of arbitrary length
    between anchors are absorbed cleanly into breaks rather than distorting neighbouring phones.
    """
    n, m = C.shape
    if n <= 1 or m <= 1:
        return np.array([[0, 0], [max(0, n - 1), max(0, m - 1)]], dtype=int)

    INF = 1e18
    Dm = np.full((n, m), INF)
    Bk = np.zeros((n, m), np.int8)
    Dm[0, 0] = C[0, 0]
    slope = (m - 1) / max(1, n - 1)
    b = max(n, m) if band is None else max(6, int(band))
    hold = np.zeros(n, dtype=bool) if can_hold is None else np.asarray(can_hold, dtype=bool)

    if hold[0]:
        for j in range(1, min(m, b + 1)):
            Dm[0, j] = Dm[0, j - 1] + C[0, j] + hold_pen
            Bk[0, j] = 3

    for i in range(1, n):
        center = int(round(i * slope))
        j0 = max(0, center - b)
        j1 = min(m, center + b + 1)
        if j0 >= j1:
            continue
        js = np.arange(j0, j1)
        a = np.full(j1 - j0, INF)
        b_step = np.full(j1 - j0, INF)
        c_step = np.full(j1 - j0, INF)

        m1 = js >= 1
        if m1.any():
            a[m1] = Dm[i - 1, js[m1] - 1]
            if i >= 2:
                b_step[m1] = Dm[i - 2, js[m1] - 1] + C[i - 1, js[m1]]
        m2 = js >= 2
        if m2.any():
            c_step[m2] = Dm[i - 1, js[m2] - 2] + C[i, js[m2] - 1]

        st = np.stack([a, b_step, c_step])
        k = np.argmin(st, 0)
        Dm[i, j0:j1] = C[i, j0:j1] + st[k, np.arange(j1 - j0)]
        Bk[i, j0:j1] = k

        if hold[i]:
            for j in range(max(1, j0), j1):
                cand = Dm[i, j - 1] + C[i, j] + hold_pen
                if cand < Dm[i, j]:
                    Dm[i, j] = cand
                    Bk[i, j] = 3

    if not np.isfinite(Dm[n - 1, m - 1]) or Dm[n - 1, m - 1] >= INF * 0.5:
        # Fallback: relax band and allow hold everywhere with stronger penalty
        if band is not None and band < max(n, m):
            return dtw_path_banded(C, band=None, can_hold=hold, hold_pen=hold_pen)
        # Extreme rate ratio: allow gentle 3-step everywhere so path always reaches (n-1, m-1)
        Dm = np.full((n, m), INF)
        Bk = np.zeros((n, m), np.int8)
        Dm[0, 0] = C[0, 0]
        for j in range(1, m):
            Dm[0, j] = Dm[0, j - 1] + C[0, j] + 0.3
            Bk[0, j] = 3
        for i in range(1, n):
            Dm[i, 0] = Dm[i - 1, 0] + C[i, 0] + 0.3
            Bk[i, 0] = 4
            for j in range(1, m):
                d0 = Dm[i - 1, j - 1]
                d3 = Dm[i, j - 1] + (hold_pen if hold[i] else 0.3)
                d4 = Dm[i - 1, j] + 0.3
                if d0 <= d3 and d0 <= d4:
                    Dm[i, j], Bk[i, j] = C[i, j] + d0, 0
                elif d3 <= d4:
                    Dm[i, j], Bk[i, j] = C[i, j] + d3, 3
                else:
                    Dm[i, j], Bk[i, j] = C[i, j] + d4, 4

    i, j = n - 1, m - 1
    path = [(i, j)]
    while i > 0 or j > 0:
        k = Bk[i, j]
        if k == 0:
            i, j = i - 1, j - 1
            path.append((i, j))
        elif k == 1:
            path.append((i - 1, j))
            i, j = i - 2, j - 1
            path.append((i, j))
        elif k == 2:
            path.append((i, j - 1))
            i, j = i - 1, j - 2
            path.append((i, j))
        elif k == 3:
            j -= 1
            path.append((i, j))
        else:
            i -= 1
            path.append((i, j))
        if i <= 0 and j <= 0:
            break
    return np.array(path[::-1], dtype=int)


def _cue_cost_matrix(rkt, ent_n, pvt, rkc, w_hat, has_rk, enc_n, vpc, we) -> np.ndarray:
    """Vectorized [nt, nc] cost matrix between TTS params and noise-subtracted AnalogCues."""
    # Weighted mean-removed RMS spectral distance across in-band KFREQ bands:
    # var_w(Rt - Rc) = E_w[(Rt - Rc)^2] - (E_w[Rt - Rc])^2
    wr = w_hat * rkc
    mean_c = wr.sum(1)                                       # [nc]
    sq_c = (w_hat * (rkc ** 2)).sum(1)                       # [nc]
    mean_diff = rkt @ w_hat.T - mean_c[None, :]              # [nt, nc]
    sq_diff = (rkt ** 2) @ w_hat.T - 2.0 * (rkt @ wr.T) + sq_c[None, :]
    d_rk = np.sqrt(np.maximum(sq_diff - mean_diff ** 2, 0.0)) / 8.0
    d_rk *= has_rk[None, :]

    d_v = np.abs(pvt[:, None] - vpc[None, :]) * (0.3 + 0.7 * we[None, :])
    d_en = np.abs(ent_n[:, None] - enc_n[None, :])
    return 0.8 * d_rk + 1.0 * d_v + 1.5 * d_en


_BREAK_IDS = frozenset(list(range(0, 10)) + list(range(60, 64)))


def align_to_cues(
    events,
    cues,
    n10: int,
    voice: str = D.DEFAULT_VOICE,
    use_anchors: bool = True,
    band_frac: float = 0.40,
) -> list[PhonemeEvent]:
    """Align sparse-anchored or untimed PhonemeEvents to noise-subtracted AnalogCues.

    Pins anchored events (conf_q8 == ANCHOR_CONF_Q8) to their anchor timestamps (compensating
    for stts_drive.VOICE_LAG_MS), and between consecutive anchors runs break-aware,
    band-constrained DTW matching the rendered SottoTTS voice's spectral envelope (rk_db),
    voicing, and energy against the AnalogCues weighted by rk_snr_db.
    """
    ev = list(events)
    if not ev or n10 <= 0:
        return ev

    ids = [int(e.ph_id) for e in ev]
    x, pred_dur = D.token_states(ids, voice)
    p = D.head_to_params(D.head_frames(x, pred_dur, voice))
    n20_tts = len(p["en"])
    n_tts = 2 * n20_tts
    if n_tts == 0:
        return ev

    rep = np.arange(n_tts) // 2
    rkt = p["rk"][rep]
    ent = p["en"][rep]
    vt = p["v"][rep, np.arange(n_tts) % 2] > 0
    pvt = np.where(vt, np.maximum(p["pv"][rep], 0.5), np.minimum(p["pv"][rep], 0.5))
    tb = np.concatenate([[0], np.cumsum(pred_dur) * 2])

    # Mark TTS frames belonging to break/silence tokens (can stretch arbitrarily for pauses)
    is_break_f = np.zeros(n_tts, dtype=bool)
    for k, pid in enumerate(ids):
        if pid in _BREAK_IDS:
            is_break_f[int(tb[k]):int(tb[k + 1])] = True

    # Unpack AnalogCue arrays on the n10 10 ms grid
    from nascosto.contracts import N_RK_BANDS
    rkc = np.zeros((n10, N_RK_BANDS), dtype=float)
    rsc = np.full((n10, N_RK_BANDS), -30.0, dtype=float)
    enc = np.full(n10, -60.0, dtype=float)
    snc = np.full(n10, -30.0, dtype=float)
    vpc = np.zeros(n10, dtype=float)
    for c in cues:
        i = c.frame_idx
        if 0 <= i < n10:
            rkc[i] = c.rk_db
            rsc[i] = c.rk_snr_db
            enc[i] = c.energy_db
            snc[i] = c.snr_db
            vpc[i] = c.voiced_prob if c.f0_hz > 0 else min(c.voiced_prob, 0.35)

    # Mask out-of-band bands (C5/C6 mark OOB as rk_snr_db == -20 dB) and weight in-band by SNR
    inband = rsc > -18.0
    wb = np.where(inband, _sig((rsc - (-6.0)) / 4.0), 0.0)
    wsum = wb.sum(1, keepdims=True)
    w_hat = wb / np.maximum(wsum, 1e-6)
    has_rk = (wsum[:, 0] > 0.15).astype(float)
    we = _sig((snc - (-8.0)) / 5.0)

    # Light 3-frame Hann smoothing on noisy cue features to suppress -3 dB frame jitter
    if n10 >= 3:
        ker = np.array([0.25, 0.5, 0.25])
        enc = np.convolve(np.pad(enc, 1, mode="edge"), ker, mode="valid")
        vpc = np.convolve(np.pad(vpc, 1, mode="edge"), ker, mode="valid")
        rkc = np.apply_along_axis(lambda col: np.convolve(np.pad(col, 1, mode="edge"), ker, mode="valid"), 0, rkc)

    ent_lo, ent_hi = float(np.percentile(ent, 10)), float(np.percentile(ent, 90))
    enc_lo, enc_hi = float(np.percentile(enc, 10)), float(np.percentile(enc, 90))
    ent_n = np.clip((ent - ent_lo) / max(ent_hi - ent_lo, 10.0), 0.0, 1.2)
    enc_n = np.clip((enc - enc_lo) / max(enc_hi - enc_lo, 6.0), 0.0, 1.2)

    # Per-band CMN over active speech frames (removes fixed speaker spectral tilt vs Sweet voice)
    tts_sp = ent_n > 0.35
    if tts_sp.any():
        rkt = rkt - rkt[tts_sp].mean(0, keepdims=True)
    w_sp = wb * ((enc_n > 0.35)[:, None])
    w_sp_sum = w_sp.sum(0, keepdims=True)
    rkc_mean = np.where(w_sp_sum > 3.0, (w_sp * rkc).sum(0, keepdims=True) / np.maximum(w_sp_sum, 1e-6), 0.0)
    rkc = rkc - rkc_mean

    # Collect monotonic anchor pairs (token_index, cue_frame_float), skipping SPACE/BOS
    space_id = R.SYM_TO_ID[" "]
    lag_f = D.VOICE_LAG_MS / 10.0
    anchors: list[tuple[int, float]] = [(0, 0.0)]
    if use_anchors and is_sparse_anchored(ev):
        last_k, last_f = 0, 0.0
        for k, e in enumerate(ev):
            if k == 0 or e.conf_q8 != ANCHOR_CONF_Q8:
                continue
            if e.ph_id in (R.BOS_ID, R.EOS_ID, space_id):
                continue
            f = float(np.clip(e.start_ms / 10.0 + lag_f, 0.0, float(n10)))
            if k > last_k and f > last_f + 1.0:
                anchors.append((k, f))
                last_k, last_f = k, f
    # End anchor
    if ev[-1].ph_id == R.EOS_ID and use_anchors and is_sparse_anchored(ev):
        end_f = float(np.clip(ev[-1].start_ms / 10.0 + lag_f, anchors[-1][1], float(n10)))
        if len(ids) - 1 > anchors[-1][0] and end_f > anchors[-1][1] + 1.0:
            anchors.append((len(ids) - 1, end_f))
    if anchors[-1][0] < len(ids):
        anchors.append((len(ids), float(n10)))

    # Align each inter-anchor segment with break-aware band-constrained cue-weighted DTW
    rb = np.zeros(len(ids) + 1, dtype=float)
    rb[0] = 0.0
    for (ka, fa), (kb, fb) in zip(anchors, anchors[1:]):
        rb[ka] = fa * 10.0
        rb[kb] = fb * 10.0
        if kb <= ka:
            continue
        ta, tb_seg = int(tb[ka]), int(tb[kb])
        ca = int(np.clip(round(fa), 0, n10))
        cb = int(np.clip(round(fb), ca, n10))
        nt = tb_seg - ta
        nc = cb - ca

        if nt <= 1 or nc <= 1:
            frac = (tb[ka:kb + 1] - ta) / max(1, nt)
            rb[ka:kb + 1] = (fa + frac * (fb - fa)) * 10.0
            continue

        C = _cue_cost_matrix(
            rkt[ta:tb_seg], ent_n[ta:tb_seg], pvt[ta:tb_seg],
            rkc[ca:cb], w_hat[ca:cb], has_rk[ca:cb], enc_n[ca:cb], vpc[ca:cb], we[ca:cb],
        )
        band = max(12, int(round(band_frac * max(nt, nc))))
        path = dtw_path_banded(C, band=band, can_hold=is_break_f[ta:tb_seg])
        m = np.zeros(nt, dtype=float)
        cnt = np.zeros(nt, dtype=float)
        np.add.at(m, path[:, 0], path[:, 1])
        np.add.at(cnt, path[:, 0], 1.0)
        m /= np.maximum(cnt, 1.0)

        local_tb = tb[ka:kb + 1] - ta
        local_f = np.interp(local_tb, np.arange(nt + 1), np.r_[m, float(nc)])
        if nc > 0:
            local_f = fa + (fb - fa) * (local_f / float(nc))
        rb[ka:kb + 1] = local_f * 10.0

    rb[0] = 0.0
    rb[-1] = float(n10) * 10.0
    rb = np.maximum.accumulate(rb)
    return events_from_bounds(ids, rb, lag_ms=D.VOICE_LAG_MS)
