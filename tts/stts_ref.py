"""SottoTTS neural voices (.stts) in NumPy: the float reference that c/tts/stts_net.c matches.

A copy of the inference half of blowfang tools/sotto_tts/model.py (load_stts, infer_stts_np,
head_to_sfrm10ms; blowfang PR #606, MIT, same authors), so this repository can check its C port
without blowfang or PyTorch. The voices themselves are c/tts/voices/*.stts (c/tts/voices/README.md).

    cfg, w = load_stts(blob)
    dur, out = infer_stts_np(blob, ids)     # frames per token, [frames, 28] head outputs
SPDX-License-Identifier: MIT
"""
import math
import struct
import zlib
from types import SimpleNamespace

import numpy as np

STTS_MAGIC = b"STTS"
STTS_VERSION = 1
F0_REF_HZ = 150.0
EN_MEAN_DB = 50.0
EN_SCALE_DB = 30.0
RK_SCALE_DB = 20.0


# The 64-symbol phoneme set (blowfang tools/sotto_tts/phonemes.py): espeak-ng en-us IPA, one id each
SYMBOLS = (
    "^",   # 0: BOS / leading pause (Kokoro token 0)
    "$",   # 1: EOS / trailing pause (Kokoro token 0)
    " ",   # 2: word space
    ".",   # 3: period
    ",",   # 4: comma
    "?",   # 5: question mark
    "!",   # 6: exclamation
    ":",   # 7: colon
    ";",   # 8: semicolon
    "-",   # 9: hyphen / short break
    "ˈ",   # 10: primary stress
    "ˌ",   # 11: secondary stress
    "ː",   # 12: length mark
    # Consonants (28)
    "p", "b", "t", "d", "k", "ɡ", "ʔ", "ɾ",  # 13..20
    "f", "v", "θ", "ð", "s", "z", "ʃ", "ʒ", "h",  # 21..29
    "m", "n", "ŋ", "l", "ɹ", "w", "j",  # 30..36
    "r", "x", "c", "g",  # 37..40 (rare espeak-ng fallbacks / aliases)
    # Vowels (19)
    "i", "ɪ", "e", "ɛ", "æ", "a", "ɑ", "ɒ", "ɔ", "o",  # 41..50
    "ʊ", "u", "ʌ", "ə", "ɚ", "ɜ", "ɐ", "ᵻ", "ᵊ",  # 51..59
    # Reserved / extra prosody slots (4)
    "(", ")", '"', "—",  # 60..63
)

assert len(SYMBOLS) == 64

SYM_TO_ID = {s: i for i, s in enumerate(SYMBOLS)}
BOS_ID = 0
EOS_ID = 1

# Normalize any rare alternate codepoints into our 64-symbol set.
ALIASES = {
    "g": "ɡ",
    "’": "'",
    "–": "-",
    "…": ".",
    "\n": " ",
    "\t": " ",
}


def ipa_to_ids(ipa: str) -> tuple[list[int], list[int]]:
    """Map an espeak-ng/Kokoro IPA string to (sotto_ids, kept_char_indices).

    Returns compact IDs framed [BOS, ..., EOS] and the corresponding index into
    Kokoro's [0, *toks, 0] token sequence (so exact Kokoro durations transfer 1-to-1).
    """
    ids = [BOS_ID]
    src_idx = [0]
    for i, ch in enumerate(ipa):
        ch = ALIASES.get(ch, ch)
        pid = SYM_TO_ID.get(ch)
        if pid is not None:
            ids.append(pid)
            src_idx.append(i + 1)  # +1 because Kokoro prepends token 0
    ids.append(EOS_ID)
    src_idx.append(len(ipa) + 1)  # Kokoro's trailing token 0
    return ids, src_idx


def load_stts(blob):
    """CRC-checked STTS blob -> (cfg, float32 weights), as model.py dequantises them."""
    if len(blob) < 40 or blob[:4] != STTS_MAGIC:
        raise ValueError("not an STTS blob")
    fields = struct.unpack_from("<4s12HI", blob, 0)
    _, ver, hdr, vocab, e, d, n_tok, n_frm, kern, mult, n_out, fps, _flags, pay_len = fields
    if ver != STTS_VERSION or hdr != 32 or len(blob) != 32 + pay_len + 8:
        raise ValueError("STTS header/size mismatch")
    payload = blob[32:32 + pay_len]
    crc_pay, crc_all = struct.unpack_from("<II", blob, 32 + pay_len)
    if zlib.crc32(payload) != crc_pay or zlib.crc32(blob[:32 + pay_len]) != crc_all:
        raise ValueError("STTS CRC-32 mismatch")
    pos = 0

    def get_i8(shape):
        nonlocal pos
        (sc,) = struct.unpack_from("<f", payload, pos)
        pos += 4
        n = int(np.prod(shape))
        a = np.frombuffer(payload, dtype=np.int8, count=n, offset=pos).reshape(shape).astype(np.float32) * sc
        pos += n
        return a

    def get_b16(n):
        nonlocal pos
        a = np.frombuffer(payload, dtype="<i2", count=n, offset=pos).astype(np.float32) / 256.0
        pos += 2 * n
        return a

    dm = d * mult
    w = {"emb": get_i8((vocab, e)), "proj_w": get_i8((d, e)), "proj_b": get_b16(d)}
    for name, nb in (("tok", n_tok), ("frm", n_frm)):
        w[name] = [dict(dw_w=get_i8((d, kern)),
                        dw_b=get_b16(d),
                        norm_w=get_i8((d,)),
                        p1_w=get_i8((dm, d)),
                        p1_b=get_b16(dm),
                        p2_w=get_i8((d, dm)),
                        p2_b=get_b16(d),
                        gamma=get_i8((d,))) for _ in range(nb)]
    w["dur_w"] = get_i8((1, d))
    w["dur_b"] = get_b16(1)
    w["pos_w"] = get_i8((d, 3))
    w["pos_b"] = get_b16(d)
    w["head_w"] = get_i8((n_out, d))
    w["head_b"] = get_b16(n_out)
    assert pos == len(payload)
    cfg = SimpleNamespace(vocab=vocab, e=e, d=d, n_tok=n_tok, n_frm=n_frm, kern=kern, mult=mult,
                          n_out=n_out, fps=fps)
    return cfg, w


def _q8(x):
    return np.clip(np.round(x * 256.0), -32767.0, 32767.0).astype(np.float32) / 256.0


def _hardswish(x):
    return x * np.clip(x + 3.0, 0.0, 6.0) / 6.0


def _block(x, blk):
    T = x.shape[0]
    kern = blk["dw_w"].shape[1]
    half = kern // 2
    xp = np.pad(x, ((half, half), (0, 0)))
    y = np.zeros_like(x)
    for k in range(kern):
        y += xp[k:k + T] * blk["dw_w"][:, k]
    y = _q8(y + blk["dw_b"])
    y = _q8(y * (1.0 / np.sqrt(np.mean(y * y, axis=-1, keepdims=True) + 1e-5)) * blk["norm_w"])
    h = _q8(_hardswish(y @ blk["p1_w"].T + blk["p1_b"]))
    o = h @ blk["p2_w"].T + blk["p2_b"]
    return _q8(x + o * blk["gamma"])


def infer_stts_np(blob, ids, length_scale=1.0):
    """int8 weights, Q8 activations: (frames per token, [frames, 28] head outputs)."""
    cfg, w = load_stts(blob)
    x = _q8(w["emb"][np.asarray(ids, dtype=np.int64)] @ w["proj_w"].T + w["proj_b"])
    for blk in w["tok"]:
        x = _block(x, blk)
    logd = (x @ w["dur_w"].T + w["dur_b"]).reshape(-1)
    dur = np.maximum(1, np.round(np.expm1(logd) * length_scale)).astype(np.int32)
    T = int(dur.sum())
    frm = np.zeros((T, cfg.d), dtype=np.float32)
    pf = np.zeros((T, 3), dtype=np.float32)
    t = 0
    for i, D in enumerate(dur.tolist()):
        frm[t:t + D] = x[i]
        a = (np.arange(D, dtype=np.float32) + 0.5) / float(D)
        pf[t:t + D, 0] = a
        pf[t:t + D, 1] = 1.0 - a
        pf[t:t + D, 2] = math.log(float(D)) / 3.0
        t += D
    h = _q8(frm + (pf @ w["pos_w"].T + w["pos_b"]))
    for blk in w["frm"]:
        h = _block(h, blk)
    return dur, _q8(h @ w["head_w"].T + w["head_b"])
