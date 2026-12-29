"""Drive the SottoTTS neural voice (tts/stts_ref.py) with durations given from outside.

stts_ref.infer_stts_np predicts its own frames per token. C6 knows each phoneme's timing from
the decoded PhonemeEvents, so this runs the same token stack and then expands the token states
with the given frame counts (zero allowed: the token still shapes its neighbours through the
token stack, it just gets no frames), with the same position features, frame stack and head as
the reference. The head's 28 outputs per 20 ms frame become sotto parameters exactly as
c/tts/stts_net.c stts_params does.
SPDX-License-Identifier: MIT
"""
from __future__ import annotations

import functools
import math
import os

import numpy as np

from tts import stts_ref as R

VOICE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "c", "tts", "voices"))
DEFAULT_VOICE = "sweet"
FRAME_MS = 20
# The voice's sound for a token starts about this much before the token's first frame (it learned
# Kokoro's alignment). PhonemeEvents carry acoustic times (C1's aligner is checked against TIMIT
# labels), so C6 places each token's frames this much after its event; measured on C1's oracle
# events, STOI peaked at +30..40 ms on all 7 clips.
VOICE_LAG_MS = 35


@functools.lru_cache(maxsize=4)
def voice(name: str = DEFAULT_VOICE):
    with open(os.path.join(VOICE_DIR, f"{name}.stts"), "rb") as f:
        blob = f.read()
    cfg, w = R.load_stts(blob)
    return cfg, w


def token_states(ids, name: str = DEFAULT_VOICE):
    """(token states [n, d], predicted frames per token [n]) for a phoneme id sequence."""
    cfg, w = voice(name)
    x = R._q8(w["emb"][np.asarray(ids, dtype=np.int64)] @ w["proj_w"].T + w["proj_b"])
    for blk in w["tok"]:
        x = R._block(x, blk)
    logd = (x @ w["dur_w"].T + w["dur_b"]).reshape(-1)
    dur = np.maximum(1, np.round(np.expm1(logd))).astype(np.int32)
    return x, dur


def head_frames(x, frames, name: str = DEFAULT_VOICE) -> np.ndarray:
    """Token states + frames per token (>= 0) -> [sum(frames), 28] head outputs."""
    cfg, w = voice(name)
    frames = np.asarray(frames, np.int64)
    T = int(frames.sum())
    if T == 0:
        return np.zeros((0, cfg.n_out), np.float32)
    frm = np.zeros((T, cfg.d), dtype=np.float32)
    pf = np.zeros((T, 3), dtype=np.float32)
    t = 0
    for i, D in enumerate(frames.tolist()):
        if D <= 0:
            continue
        frm[t:t + D] = x[i]
        a = (np.arange(D, dtype=np.float32) + 0.5) / float(D)
        pf[t:t + D, 0] = a
        pf[t:t + D, 1] = 1.0 - a
        pf[t:t + D, 2] = math.log(float(D)) / 3.0
        t += D
    h = R._q8(frm + (pf @ w["pos_w"].T + w["pos_b"]))
    for blk in w["frm"]:
        h = R._block(h, blk)
    return R._q8(h @ w["head_w"].T + w["head_b"])


def head_to_params(o: np.ndarray) -> dict:
    """[T, 28] head outputs -> sotto parameters per 20 ms frame (stts_net.c stts_params, in float):
    f0 Hz, en dB, v halves [T, 2] (0/1/2), rk dB [T, 20] zero mean, plus voicing posteriors."""
    o = np.asarray(o, float)
    f0 = np.clip(R.F0_REF_HZ * 2.0 ** np.clip(o[:, 0], -2, 2), 50.0, 500.0)
    en = np.clip(o[:, 1] * R.EN_SCALE_DB + R.EN_MEAN_DB, -60.0, 86.0)
    v = np.stack([np.argmax(o[:, 2:5], 1), np.argmax(o[:, 5:8], 1)], 1)
    rk = R.RK_SCALE_DB * (o[:, 8:28] - o[:, 8:28].mean(1, keepdims=True))
    rk = np.clip(rk, -80.0, 90.0)

    def soft(z):
        e = np.exp(z - z.max(1, keepdims=True))
        return e / e.sum(1, keepdims=True)
    pv = 1.0 - 0.5 * (soft(o[:, 2:5])[:, 0] + soft(o[:, 5:8])[:, 0])   # P(not unvoiced)
    return {
        "f0": f0,
        "en": en,
        "v": v,
        "rk": rk,
        "pv": pv,
    }
