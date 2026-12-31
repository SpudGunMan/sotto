# sotto 1200 slim encoder: a transmitter for the UV-K6

*2026-11-19; coder updated 2026-11-28 (joint, peak-weighted A pick); headset pitch check and
real-input FFT 2026-12-08/09. For the full encoder's analysis with this coder on a bigger core,
see [sotto-squish.md](sotto-squish.md). `c/fixed/sotto_fx_slim.c` (API `c/fixed/sotto_slim.h`), bench driver
`c/fixed/slim_enc.c` (`make -C c fixed/sotto_slim_enc`), Cortex-M0 bench
`tools/cm0_slim_build.sh` and `c/fixed/cm0/run_slim.py`, tests `tests/test_slim.py`.*

The K6 plays sotto 1200 but could not make it: the fixed-point encoder needs seven times the
radio's processor and twice its whole RAM. This is a second encoder for the same bitstream. It
writes ordinary sotto 1200 superframes ([sotto-1200.md](sotto-1200.md)), the decoder is
untouched, and it trades a little quality for a very large cut in work.

## The budget

The K6's MCU is a 96 MHz Cortex-M0 with no 64-bit multiply, no divide and no count-leading-zeros
instruction. A module gets a 15,408-byte block of RAM for its code, tables and working memory,
and the shape codebook (30,720 bytes) sits in SPI flash at about 34 µs a vector read.

Measured on the Cortex-M0 cycle bench (`c/fixed/cm0/run.py`'s timing model, clang 18):

| | Full encoder (`sotto_fx_enc.c` + `sotto_fx_lr_enc.c`) | Slim encoder |
|---|---:|---:|
| Clock for real time, mean / worst superframe | 708 / 759 MHz (flash, `-O2`) | **30 / 32 MHz** (code in RAM, `-Oz`) |
| | | 23 / 25 MHz (RAM, `-O2`); 42 / 45 MHz (flash, `-Oz`) |
| State | 26,504 B | **3,336 B** |
| Stack | 7,544 B | **884 B** (`-Oz`) |
| Bench image, the 30,720 B codebook included | 109,233 B (`-O2`) | **42,164 B** (`-Oz`), 54,452 B (`-O2`) |
| of which code and tables without the codebook | | **11,444 B** (`-Oz`) |
| Codebook vectors read per superframe | every one, for up to 8 paths (in memory) | **about 210** (7 ms of SPI reads) |

The 2026-11-28 coder (below) added 3 MHz, 188 B of state, 160 B of stack, 700 B of code and
about 60 codebook reads to the first version's 27 / 29 MHz, 3,148 B, 724 B, 10,744 B and 150
reads (`-DSLIM_JOINT=0` builds that version, same bits).

Where the full encoder's 708 MHz goes: 360 in the 64-bit multiply helper (the M0 has none), 138
in the 8-path codebook search, 77 in the 10 ms analysis, the rest in harmonic fits, divisions
and FFTs. The slim encoder's 27 MHz: 11.5 pitch search, 6.9 envelope (FFT included), 3.1
codebook, 2.6 division helper, 1.6 moving its history.

On the radio that is about 28 % of the processor for the encoder and 13 % for the SPI reads.

## What it does differently

**Pitch and voicing in the time domain.** The full encoder fits harmonics to a 512-point
spectrum every 10 ms for ten pitch candidates. The slim one low-passes and decimates the input
to 4 kHz, takes a normalised cross-correlation over lags 8 to 80 (500 to 50 Hz) every 10 ms on
a 30 ms window, keeps up to four peaks, and runs a small Viterbi over them with 20 ms of
look-ahead. The same Viterbi makes the voicing call: one more state, "unvoiced", whose cost
rises with the best correlation and falls when the energy sits above 1 kHz. Three additions
came from watching it fail:

- a one-pole high-pass on the pitch path and a mild preference for shorter lags, against
  octave-low picks;
- the talker's usual pitch, learned from strongly voiced frames, as a weak prior;
- a hum test: when a window's first difference holds under 1/16 of its energy, nearly all of
  it is below 200 Hz and there is no voice to track. Without it, mains hum in a recording's
  pauses is coded as a steady 60 Hz voice.

**The envelope once per 20 ms.** One 256-point Hann window and a 16-bit 256-point FFT per
frame, the power summed in a band around each harmonic, interpolated to the 20 rate-K
frequencies, then the DCT. Unvoiced frames use bands 200 Hz wide. With the full encoder's pitch
and voicing this envelope loses nothing measurable against the full encoder's.

**A codebook search by cells.** `tools/gen_slim_ivf.py` groups each stage's vectors into 64
cells (32 for stage 3) by their first 8 values (`c/fixed/slim_cells.h`, 3.0 KB). The encoder
compares its target with the centroids, in RAM, and then reads only the vectors of the 3
nearest cells: about 30 vectors a search instead of 256 or 512. Comparing every vector instead
(`-DSLIM_FULL_SEARCH`) gains 0.01 PESQ.

**Two candidates instead of eight paths.** The full coder keeps 8 paths through stages 1-2 and
picks A's shape jointly with the B frames on both sides and the next A. The slim coder keeps
the 2 nearest stage-1 vectors and completes each. The A frame then waits for the next A
frame's first pass (its nearest path), and takes the candidate with the least error over
itself, the B frame before it (between the final A before and the candidate) and the B frame
after it (between the candidate and the next A's first pass). The errors are the 2400 encoder's
peak-weighted ones (docs/envelope-vq.md): the residual taken back to the 20 rate-K points by
the inverse DCT, each point weighted 10^(-x / 40) for x dB below the frame's peak (to 40 dB).
That costs 40 ms of delay and two more B-frame searches a superframe. Either half alone is
worth less than 0.01 PESQ; together 0.036. One candidate instead of two costs 0.06 PESQ.

Everything is 16 x 16 -> 32-bit arithmetic. The state lives in the caller's memory
(`slim_enc_bytes()`), and the codebook is reached through `SLIM_CB_FETCH(stage, vector, buf)`,
which the K6 build points at its SPI read. Three more hooks let a platform keep the rest of the
read-only data out of RAM, with the same bits out: `SLIM_IVF_CEN(stage, c0, buf)` gives 16 cell
centroids at a time and `SLIM_IVF_CELL(stage, cell, v)` a cell's vector numbers (the 2.9 KB of
`slim_cells.h`), and `SLIM_DCT(j, i)` an entry of the 800-byte DCT table, which takes only 21
distinct magnitudes. The K6's FM receiver module (blowfang `c/k6/mod/fmsotto.c`) reads the
cells from a deck in its SPI module library and computes the DCT from 21 values.

## What it costs in quality

PESQ-NB and ESTOI through the fixed-point sotto 1200 decoder, original against decoded at the
codec's 160-sample delay. Set A: the 16 held-out voices of the vocoder comparison (EARS and
LibriSpeech, 12 s each), which the slim encoder's constants were tuned on. Set B: 19 voices it
never saw while tuning (Speech Commands talkers, LibriSpeech, Codec 2's samples).

| Encoder | Set A PESQ / ESTOI | Set B PESQ / ESTOI | 35-voice PESQ |
|---|---:|---:|---:|
| Full fixed-point encoder (v3.10) | 2.626 / 0.760 | 2.907 / 0.730 | 2.775 |
| Slim analysis, full coder | 2.583 / 0.757 | 2.857 / 0.721 | 2.728 |
| Full analysis, slim coder | 2.578 / 0.758 | 2.882 / 0.722 | 2.739 |
| **Slim encoder** | **2.558 / 0.754** | **2.852 / 0.716** | **2.714** |
| Slim, every vector compared | 2.560 / 0.756 | 2.869 / 0.724 | 2.724 |
| Slim, one candidate | 2.498 / 0.747 | 2.792 / 0.713 | 2.653 |
| Slim, first coder (2026-11-19, `-DSLIM_JOINT=0`) | 2.532 / 0.749 | 2.807 / 0.711 | 2.678 |
| Codec 2 1200 (for scale, set A) | 2.157 / 0.682 | | |

Measured 2026-11-28 on main after the v3.10 pitch fix, which moved the full encoder from
2.751 to 2.775 (the first version of this table had 2.605 / 2.874 / 2.751 for it and the
same slim scores within 0.004). The slim encoder now gives up 0.06 PESQ and 0.01 ESTOI, about
evenly between the analysis and the coder. Differences under about 0.02 are within what
re-tuning noise moves.

Tried on the coder and not kept (PESQ over the 35 voices): 3 or 4 candidates without the
joint pick (2.675, 2.668); two stage-2 vectors under each stage-1 one (2.675); the joint pick
with 4 cells probed (2.706) or 6 cells and 4 candidates (2.705, but about 760 codebook reads
a superframe). On the analysis, against the first coder: the full encoder's pitch and voicing
put in the slim one's place (2.691; the pitch alone 2.678), the v3.10 creak hold (2.677), a
weaker lag taper (LAGW 300: 2.676, 150: 2.655), a 512-point envelope spectrum (an upper bound
in double precision: 2.685). The slim and full analyses agree on 71 % of frames' voicing codes
(84 % on voiced or not), the most common split being frames the full encoder calls mixed and
the slim one unvoiced; that matters for a keyword spotter trained on the full encoder's
frames more than for PESQ.

On the diphone hunt's 1,621 words (docs/diphone-hunt.md, from the published reference
column) the 2026-11-28 coder leaves the slim damage level (mean 7.90 to 7.92, the worst 100
pairs 15.56 to 15.29, shape distance 4.97 to 4.96 dB); the pairs that move by more than 1
point (43 down, 62 up) move mostly by the voicing the reference analysis hears in the decoded
audio, which the coder doesn't code. Single voices spread more than the mean: on set A from 0.20 below the full encoder to
level with it, on set B from 0.35 below to 0.20 above, with 4 of the 19 more than 0.2 below.

Known weak spots, all in the pitch tracker:

- **A low, creaky voice with a strong first formant** can be coded at the formant's period
  (350-450 Hz) for 100-200 ms, where the full encoder holds 50-90 Hz (`hts1a`'s last word). A
  test that marks down lags with nothing at their double fixed those frames and cost 0.06 to 0.09 PESQ
  over the sets, so it is not in.
- **Voices above 350 Hz** are tracked at a half or a quarter of their pitch by both encoders;
  the slim one moves between sub-multiples more often.
- **Pitch below 50 Hz** is outside its lag range.

## Using it

```
make -C c fixed/sotto_slim_enc
c/fixed/sotto_slim_enc IN.raw OUT.bit            # 8 kHz 16-bit in, 6-byte superframes out
c/fixed/sotto_dec_fx -1200 OUT.bit OUT.raw
```

`-a full` or `-c full` puts the full encoder's analysis or coder in the slim one's place, for
tables like the one above. A build with `SLIMFLAGS=-DSLIM_TUNE` reads tuning knobs from the
environment (`SLIM_TUNE="14=4,15=3"`: 4 cells probed, 3 candidates).

In C, 10 ms at a time:

```c
slim_enc_t *e = malloc(slim_enc_bytes());
slim_enc_init(e);
while (read80(x)) if (slim_encode10(e, x, out)) send6(out);
while (slim_flush(e, out)) send6(out);
```

The cycle bench: `sh tools/cm0_slim_build.sh -Oz`, then
`python3 c/fixed/cm0/run_slim.py --profile --bits M0.bit IN.raw`. The M0 build's superframes
are the PC build's, bit for bit.

## Where it runs

- **The K6** (blowfang): the FM receiver module fmsotto (`c/k6/mod/fmsotto.c`, blowfang
  `docs/k6-fm-sotto.md`) codes received FM, demodulated from the FD6818's GP0 IF stream. It and
  the parked microphone modules micsotto and micspi build this encoder through
  blowfang's `c/k6/mod/slim_k6.h`: the first coder (`SLIM_JOINT 0`, since the 2026-11-28 coder
  cost about 6 % of real time the radio didn't have) with `SLIM_SUBH` and `SLIM_RFFT` (below,
  on since 2026-12-08), in a module block of 16,688 bytes (API level 16). The cell lists come
  from a deck in the SPI module library and the DCT from its 21 magnitudes (`SLIM_DCT_MAG`),
  which keeps both tables out of the module block. The SPI reads are bound by the CPU's byte-at-a-time polling, not the bus
  clock, so a cell-ordered copy of the vectors would save about 3 % of the CPU.
- **The UV-5R Mini** (blowfang `radios/uv5rmini/`): the headset module hssotto codes a
  Bluetooth headset's microphone with this encoder and `SLIM_SUBH`. Since system image 9
  (2026-12-10) the image also carries [sotto squish](sotto-squish.md), the full encoder's
  analysis with this encoder's coder, which keeps low voices' pitch through a headset better at
  75 % of the Mini's real time at 120 MHz; the launcher's SOTTO app (hsduplex) codes with it.

## Bluetooth headsets: `-DSLIM_SUBH=1`

The UV-5R Mini codes a Bluetooth headset's microphone (HFP, CVSD at 8 kHz) with this encoder.
A headset passes little below 300 Hz, so a low voice loses its first harmonics. Its first formant
then rings near 350-450 Hz, the correlation at a third, a quarter or a fifth of the true period
wins, and the lag taper favours it: a male voice is coded at three to five times its pitch.

Measured on the 16 voices of set A (2026-12-08), pitch against pYIN on the clean original, as a
share of voiced frames. "Headset" is a 300-3400 Hz band-pass (4th-order Butterworth) and then
the Mini's own CVSD round trip; the band-pass alone gives the same numbers, so CVSD is not the
cause.

| | clean, slim | headset, full | headset, slim | headset, slim + SUBH |
| --- | --- | --- | --- | --- |
| over 1.6x high | 0.3 % | 1.2 % | 4.5 % | 1.4 % |
| over 1.6x low | 0.3 % | 0.6 % | 0.7 % | 1.1 % |
| over 20 % off | 1.1 % | 2.3 % | 6.1 % | 3.5 % |
| voiced, coded unvoiced | 6.3 % | 12.5 % | 7.9 % | 8.3 % |

PESQ-NB through the fixed decoder, scored against the headset-path input: 2.413 -> 2.541 over the
16 voices (the eight male voices +0.03..+0.37, the eight female voices -0.01..+0.13). On clean
input the 35-voice PESQ moves 2.714 -> 2.705.

**What it does.** A candidate lag of 250 Hz or more that would enter the Viterbi with a score of
at least 400/1024 gets a power spectrum of its half: the middle 128 samples at 4 kHz (32 ms, Hann),
as a 64-point complex FFT of sample pairs unpacked to the real spectrum (31.25 Hz bins), made once
a half and only when such a candidate shows up. Between each two of its harmonics from 250 Hz to
1.8 kHz it finds the strongest bin, two bins clear of either harmonic; the mean margin of the
harmonics over those peaks (log2 only at the peaks), under 6 dB, costs the candidate 90/1024 of a
score point per dB. A true high voice has nothing between its harmonics; a fraction of a low
voice's period has that voice's own harmonics there. Voicing still comes from the scores before
the cost, so the test doesn't make frames unvoiced. Knobs 18-25 in the bench build
(`SLIMFLAGS="-DSLIM_TUNE -DSLIM_SUBH=1"`).

**Costs.** No new state beyond 2 bytes a half: the spectrum uses the lag search's scratch once its
running sums are done. Cortex-M0 bench (`tools/cm0_slim_build.sh`, `SLIM_JOINT=0`, `-Oz`, MHz for
real time, mean over set A, worst block in brackets):

| | clean | headset band | code |
| --- | --- | --- | --- |
| default | 25.1 (29.1) | 27.7 (28.9) | 41,468 B |
| `SLIM_SUBH` | 26.1 (33.8) | 31.0 (33.9) | +744 B |
| `SLIM_RFFT` | 23.3 | 25.9 | +180 B |
| `SLIM_SUBH` + `SLIM_RFFT` | 24.2 (32.6) | 29.1 (32.2) | +820 B |

The first version (a 48 ms window and a 256-point FFT for every half) cost 31.7 and 47.2 MHz. The
Mini runs the encoder at about a quarter of real time and the K6 has about 1.4 MHz to spare, so
both flags stay off by default here, and the bits of a default build are unchanged. Blowfang's K6
and Mini builds turn them on.

**Not fixed.** A narrow first formant right on the second harmonic of a mid voice (220 Hz under a
450 Hz formant) still doubles: nothing lies between the doubled candidate's harmonics but weak odd
harmonics. Candidates below 250 Hz are not tested (testing them halved breathy female voices).

## `-DSLIM_RFFT=1`: the envelope's real-input FFT

The envelope's 256-point FFT of a real window does twice the work it needs. With the flag, sample
pairs go in as one 128-point complex FFT and the harmonic sums read each bin back from it
(X[k] = E[k] + W^k O[k]). It saves about 1.8 MHz on the M0 and changes the bits a little: 35-voice
PESQ 2.714 -> 2.692 (a 1/256 dB step in the level constant alone moves it 0.007-0.014), headset
path 2.413 -> 2.410, 2.541 -> 2.536 with `SLIM_SUBH`. Pitch is unchanged within a frame or two.
