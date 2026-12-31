"""The slim sotto 1200 encoder (c/fixed/sotto_fx_slim.c, docs/sotto-slim.md): ordinary
sotto 1200 superframes that the ordinary decoder plays, close to the full encoder's quality,
and the same bits on every machine. Needs make -C c fixed.
SPDX-License-Identifier: MIT"""
import hashlib
import os
import subprocess
import sys

import numpy as np
import pytest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "sim"))
sys.path.insert(0, os.path.join(ROOT, "tools"))

FX = os.path.join(ROOT, "c", "fixed")
SLIM = os.path.join(FX, "sotto_slim_enc")
FULL = os.path.join(FX, "sotto_enc_fx")
DEC = os.path.join(FX, "sotto_dec_fx")

need = pytest.mark.skipif(not all(os.path.exists(p) for p in (SLIM, FULL, DEC)), reason="needs make -C c fixed")

# SHA-256 of the superframes for the first 6 s of each voice. The encoder is integer only, so
# they are the same on any machine; after a change that is meant to move them, put the new
# values here and say in the PR what PESQ did (docs/sotto-slim.md has the numbers to beat).
GOLDEN = {
    "female_libri198_14s": "86b697f7f8d9df4f93be668e8ad7e499a2f1e31d49833973db0f050030ecbb78",
    "male_libri3436_15s": "33703fc0580ff2b31fb29c11743264b9b06cc0245e24d70732dc34cb16243c41",
}


def _voice(name, seconds=6.0):
    import soundfile as sf
    x, fs = sf.read(os.path.join(ROOT, "docs", "samples", name + "__original.flac"))
    assert fs == 8000
    return np.round(x[:int(seconds * 8000)] * 32767).astype(np.int16)


def _slim(x16, tmp_path, *flags):
    x16.astype("<i2").tofile(tmp_path / "in.raw")
    subprocess.run([SLIM, *flags, str(tmp_path / "in.raw"), str(tmp_path / "out.bit")], check=True)
    return np.fromfile(tmp_path / "out.bit", np.uint8).reshape(-1, 6)


def _pesq(x16, bits):
    import audio_race as ar
    import check_fx
    y = check_fx.run_dec(DEC, np.unpackbits(bits, axis=1), lr=True)
    return ar.score(x16 / 32768.0, y, ar.CODEC_DELAY)[0]


@need
@pytest.mark.parametrize("name", sorted(GOLDEN))
def test_slim_superframes_are_golden(name, tmp_path):
    b = _slim(_voice(name), tmp_path)
    assert len(b) == 150                                     # 6 s, the flush included
    assert hashlib.sha256(b.tobytes()).hexdigest() == GOLDEN[name]


@need
def test_slim_is_near_the_full_encoder(tmp_path):
    """PESQ-NB through the fixed-point sotto 1200 decoder: the two voices' mean within 0.3 of
    the full encoder's and neither more than 0.45 below (docs/sotto-slim.md: 0.08 below over
    35 voices; the female voice here, creaky over mains hum, is one of its hardest)."""
    import check_fx
    d = []
    for name in sorted(GOLDEN):
        x16 = _voice(name)
        full = np.packbits(check_fx.run_enc(FULL, x16, lr=True).astype(np.uint8), axis=1)
        slim = _slim(x16, tmp_path)
        assert len(slim) == len(full)
        d.append(_pesq(x16, slim) - _pesq(x16, full))
    assert min(d) > -0.45
    assert np.mean(d) > -0.3


@need
def test_slim_parts_swap_with_the_full_encoder(tmp_path):
    """The bench driver's -a full / -c full put the full encoder's analysis or coder in the
    slim one's place: each mix is a valid stream of the same length."""
    x16 = _voice("male_libri3436_15s", 3.0)
    n = len(_slim(x16, tmp_path))
    for flags in (("-a", "full"), ("-c", "full"), ("-a", "full", "-c", "full")):
        b = _slim(x16, tmp_path, *flags)
        assert abs(len(b) - n) <= 1
        assert _pesq(x16, b) > 2.0


@need
def test_slim_silence_and_short_input(tmp_path):
    """Silence codes as silence (energy 0 in every frame), and an input shorter than a
    superframe still gives one."""
    b = _slim(np.zeros(8000, np.int16), tmp_path)
    bits = np.unpackbits(b, axis=1)
    assert len(b) == 25
    assert not bits[:, 9:14].any()                           # ea
    assert len(_slim(np.zeros(160, np.int16), tmp_path)) == 1


# -DSLIM_SUBH=1 (the UV-5R Mini's Bluetooth headset build) and -DSLIM_RFFT=1 (the envelope's
# real-input FFT): their own superframes for the same 6 s of each voice. Off (the default, the
# K6's build) the bits are GOLDEN's.
GOLDEN_FLAGS = {
    ("-DSLIM_SUBH=1", "female_libri198_14s"):
        "548ee704f3bae0058662b7b4f1837b5d6095c7a10ed7922c2cda52288c64f220",
    ("-DSLIM_SUBH=1", "male_libri3436_15s"):
        "54ff2061f0b6dd621e11b357eb86579926611cd752892a6754d8f27c2da508bf",
    ("-DSLIM_RFFT=1", "female_libri198_14s"):
        "ff0e9652714b814824e8e8192227d055a9e81927aeae6aad7b684364d970b123",
    ("-DSLIM_RFFT=1", "male_libri3436_15s"):
        "d9ae3082420e82d13db7e8b790bd3b219ecb37b00464d581eeb158b6b86d7e05",
    ("-DSLIM_SUBH=1 -DSLIM_RFFT=1", "female_libri198_14s"):
        "a6c833f12088149aa6325f6ca289127d7476d512e55d8389a82ffe2dcf564538",
    ("-DSLIM_SUBH=1 -DSLIM_RFFT=1", "male_libri3436_15s"):
        "eb5caa5343141abd7bcb595845a17ea12e3acb5867415bb8d48cee380e798e08",
}


def _build_flags(tmp_path, flags="-DSLIM_SUBH=1"):
    """the bench driver built with these -D flags (c/Makefile builds only the default)"""
    import shutil
    cc = shutil.which("cc") or shutil.which("gcc")
    if not cc:
        pytest.skip("needs a C compiler")
    out = tmp_path / ("sotto_slim_enc" + flags.replace(" ", "").replace("-D", "_").replace("=1", ""))
    src = ["fixed/slim_enc.c", "fixed/sotto_fx_slim.c", "fixed/sotto_fx_enc.c", "fixed/sotto_fx_lr_enc.c",
           "fixed/fx_math.c", "fixed/fx_tables.c"]
    subprocess.run([cc, "-O2", "-std=c99", "-ffp-contract=off", "-I.", "-DSOTTO_V36", "-DSOTTO_PITCH_THIRD",
                    *flags.split(), "-o", str(out), *src, "-lm"], check=True, cwd=os.path.join(ROOT, "c"))
    return str(out)


def _headset_vowel(f0, seconds=2.0):
    """a low voice as a Bluetooth headset hands it on: a pulse train with 3 % vibrato through
    three formants (450, 1000, 2500 Hz), then high-passed (four poles at 300 Hz): its first
    harmonics are gone and the first formant rings at 4-5 times the pitch"""
    fs = 8000
    n = int(seconds * fs)
    t = np.arange(n) / fs
    ph = np.cumsum(f0 * (1 + 0.03 * np.sin(2 * np.pi * 3 * t)) / fs)
    x = np.zeros(n)
    x[np.nonzero(np.diff(np.floor(ph)))[0] + 1] = 1.0
    y = np.zeros(n)
    for fr, bw in ((450, 60), (1000, 90), (2500, 150)):
        r = np.exp(-np.pi * bw / fs)
        a1, a2 = -2 * r * np.cos(2 * np.pi * fr / fs), r * r
        y1 = y2 = 0.0
        for i in range(n):
            y0 = x[i] - a1 * y1 - a2 * y2
            y[i] += y0
            y2, y1 = y1, y0
    a = np.exp(-2 * np.pi * 300 / fs)
    for _ in range(4):
        z = np.zeros(n)
        p = q = 0.0
        for i in range(n):
            p = a * (p + y[i] - q)
            q = y[i]
            z[i] = p
        y = z
    return np.round(y / np.max(np.abs(y)) * 16000).astype(np.int16)


@need
@pytest.mark.parametrize("flags,name", sorted(GOLDEN_FLAGS))
def test_slim_flag_superframes_are_golden(flags, name, tmp_path):
    enc = _build_flags(tmp_path, flags)
    x16 = _voice(name)
    x16.astype("<i2").tofile(tmp_path / "in.raw")
    subprocess.run([enc, str(tmp_path / "in.raw"), str(tmp_path / "out.bit")], check=True)
    b = np.fromfile(tmp_path / "out.bit", np.uint8)
    assert len(b) == 150 * 6
    assert hashlib.sha256(b.tobytes()).hexdigest() == GOLDEN_FLAGS[flags, name]


@need
@pytest.mark.parametrize("flags", ["-DSLIM_SUBH=1", "-DSLIM_SUBH=1 -DSLIM_RFFT=1"])
@pytest.mark.parametrize("f0", [85, 90, 110])
def test_slim_subh_keeps_a_low_voice_through_a_headset(f0, flags, tmp_path):
    """The default build codes these at the first formant (450 Hz, 4-5 times the pitch);
    -DSLIM_SUBH=1 codes the pitch (docs/sotto-slim.md, "Bluetooth headsets")."""
    enc = _build_flags(tmp_path, flags)
    _headset_vowel(f0).astype("<i2").tofile(tmp_path / "in.raw")
    subprocess.run([enc, "-d", str(tmp_path / "f.txt"), str(tmp_path / "in.raw"), str(tmp_path / "out.bit")],
                   check=True)
    m = np.loadtxt(tmp_path / "f.txt", usecols=(0, 1))
    hz = 50 * 10 ** (m[m[:, 0] != 0][5:-5, 1] / 127)        # the 7-bit index: 127 log10(f0 / 50 Hz)
    assert len(hz) > 50
    assert np.mean(np.abs(hz / f0 - 1) < 0.2) > 0.9
