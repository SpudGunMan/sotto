# sotto versions

sotto's version numbers name the codec: the bitstream and, from v3.7 on, the encoder. A new
encoder version changes which frames the encoder picks, not what they mean, so every decoder of
the same bitstream plays it. `sotto_format()` names the bitstream a library speaks (for example
`sotto v3.8, shape 9-9-8-8`). Git tags mark releases.

| Version | Changes | Bitstream | Date |
|---|---|---|---|
| v3.5 | quick concealment (hold 40 ms, fade, silent after 80 ms), re-tuned postfilter for the trained codebook | v3.5 | 2026-10-31 |
| v3.6 | 9+9+8+8 shape codebook in 8-bit values, energy from the rate-K envelope | v3.6 (the 8 kHz frames used since) | 2026-10-31 |
| v3.7 | encoder: a pitch candidate at a third of the estimate | v3.6 | 2026-11-01, tag `v3.7` |
| v3.8 | 16 kHz: the 4-8 kHz hiss band, whisper / zh / sibilant rules and a speaker side channel over v3.7's frames (#12-#14); later, the peak-weighted shape pick (#188, #189, decoder unchanged) | v3.8 | 2026-11-02; pick 2026-11-19 |
| v3.9 | encoder: the fold, short sub-octave pitch runs lifted back up (#190) | v3.8 | 2026-11-19 |
| v3.10 | encoder: pitch tracker fixes from the Kokoro voices: a low-band ranking term, a time-domain half-pitch test with an odd-harmonic check, creak held at a word's end, the sub-octave check from the 1st harmonic (#194, #196) | v3.8 | 2026-11-21, tag `v3.10` |

The v3.7 to v3.10 encoder changes are in both the float (`c/sotto.c`, bit-exact with the
Python model) and the fixed-point (`c/fixed/sotto_fx_enc.c`) encoders. The pitch changes (v3.7,
v3.9, v3.10) are also in the 8 kHz v3.7 core that sotto 1200, 600 and 400 run on; the shape pick
is v3.8's alone. Each has a switch that builds the encoder before it, for example
`-DSOTTO_LOW_RANK=0` (v3.10), `-DSOTTO_FOLD=0` (v3.9) or `-DSOTTO_WPICK=0` (v3.8's pick); the
comments above them in `c/sotto.c` say what each one does. The write-ups are
[docs/pitch-errors.md](docs/pitch-errors.md) (v3.9, v3.10), [docs/envelope-vq.md](docs/envelope-vq.md)
(the pick), [docs/unvoiced-hiss.md](docs/unvoiced-hiss.md) (v3.8) and
[docs/encoder-v1.md](docs/encoder-v1.md) (v3.5 and before).

A parked branch for a per-speaker hiss ceiling also called itself v3.9. It never merged; v3.9 on
main is the fold.

## v3.10 (tag `v3.10`)

The tag is on main after the documentation below, not on the v3.10 encoder's own merge
(f941c40, 2026-11-21): nothing between them changes the default 2400 or full sotto 1200
encoders' bits, and the tag also carries what follows. With the default build, the 2400 and full
sotto 1200 frames are those of f941c40, and the golden outputs (`tests/golden/`) say so.

Since the `v3.7` tag, besides the codec versions above:

**The library**

- libsotto has no Codec 2 in it: sotto's own MIT sinusoidal core (`c/sotto_model.c`,
  `c/sotto_nlp.c`, from `docs/sinusoidal-core.md`) and kiss_fft (BSD-3), with the same frames
  and decoded samples as before (#206). Codec 2 is now only for the research tools and tests.
- The generated C tables are committed, so the build needs no Python (#20), `make check` passes
  again and guards golden outputs (#187).

**Low-rate modes and small encoders**

- sotto 1200, 48 bits per 40 ms (#50, `docs/sotto-1200.md`), its 4-8 kHz hiss band (#72, #85),
  a fixed-point encoder and the Cortex-M4 bench (#179), good = 2 decoding and low-delay builds
  (#181).
- sotto 600 and 400, 48 bits per 80 and 120 ms (#74, `docs/sotto-vlr.md`), with the hiss band
  (#80, #99, #123) and pitch line fixes (#109, #134, #138).
- The slim sotto 1200 encoder for the K6's Cortex-M0 (#191, #192, `docs/sotto-slim.md`), its
  joint peak-weighted A pick (#204, which changes the slim encoder's bits; `-DSLIM_JOINT=0`
  builds the first coder), a freestanding build (#205), and the `SLIM_SUBH` and `SLIM_RFFT`
  switches for headset input (#209, #210, off by default).
- Bit-exact speedups in the fixed-point encoder and sotto squish, a cheaper analysis for
  mid-sized cores with the slim coder (#211, #212, #213, off by default,
  `docs/sotto-squish.md`).
- Fixed point: the C55x port with measured cycles (#11, #18, #19, #21), the 16 kHz layer on the
  Cortex-M4 (#23), decoder table and state options (#175, #176, #178).

**Around the codec**

- Streamed and progressive delivery (#182-#185, `docs/sotto-progressive.md`).
- sotto-tts, text to sotto 1200 superframes (#193, #197, #198, `docs/sotto-tts.md`).
- A pitch-locked harmonic-phase voice watermark for FM (#199-#203, #207, #208, `watermark/`).
- Pages: the v3.8 listening page in WebAssembly with a mic encoder (#15, #16, #86, #100), the
  FARGAN study (#24), the FuSotto page (#186), the course moved to v3.7 (#177), links to every
  page (#202, #214).
- The Baofeng UV-K6 firmware moved to [baitisj/blowfang](https://github.com/baitisj/blowfang)
  (#174).

## v3.7 (tag `v3.7`, 2026-11-01)

The first tag: the v3.7 encoder on the v3.6 bitstream, the C port and the course.
