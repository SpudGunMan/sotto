"""ctypes binding to sotto's fixed-point raw-parameter synthesiser (c/fixed sotto_dec_synth_raw).

The same synthesiser the SottoTTS neural voices play through (c/tts/stts_cli.c): one 20 ms frame
(pitch, energy, the voicing of its two 10 ms halves, a 20-band envelope) in, 160 samples at 8 kHz
out, the odd half interpolated with the next frame. The library is compiled on first use into
nascosto/c6_synth/_build/ (git-ignored) with the system C compiler, the same flags as c/tts/Makefile.
SPDX-License-Identifier: MIT
"""
from __future__ import annotations

import ctypes
import hashlib
import os
import subprocess
import threading

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
SOTTO_ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
CDIR = os.path.join(SOTTO_ROOT, "c")
SRCS = (
    "fixed/fx_math.c",
    "fixed/fx_tables.c",
    "fixed/sotto_fx_dec.c",
)
DEFS = (
    "-DSOTTO_V36",
    "-DSOTTO_PITCH_THIRD",
)
FS = 8000
FRAME = 160                      # samples per 20 ms frame at 8 kHz
WO_MIN_Q32 = 26843546            # 50 Hz, the decoder's WO_MIN
WO_MAX_Q32 = 268435456           # 500 Hz
K = 20

_lock = threading.Lock()
_lib = None


class RawFrame(ctypes.Structure):
    _fields_ = [
        ("wo", ctypes.c_uint32),
        ("en", ctypes.c_int32),
        ("rk", ctypes.c_int32 * K),
        ("v", ctypes.c_int16 * 2),
    ]


def _build() -> str:
    srcs = [os.path.join(CDIR, s) for s in SRCS]
    h = hashlib.sha1()
    for s in srcs + [os.path.join(CDIR, "fixed", "fx.h"), os.path.join(CDIR, "fixed", "fx_internal.h")]:
        with open(s, "rb") as f:
            h.update(f.read())
    h.update(" ".join(DEFS).encode())
    out_dir = os.path.join(HERE, "_build")
    os.makedirs(out_dir, exist_ok=True)
    so = os.path.join(out_dir, f"libsotto_raw_{h.hexdigest()[:12]}.so")
    if not os.path.exists(so):
        tmp = so + f".{os.getpid()}.tmp"
        cc = os.environ.get("CC", "cc")
        cmd = [cc, "-O2", "-std=gnu99", "-fPIC", "-shared", *DEFS, "-I" + CDIR, "-I" + os.path.join(CDIR, "fixed"),
               "-o", tmp, *srcs, "-lm"]
        subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)
        os.replace(tmp, so)
    return so


def lib():
    global _lib
    with _lock:
        if _lib is None:
            L = ctypes.CDLL(_build())
            L.sotto_dec_create.restype = ctypes.c_void_p
            L.sotto_dec_destroy.argtypes = [ctypes.c_void_p]
            L.sotto_dec_synth_raw.argtypes = [ctypes.c_void_p, ctypes.POINTER(RawFrame), ctypes.POINTER(RawFrame),
                                              ctypes.POINTER(ctypes.c_short)]
            _lib = L
    return _lib


def f0_to_wo(f0_hz: np.ndarray) -> np.ndarray:
    wo = np.round(np.asarray(f0_hz, float) / FS * 2.0 ** 32)
    return np.clip(wo, WO_MIN_Q32, WO_MAX_Q32).astype(np.uint32)


def synth(f0_hz, en_db, rk_db, v_halves) -> np.ndarray:
    """Per 20 ms frame parameters -> float 8 kHz speech in [-1, 1].

    f0_hz [n] (any value where unvoiced), en_db [n] (sotto energy, dB of sum A^2 on the int16
    scale), rk_db [n, 20] (zero-mean envelope, dB), v_halves [n, 2] (0 unvoiced, 1 voiced,
    2 mixed). Returns n * 160 samples; the synthesiser's own delay is not removed (SYNTH_DELAY)."""
    L = lib()
    n = len(en_db)
    wo = f0_to_wo(f0_hz)
    en = np.clip(np.round(np.asarray(en_db, float) * 256), -60 * 256, 86 * 256).astype(np.int64)
    rk = np.clip(np.round(np.asarray(rk_db, float) * 256), -80 * 256, 90 * 256).astype(np.int64)
    vv = np.asarray(v_halves, np.int64)
    frames = (RawFrame * max(n, 1))()
    for i in range(n):
        fr = frames[i]
        fr.wo = int(wo[i])
        fr.en = int(en[i])
        for k in range(K):
            fr.rk[k] = int(rk[i, k])
        fr.v[0] = int(vv[i, 0])
        fr.v[1] = int(vv[i, 1])
    d = L.sotto_dec_create()
    out = np.zeros(n * FRAME, np.int16)
    buf = (ctypes.c_short * FRAME)()
    try:
        for i in range(n):
            nxt = ctypes.byref(frames[i + 1]) if i + 1 < n else None
            L.sotto_dec_synth_raw(d, ctypes.byref(frames[i]), nxt, buf)
            out[i * FRAME:(i + 1) * FRAME] = np.frombuffer(buf, np.int16)
    finally:
        L.sotto_dec_destroy(d)
    return out.astype(np.float32) / 32768.0
