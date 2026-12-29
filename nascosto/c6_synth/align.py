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
