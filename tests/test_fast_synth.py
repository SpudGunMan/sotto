"""Tests for the SNT1-inspired fast synthesizer stages in c/fixed/sotto_fx_dec.c
(docs/snt1-synth.md):
  - Clean -Wall -Wextra -Werror -DFX_CHECK builds for every stage and target macro
  - Bit-exact cross-target parity across x86, Cortex-M0 (FX_NARROW_MUL),
    K6 arena (FX_NARROW_MUL + FX_SYNTH_STATE), and Cortex-M4 (FX_ARM_DSP)
  - Stage 2 (FX_FFT_MP) numeric phase parity (< 0.02 rad max error vs dense min_phase)
  - Bit-identical fx_dec_info_t handoff for the v3.8 / K6 hiss layer
  - Packet-loss concealment (good = 0 bursts of 1..6 frames) and pitch-glide chirp stability
  - Delay-aligned PESQ, RMS parity, and crest-factor reduction gates on ve9qrp_10s.raw

SPDX-License-Identifier: MIT"""
import os
import subprocess
import sys

import numpy as np
import pytest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
C_DIR = os.path.join(ROOT, "c")
FX_DIR = os.path.join(C_DIR, "fixed")
VE9QRP = os.path.join(ROOT, "codec", "codec2", "raw", "ve9qrp_10s.raw")
GOLDEN_1200 = os.path.join(ROOT, "tests", "golden", "female_libri198_14s__plain1200.bit")
GOLDEN_2400 = os.path.join(ROOT, "tests", "golden", "female_libri198_14s__plain2400.bit")

DEC_SRCS = [
    os.path.join(C_DIR, "sotto_dec.c"),
    os.path.join(FX_DIR, "sotto_fx_dec.c"),
    os.path.join(FX_DIR, "sotto_fx_lr.c"),
    os.path.join(FX_DIR, "fx_math.c"),
    os.path.join(FX_DIR, "fx_tables.c"),
]

K6_SRCS = [
    os.path.join(C_DIR, "sotto_dec.c"),
    os.path.join(FX_DIR, "sotto_fx_hiss.c"),
    os.path.join(FX_DIR, "sotto_fx_dec.c"),
    os.path.join(FX_DIR, "sotto_fx_enc.c"),
    os.path.join(FX_DIR, "sotto_fx_lr.c"),
    os.path.join(FX_DIR, "sotto_fx_lr_enc.c"),
    os.path.join(FX_DIR, "sotto_fx_vlr.c"),
    os.path.join(C_DIR, "sotto_vlr_tables.c"),
    os.path.join(FX_DIR, "fx_math.c"),
    os.path.join(FX_DIR, "fx_tables.c"),
]


def _compile_dec(out_path, extra_flags, srcs=DEC_SRCS):
    cmd = [
        "cc", "-O2", "-std=c99", "-ffp-contract=off",
        "-Wall", "-Wextra", "-Werror", "-Wno-unused-parameter",
        "-DSOTTO_V36", "-DSOTTO_PITCH_THIRD", "-DFX_CHECK",
        f"-I{C_DIR}",
        *extra_flags,
        "-o", str(out_path),
        *srcs,
    ]
    r = subprocess.run(cmd, capture_output=True, text=True)
    assert r.returncode == 0, f"compile failed ({extra_flags}):\n{r.stderr}"
    return str(out_path)


def _decode(exe, bit_path, out_path, flags=(), good_path=None):
    cmd = [exe, *flags, str(bit_path), str(out_path)]
    if good_path is not None:
        cmd.append(str(good_path))
    r = subprocess.run(cmd, capture_output=True, text=True)
    assert r.returncode == 0, f"decode failed ({cmd}):\n{r.stderr}"
    return np.fromfile(out_path, dtype="<i2")


@pytest.fixture(scope="module")
def built_decoders(tmp_path_factory):
    d = tmp_path_factory.mktemp("fast_synth")
    return {
        "base": _compile_dec(d / "dec_base", []),
        "s1": _compile_dec(d / "dec_s1", ["-DFX_SKIP_UNV_MP"]),
        "s2": _compile_dec(d / "dec_s2", ["-DFX_FFT_MP"]),
        "s3": _compile_dec(d / "dec_s3", ["-DFX_GLOTTAL_DISP"]),
        "s4": _compile_dec(d / "dec_s4", ["-DFX_WAVETABLE"]),
        "s5": _compile_dec(d / "dec_s5", ["-DFX_IFFT_NOISE"]),
        "fast": _compile_dec(d / "dec_fast", ["-DFX_FAST_SYNTH"]),
        "fast_g": _compile_dec(d / "dec_fast_g", ["-DFX_FAST_SYNTH", "-DFX_GLOTTAL_DISP"]),
        "fast_m0": _compile_dec(d / "dec_fast_m0", ["-DFX_FAST_SYNTH", "-DFX_NARROW_MUL"]),
        "fast_k6": _compile_dec(d / "dec_fast_k6", ["-DFX_FAST_SYNTH", "-DFX_NARROW_MUL", "-DFX_SYNTH_STATE"]),
        "fast_m4": _compile_dec(d / "dec_fast_m4", ["-DFX_FAST_SYNTH", "-DFX_ARM_DSP"]),
        "k6_hiss": _compile_dec(
            d / "dec_k6_hiss",
            ["-DSOTTO_V38", "-DFX_NARROW_MUL", "-DFX_HISS_LIGHT", "-DFX_HISS_FB",
             "-DFX_SYNTH_STATE", "-DFX_FAST_SYNTH"],
            srcs=K6_SRCS,
        ),
        "dir": d,
    }


def test_all_stages_run_with_fx_check(built_decoders, tmp_path):
    """Every individual stage and full FX_FAST_SYNTH decodes 2400 & 1200 with zero FX_CHECK aborts."""
    for name in (
        "base",
        "s1",
        "s2",
        "s3",
        "s4",
        "s5",
        "fast",
        "fast_g",
    ):
        y24 = _decode(built_decoders[name], GOLDEN_2400, tmp_path / f"{name}_24.raw")
        y12 = _decode(built_decoders[name], GOLDEN_1200, tmp_path / f"{name}_12.raw", flags=("-1200",))
        assert len(y24) >= 40000 and len(y12) >= 40000
        assert np.max(np.abs(y24)) > 1000 and np.max(np.abs(y12)) > 1000
    # v3.8 K6 16 kHz hiss build
    y16 = _decode(built_decoders["k6_hiss"], GOLDEN_1200, tmp_path / "k6_16.raw", flags=("-16", "-1200"))
    assert len(y16) >= 80000 and np.max(np.abs(y16)) > 1000


def test_cross_target_bit_exact_parity(built_decoders, tmp_path):
    """FX_FAST_SYNTH is bit-exact across x86, M0 (FX_NARROW_MUL), K6 (FX_SYNTH_STATE), and M4 (FX_ARM_DSP)."""
    # Including packet-loss runs of 1..6 frames
    n_sf = os.path.getsize(GOLDEN_1200) // 6
    good = np.ones(n_sf, dtype=np.uint8)
    for start, run in ((10, 1), (30, 2), (60, 4), (100, 6)):
        if start + run < n_sf:
            good[start:start + run] = 0
    gpath = tmp_path / "good.u8"
    good.tofile(gpath)

    for mode, bit_path, flags, gp in (
        ("2400", GOLDEN_2400, (), None),
        ("1200", GOLDEN_1200, ("-1200",), None),
        ("1200_loss", GOLDEN_1200, ("-1200",), gpath),
    ):
        ref = _decode(built_decoders["fast"], bit_path, tmp_path / f"ref_{mode}.raw", flags=flags, good_path=gp)
        for target in ("fast_m0", "fast_k6", "fast_m4"):
            got = _decode(built_decoders[target], bit_path, tmp_path / f"{target}_{mode}.raw", flags=flags, good_path=gp)
            assert np.array_equal(ref, got), f"{target} differed from x86 on {mode}"


def test_fft_min_phase_numeric_parity(tmp_path):
    """Stage 2 (FX_FFT_MP) matches dense min_phase() within 0.02 rad across real decoded speech."""
    harness = tmp_path / "mp_check.c"
    harness.write_text(r'''
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>
#define min_phase min_phase_dense
#define synth synth_dense_unused
#define synth_pair synth_pair_dense_unused
#define decode_frame decode_frame_dense_unused
#define sotto_decode sotto_decode_dense_unused
#define sotto_dec_frame sotto_dec_frame_dense_unused
#define sotto_dec_flush sotto_dec_flush_dense_unused
#define sotto_dec_create sotto_dec_create_dense_unused
#define sotto_dec_destroy sotto_dec_destroy_dense_unused
#define sotto_dec_info sotto_dec_info_dense_unused
#define sotto_fx_dec_bytes sotto_fx_dec_bytes_dense_unused
#include "fixed/sotto_fx_dec.c"
#undef min_phase
#undef synth
#undef synth_pair
#undef decode_frame
#undef sotto_decode
#undef sotto_dec_frame
#undef sotto_dec_flush
#undef sotto_dec_create
#undef sotto_dec_destroy
#undef sotto_dec_info
#undef sotto_fx_dec_bytes

/* Strided 128-pt real FFT min_phase (same code as FX_FFT_MP) */
static void rfft_split_512_t(int32_t *re, int32_t *im, int n2, int step) {
  int k;
  int32_t z0r = re[0], z0i = im[0];
  for (k = 1; k < n2 - k; k++) {
    int j = n2 - k;
    int idx = k * step;
    int16_t c = fx_cos512[idx], s = fx_cos512[(idx + 384) & 511];
    int32_t ar = re[k] + re[j], ai = im[k] - im[j];
    int32_t br = re[k] - re[j], bi = im[k] + im[j];
    int32_t wr = fx_q15_mac2(bi, c, -br, s), wi = fx_q15_mac2(-br, c, -bi, s);
    re[k] = (ar + wr + 2) >> 2, im[k] = (ai + wi + 2) >> 2;
    re[j] = (ar - wr + 2) >> 2, im[j] = (wi - ai + 2) >> 2;
  }
  if (k == n2 - k) re[k] = (re[k] + 1) >> 1, im[k] = (1 - im[k]) >> 1;
  re[0] = (z0r + z0i + 1) >> 1, im[0] = 0;
  re[n2] = (z0r - z0i + 1) >> 1, im[n2] = 0;
}
static void irfft_pre_512_t(int32_t *re, int32_t *im, int n2, int step) {
  int k;
  {
    int32_t gr = re[0] + re[n2], gi = im[0] - im[n2], er = re[0] - re[n2], ei = im[0] + im[n2];
    re[0] = (gr - ei + 1) >> 1, im[0] = (gi + er + 1) >> 1;
  }
  for (k = 1; k < n2 - k; k++) {
    int j = n2 - k;
    int idx = k * step;
    int16_t c = fx_cos512[idx], s = fx_cos512[(idx + 384) & 511];
    int32_t gr = re[k] + re[j], gi = im[k] - im[j];
    int32_t er = re[k] - re[j], ei = im[k] + im[j];
    int32_t hr = fx_q15_mac2(er, c, ei, s), hi = fx_q15_mac2(ei, c, -er, s);
    re[k] = (gr - hi + 1) >> 1, im[k] = (gi + hr + 1) >> 1;
    re[j] = (gr + hi + 1) >> 1, im[j] = (hr - gi + 1) >> 1;
  }
}
static void min_phase_fft_t(const int32_t *A, int L, uint32_t wo, uint32_t *ph) {
  int32_t re[128], im[65];
  int i, n, k = 0;
  uint32_t rw = (uint32_t)fx_udiv_shl(1, 56, wo, NULL);
  int32_t g0 = 0;
  for (i = 0; i < NBIN; i++) {
    int32_t u = (int32_t)(((fx_uacc)i * rw) >> 15);
    while (((int32_t)(k + 2) << 16) < u && k < L - 3) k++;
    int32_t y1 = A[k + 1], y2 = A[k + 2], y3 = A[k + 3];
    int32_t t = u - ((int32_t)(k + 2) << 16);
    int32_t tt = (int32_t)(fx_mul32(t, t) >> 16);
    int32_t g = y2 + (int32_t)(fx_mul32(t, y3 - y1) >> 17) + (int32_t)(fx_mul32(tt, y3 - 2 * y2 + y1) >> 17);
    if (i == 0) g0 = g;
    g -= g0;
    if (g > 32767) g = 32767; else if (g < -32768) g = -32768;
    re[i] = g << 7;
    im[i] = 0;
  }
  irfft_pre_512_t(re, im, 64, 4);
  fx_fft(re, im, 64);
  fx_rfft_unpack(re, im, 64);
  re[0] = 0;
  for (n = 1; n < 64; n++) re[n] <<= 2;
  for (n = 64; n < 128; n++) re[n] = 0;
  fx_rfft_pack(re, im, 64);
  fx_fft(re, im, 64);
  rfft_split_512_t(re, im, 64, 4);
  ph[0] = ph[64] = 0;
  for (i = 1; i < 64; i++) ph[i] = (uint32_t)im[i] * 153710u;
}

int main(int argc, char **argv) {
  FILE *fp = fopen(argv[1], "rb");
  if (!fp) return 2;
  struct sotto_dec *d = sotto_dec_create_dense_unused();
  unsigned char b[6];
  double max_err = 0.0;
  int frames = 0;
  while (fread(b, 1, 6, fp) == 6) {
    fx_fparams_t p;
    dframe_t f;
    bits_to_params(b, &p);
    unpack(d, &p, &f);
    if (!f.v[0]) continue;
    int32_t A[MAXL + 1] = {0};
    int L = (int)(0x80000000u / f.wo);
    if (L > MAXL) L = MAXL;
    for (int h = 1; h <= L; h++) A[h] = env_at(f.rk, (int32_t)(((fx_uacc)h * f.wo * 125) >> 22));
    int32_t gain = f.en - fx_db_power_sum(A + 1, L);
    for (int h = 1; h <= L; h++) A[h] += gain;
    uint32_t ph1[NBIN], ph2[NBIN];
    min_phase_dense(A, L, f.wo, ph1);
    min_phase_fft_t(A, L, f.wo, ph2);
    for (int i = 0; i < NBIN; i++) {
      int32_t diff = (int32_t)(ph1[i] - ph2[i]);
      double rad = fabs((double)diff * (2.0 * 3.141592653589793 / 4294967296.0));
      if (rad > max_err) max_err = rad;
    }
    frames++;
  }
  fclose(fp);
  sotto_dec_destroy_dense_unused(d);
  printf("frames=%d max_err_rad=%.6f\n", frames, max_err);
  return (frames > 50 && max_err < 0.02) ? 0 : 1;
}
''')
    exe = tmp_path / "mp_check"
    cmd = [
        "cc", "-O2", "-std=c99", "-DSOTTO_V36", "-DSOTTO_PITCH_THIRD", "-DFX_CHECK",
        f"-I{C_DIR}", "-o", str(exe), str(harness),
        os.path.join(FX_DIR, "fx_math.c"), os.path.join(FX_DIR, "fx_tables.c"), "-lm",
    ]
    r = subprocess.run(cmd, capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    r = subprocess.run([str(exe), GOLDEN_2400], capture_output=True, text=True)
    assert r.returncode == 0, r.stdout + r.stderr


def test_hiss_info_metadata_bit_exact(tmp_path):
    """fx_dec_info_t (env, cls, run, b2) handed to sotto_fx_hiss.c is bit-identical under FX_FAST_SYNTH."""
    prog = tmp_path / "dump_info.c"
    prog.write_text(r'''
#include <stdio.h>
#include "sotto.h"
#include "fixed/fx_internal.h"
int main(int argc, char **argv) {
  FILE *fi = fopen(argv[1], "rb"), *fo = fopen(argv[2], "wb");
  struct sotto_dec *d = sotto_dec_create();
  unsigned char b[6];
  short sp[160];
  while (fread(b, 1, 6, fi) == 6) {
    sotto_decode(d, b, 1, sp);
    fwrite(sotto_dec_info(d), sizeof(fx_dec_info_t), 1, fo);
  }
  sotto_dec_destroy(d);
  fclose(fi); fclose(fo);
  return 0;
}
''')
    common = [
        "cc", "-O2", "-std=c99", "-DSOTTO_V36", "-DSOTTO_PITCH_THIRD", "-DFX_CHECK", f"-I{C_DIR}",
        str(prog), os.path.join(FX_DIR, "sotto_fx_dec.c"), os.path.join(FX_DIR, "fx_math.c"),
        os.path.join(FX_DIR, "fx_tables.c"),
    ]
    b_exe, f_exe = tmp_path / "info_base", tmp_path / "info_fast"
    assert subprocess.run([*common, "-o", str(b_exe)], capture_output=True).returncode == 0
    assert subprocess.run([*common, "-DFX_FAST_SYNTH", "-o", str(f_exe)], capture_output=True).returncode == 0
    b_out, f_out = tmp_path / "info_base.bin", tmp_path / "info_fast.bin"
    assert subprocess.run([str(b_exe), GOLDEN_2400, str(b_out)]).returncode == 0
    assert subprocess.run([str(f_exe), GOLDEN_2400, str(f_out)]).returncode == 0
    assert b_out.read_bytes() == f_out.read_bytes()


def test_concealment_decay_and_quality_gates(built_decoders, tmp_path):
    """Lost-frame bursts decay smoothly to near silence, and FX_FAST_SYNTH preserves RMS & reduces crest."""
    # 1. Packet-loss decay check on GOLDEN_1200 (6 lost superframes in a row at sf 25..31)
    n_sf = os.path.getsize(GOLDEN_1200) // 6
    good = np.ones(n_sf, dtype=np.uint8)
    good[25:32] = 0
    gpath = tmp_path / "loss.u8"
    good.tofile(gpath)
    y_loss = _decode(built_decoders["fast"], GOLDEN_1200, tmp_path / "loss.raw", flags=("-1200",), good_path=gpath)
    # After 4 lost 20 ms frames (2 superframes), concealment gain drops to -80 dB -> tail of burst is near-silent
    burst_tail = y_loss[(29 * 320):(31 * 320)]
    assert np.sqrt(np.mean(burst_tail.astype(float) ** 2)) < 50.0

    # 2. RMS parity and p99.5 crest factor check on GOLDEN_2400 & GOLDEN_1200
    for mode, bit_path, flags in (("2400", GOLDEN_2400, ()), ("1200", GOLDEN_1200, ("-1200",))):
        yb = _decode(built_decoders["base"], bit_path, tmp_path / f"q_base_{mode}.raw", flags=flags).astype(float)
        yf = _decode(built_decoders["fast"], bit_path, tmp_path / f"q_fast_{mode}.raw", flags=flags).astype(float)
        rms_b = 20.0 * np.log10(np.sqrt(np.mean(yb ** 2)) + 1e-12)
        rms_f = 20.0 * np.log10(np.sqrt(np.mean(yf ** 2)) + 1e-12)
        p995_b = 20.0 * np.log10(np.percentile(np.abs(yb), 99.5) + 1e-12) - rms_b
        p995_f = 20.0 * np.log10(np.percentile(np.abs(yf), 99.5) + 1e-12) - rms_f
        assert abs(rms_f - rms_b) < 0.6, f"{mode}: RMS delta {rms_f - rms_b:.2f} dB"
        assert p995_f <= p995_b + 0.2, f"{mode}: p99.5 crest grew {p995_b:.2f} -> {p995_f:.2f} dB"

    # 3. Delay-aligned PESQ & pitch-glide chirp stability if sotto_enc_fx is built
    enc = os.path.join(FX_DIR, "sotto_enc_fx")
    if os.path.exists(enc) and os.path.exists(VE9QRP):
        # Synthetic 1 s voiced harmonic chirp (f0 sweeping 90 -> 260 Hz)
        t = np.arange(8000, dtype=float) / 8000.0
        f_inst = 90.0 + 170.0 * t
        ph = 2.0 * np.pi * np.cumsum(f_inst) / 8000.0
        chirp = sum((0.6 ** (k - 1)) * np.sin(k * ph) for k in range(1, 10))
        chirp = np.clip(np.rint(chirp / np.max(np.abs(chirp)) * 18000.0), -32767, 32767).astype("<i2")
        c_raw, c_bit = tmp_path / "chirp.raw", tmp_path / "chirp.bit"
        chirp.tofile(c_raw)
        assert subprocess.run([enc, str(c_raw), str(c_bit)]).returncode == 0
        cb = _decode(built_decoders["base"], c_bit, tmp_path / "chirp_base.raw").astype(float)
        cf = _decode(built_decoders["fast"], c_bit, tmp_path / "chirp_fast.raw").astype(float)
        assert np.all(np.isfinite(cf))
        rms_cb = 20.0 * np.log10(np.sqrt(np.mean(cb[800:-800] ** 2)) + 1e-12)
        rms_cf = 20.0 * np.log10(np.sqrt(np.mean(cf[800:-800] ** 2)) + 1e-12)
        assert abs(rms_cf - rms_cb) < 1.0, f"chirp RMS delta {rms_cf - rms_cb:.2f} dB"

        try:
            sys.path.insert(0, os.path.join(ROOT, "sim"))
            import audio_race as ar
        except ImportError:
            return
        b24 = tmp_path / "ve9qrp.bit"
        assert subprocess.run([enc, VE9QRP, str(b24)]).returncode == 0
        ref = np.fromfile(VE9QRP, dtype="<i2").astype(float) / 32768.0
        yb = _decode(built_decoders["base"], b24, tmp_path / "v_base.raw").astype(float) / 32768.0
        yf = _decode(built_decoders["fast"], b24, tmp_path / "v_fast.raw").astype(float) / 32768.0
        pb = ar.score(ref, yb, ar.CODEC_DELAY)[0]
        pf = ar.score(ref, yf, ar.CODEC_DELAY)[0]
        assert pf > pb - 0.12, f"FX_FAST_SYNTH PESQ {pf:.3f} dropped too far below baseline {pb:.3f}"
