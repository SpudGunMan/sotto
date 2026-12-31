# sotto squish: the full analysis on a mid-sized core

*2026-12-09/10, written up 2026-12-24. Build switches in `c/fixed/sotto_fx_enc.c`
(`SOTTO_SQUISH`, `SQUISH_WAKE`, `SOTTO_SHAPE_SEARCH`, `FX_WIDE_MUL`), PRs #211, #212 and #213.
Used by blowfang's UV-5R Mini: `radios/uv5rmini/system/enc.c` in its system image (image 9 on),
the timing module `radios/uv5rmini/mod/hsfull.c`, the SOTTO app `mod/hsduplex.c`.*

"sotto squish" is a sotto 1200 encoder for cores that are too small for the full fixed-point
encoder but much bigger than the K6's Cortex-M0. It is the full encoder's 10 ms analysis (the
v3.10 pitch tracker, voicing and envelope), made about a fifth cheaper with `-DSOTTO_SQUISH`,
feeding the slim encoder's coder ([sotto-slim.md](sotto-slim.md)). It writes ordinary sotto
1200 superframes ([sotto-1200.md](sotto-1200.md)); the decoder is untouched.

## Why it exists

The UV-5R Mini codes a Bluetooth headset's microphone into sotto 1200. Its JieLi AC695N
(pi32v2, up to 120 MHz) runs the slim encoder at about a quarter of real time, but the slim
encoder's time-domain pitch tracker does badly through a headset: a headset passes little below
300 Hz, and the slim tracker then codes low male voices at three to five times their pitch.
`SLIM_SUBH` ([sotto-slim.md](sotto-slim.md), "Bluetooth headsets") fixes much of that. The full
analysis does better, but the plain full 1200 encoder ran at 194 % of real time on the Mini at
120 MHz. The work below brought the full analysis down to 75 % of real time there, with the slim
coder in place of the full one. Listening to six encodings of his own voice through the headset,
Jeff found that slim "definitely sounds worse" and that squish "sounds really good", and chose
squish for the Mini's system image 9.

## What changed in the fixed-point encoder

Two kinds of change, all in `c/fixed/sotto_fx_enc.c`.

**Bit-exact speedups, on in every build** (318 test encodes, sotto 1200 and 2400, the same bits
before and after each one):

- The NCCF sums take frame t's 320 samples out of the ring once, the two energies come from
  running sums of squares, and a whole-sample period runs one lag instead of the same lag twice
  (NCCF 68 M to 14 M x86 instructions on the 4 s headset test talker).
- `nccf_q15` skips its division and square root when the answer is at most 0.5, since its only
  caller adds no cost then.
- The NLP's 512-point DFT of 64 samples makes bins k and 128 - k from one pass (66 passes
  instead of 115). `refine()` skips candidates that cannot reach 70 Hz, whose answer is dropped
  anyway, and its second stage reuses the first stage's sums.
- `spectrum_keep` makes the 16-bit copy, the level codes and the largest power in one pass.
- On 32-bit cores the rate-K harmonic positions take one 64-bit division instead of 10 to 20
  library divisions, the voicing decision skips the SNR test's harmonic fits when the band
  ratio tests already settle it, and the FFT's first stages (twiddles 1 and -j) use no
  multiplies. The C55x keeps its own code for these.
- `analyse_10ms` runs its spectrum and pitch work in `analyse_front` (kept out of line) and
  takes the frame decision after that returns, so the two big stack frames (about 3 KB and
  4 KB on a small core) never nest. Nested, they peaked at about 7.6 KB, more than a Mini
  module's 8 KB stack could spare.

The full analysis went from 220.6 M to 185.5 M x86 instructions on the test talker, and to
158.5 M with `FX_WIDE_MUL`. The encoder timings in [c-port.md](c-port.md) were measured before
these changes.

**Build switches, off by default** (with the defaults the bits are those of the v3.10 encoder):

| Switch | What it does | Bits |
|---|---|---|
| `-DSOTTO_SQUISH=1` | the NLP pitch search every other 10 ms block; the other block keeps the last pitch bin (the NLP filter still runs every block) | change |
| `-DSOTTO_SQUISH=2` | frames t - 1 and t + 1 give the tracker their own estimate only, not twice and half of it | change |
| `-DSOTTO_SQUISH=4` | with 1: a skipped block searches anyway when its level rises by `SQUISH_WAKE` (default 2) steps of 3 dB over the last block, an onset | change |
| `-DSOTTO_SHAPE_SEARCH=0` | leaves the 2400 shape search and its codebook energies out of the build, for a build whose own coder quantizes the shapes (sotto 1200, the slim coder): 6.5 KB less code on the Mini | same for sotto 1200 |
| `-DFX_WIDE_MUL` | for cores with a one-instruction 32 x 32 -> 64 product (the Mini's pi32v2, the Cortex-M4): wide products taken directly, the NLP filter sums its taps once | same |

The bits are a mask, so `SOTTO_SQUISH=3` is the first two together. "Squish" on the Mini is
`SOTTO_SQUISH=3 SOTTO_SHAPE_SEARCH=0 FX_WIDE_MUL` with the slim coder. On the test talker the
analysis is 157.7 M instructions without squish, 139.7 M with 1, 140.2 M with 2 and 123.3 M
with 3 (22 % less). Bit 4 adds about 0.7 % (2.1 % with `SQUISH_WAKE=1`).

## What it costs in quality

PESQ-NB through the fixed-point sotto 1200 decoder, with the slim encoder's evaluation (the
same voices and scoring as the table in [sotto-slim.md](sotto-slim.md)), measured 2026-12-24 on
main 99432b9. Set A is 16 held-out voices, set B 19 more, all clean. "Headset band" is set A
through a 300-3400 Hz band-pass (4th-order Butterworth, causal), scored against the band-passed
input; it is a little harsher than the band-pass and CVSD path in sotto-slim.md, so compare
rows within this table.

| Encoder | Set A | Set B | 35 voices | Headset band |
|---|---:|---:|---:|---:|
| Full fixed-point encoder (v3.10) | 2.626 | 2.907 | 2.775 | 2.577 |
| Full analysis, slim coder | 2.578 | 2.882 | 2.739 | 2.546 |
| **Squish (`SOTTO_SQUISH=3`), slim coder** | **2.569** | **2.880** | **2.734** | **2.544** |
| Squish 7 (with the onset wake), slim coder | 2.564 | 2.894 | 2.739 | 2.550 |
| Slim encoder | 2.558 | 2.852 | 2.714 | 2.340 |
| Slim encoder with `SLIM_SUBH` | | | | 2.463 |

Squish costs the full analysis about 0.005 PESQ, and on headset-band speech it is 0.20 above
the slim encoder and 0.08 above the slim encoder with `SLIM_SUBH`.

Pitch against pYIN on the clean originals, share of voiced frames more than 20 % off (the full
analysis, `slim_enc -a full`): low male voices through the headset band 1.2 % without squish,
1.9 % with `SOTTO_SQUISH=3`, 1.7 % with 7; set A clean 1.7 % and 1.8 %; set A through the
headset band 2.3 %, 2.2 % and 2.1 %. Octave-high frames on set A through the headset band fell
from 1.2 % to 0.8 % with 3. For scale, the slim encoder is 6.1 % off by 20 % through the
headset band and 3.5 % with `SLIM_SUBH`.

## On the UV-5R Mini

Measured on the radio (blowfang, the 4 s headset test talker through the Mini's CVSD path, its
superframes bit for bit those of the PC build):

| Build | Code | State | Time per 10 ms block at 120 MHz | Real time at 120 MHz (with CVSD) | Worst superframe |
|---|---:|---:|---:|---:|---:|
| Plain full sotto 1200 encoder, before the speedups | 62,352 B | 26,504 B | 18.1 ms | 194 % | |
| Plain full sotto 1200 encoder, after them | | | 12.4 ms | 138 % | |
| Full analysis, slim coder (RAM module) | 59,096 B | 27,572 B | 8.4 ms | 98 % | 137 % |
| Squish (RAM module) | 59,248 B | 27,572 B | 6.5 ms | 78 % | 117 % |
| Squish in system image 9, hot functions in RAM | | | 6.25 ms | 75 % | 111 % |

At 96 MHz squish is at 94-98 % of real time with superframes up to 146 %, so the Mini codes at
120 MHz. Because single superframes run over real time, the input queue needs about 10 ms
beyond a superframe. The slim coder is about 0.7 ms of each block.

**Compiler faults.** The Mini's compiler (pi32v2-llvm 23.1.6-2) gets two things wrong that the
radio proved: a 64-bit pair shift placed between an add and its add-with-carry, and a 64-bit
value spilled to a stack pair whose high word is never written. So `fold_step`, `fx_nlp_dft`,
`nlp_dft_pair` and `fx_fft_bfly1` stay out of line (`noinline`), and an unrolled
`nccf_q15` / `fx_hfit_err` was reverted (7a8cd23). Keep these when editing the encoder, and
check a Mini build with blowfang's `pi32_lint`, which every Mini build runs; a PC run cannot see
these faults.

The K6 can't run squish: its module block is 16,688 bytes, squish needs 27.6 KB of state alone,
and the Cortex-M0 has no wide multiply.

## Using it

On a PC, squish is the slim encoder's bench driver with the full analysis (`-a full`), built with
the switches. `make` doesn't see a change in `SLIMFLAGS`, so remove the binary first:

```
rm -f c/fixed/sotto_slim_enc
make -C c fixed/sotto_slim_enc SLIMFLAGS="-DSOTTO_SQUISH=3 -DFX_WIDE_MUL -DSOTTO_SHAPE_SEARCH=0"
c/fixed/sotto_slim_enc -a full IN.raw OUT.bit     # 8 kHz 16-bit in, 6-byte superframes out
c/fixed/sotto_dec_fx -1200 OUT.bit OUT.raw
```

`FX_WIDE_MUL` and `SOTTO_SHAPE_SEARCH=0` don't change these bits. On a radio, blowfang's
`radios/uv5rmini/mod/hsfull_core.h` (with `HF_SLIMC=1`) shows the chain: the full analysis's
20 ms frames go to the slim coder, and `system/enc.c` wraps it as `enc_open` / `enc_block` /
`enc_pop` with the state in the caller's memory. Its host test pins the test talker's hash.
