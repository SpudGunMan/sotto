# C5: blind (f0, df) tracker, phase demodulator, soft bits and analog cues

`WmReceiver` implements `nascosto.contracts.PhaseDemodulator` and, since contract version 3,
`HissDemodulator`:

```python
from nascosto.c5_wm_rx import WmReceiver

rx = WmReceiver()
slots, cues = rx.demodulate(pcm16k, 16000, bits_per_slot=48)  # Mode H; 4 or 2 for Mode A or B
rx.last["df"], rx.last["info"]                                 # what it estimated
hiss = rx.demodulate_hiss(pcm16k)                              # the hiss: list of HissSlotRx
rx.last_hiss                                                   # slot start, pattern row, tuning, static
```

It reads both layouts of [`c3_wm_tx/MODULATION.md`](../c3_wm_tx/MODULATION.md), and
`bits_per_slot` says which:

- **Layout version 2, Mode H (48).** Two bits on every harmonic from 600 to 2700 Hz, each read
  against the harmonic below it. See [Layout version 2](#layout-version-2-mode-h) below.
- **Layout version 1, Modes A (4) and B (2).** Slot grid of 512 samples,
  `D_k = arg(z_{k+1} z_{k-1} / z_k^2)` = 0 deg for bit 0 and 180 deg for bit 1 on odd `k >= 3`,
  harmonic `k` carrying bit `((k - 1) / 2) mod n_bits`, Mode A 500-2600 Hz, Mode B 900-2000 Hz.
  Everything from "Output conventions" to "Limits" below is about this layout, apart from the
  rows marked Mode H.

## Output conventions

| Field | Meaning |
|---|---|
| `WmSlotRx.llr` | int8, **1 unit = 1/16 nat**, positive favours bit 1, saturates at +-127. Bits weaker than 0.5 nat are sent as 0 (erasure). |
| `WmSlotRx.n_bits` | 0 when the slot is not voiced throughout (erasure), else `bits_per_slot` |
| `WmSlotRx.llr`, Mode H | 48 places; harmonic `k` fills places `2 (k mod 24)` and `2 (k mod 24) + 1` (`layout.bits_v2`). Places no harmonic sent at the slot's pitch read 0 (erasure). Same scale and sign as above. |
| `WmSlotRx.f0_hz` / `df_hz` | median pitch over the slot (df removed) / the global tuning error |
| `AnalogCue` frame `k` | centred on sample `160 k + 80` |
| `AnalogCue.f0_hz` | true pitch with df removed, 0.0 when unvoiced |
| `AnalogCue.rk_db[20]` | sotto's rate-K envelope at `sim/vocoder_lab.KFREQ`, dB of harmonic amplitudes on sotto's int16 scale (`A = a/2` per harmonic, as `sim/sinusoid.amplitudes`), noise power subtracted, floored at max - 50 dB, mean removed |
| `AnalogCue.rk_db`, Mode H | the sender's treble lift (`c3_wm_tx.lift`, +6 dB per octave from 550 to 2600 Hz) taken off again, so it is the voice's own colour |
| `AnalogCue.rk_snr_db[20]` | per-point SNR; points outside 300-2700 Hz read -20 dB and their `rk_db` is held from the nearest in-band point |
| `AnalogCue.energy_db` | `10 log10(sum A^2)` over harmonics inside 300-2700 Hz, after noise subtraction |
| `AnalogCue.snr_db` | broadband SNR in 300-2700 Hz |

## How it works

1. **Coarse df** (`tracker.py`). Spectrogram (64 ms Hann, 10 ms hop), per-bin noise floor, log-SNR
   bins. For each candidate df in +-100 Hz, the sum over the 300 strongest frames of the best
   comb score over pitch. The comb is the mean log-SNR on `k f0 + df` minus the mean on the
   half-way points, times sqrt(number of harmonics): the half-way points rule out 2 f0, the
   square root rules out 3 f0 and f0/2. Within one frame df and df + f0 look the same; the moving
   pitch separates them over an over.
2. **Fine df.** Every spectral peak of every voiced frame (parabolic interpolation on 8x
   zero-padded spectra) goes into one least-squares fit `f = k f0_t + df`: one df, one pitch per
   frame, harmonic numbers from the current estimate, Cauchy weights, started from five offsets
   around the coarse value (the joint fit has shallow local optima).
3. **Pitch.** Viterbi over comb scores (20 per octave of jump per 10 ms), then per-frame
   refinement from the peaks with df fixed, from the harmonic phasors' phase drift, and finally
   the pitch scale (+-3%) that gathers the most harmonic energy coherently over +-16 ms. The
   demodulator needs every harmonic up to 2.6 kHz inside its 30 Hz low-pass, so a pitch off by
   more than about 1% costs bits (measured: 2% bit errors with the pitch within 0.5%, 15% at 2-5%).
4. **Counting check** (`rx.py`). `(f0, df)` and `(f0, df +- f0)` give the same partials with `k`
   off by one. When the comb finds the other count nearly as likely, both are demodulated and
   the one whose odd-k triplets line up as BPSK (and even-k don't) wins.
5. **Phasors** (`demod.py`). df removed from the analytic signal, every harmonic heterodyned by
   `k Phi(t)` and low-passed at 30 Hz (zero phase), kept at 2 kHz.
6. **Triplets.** Per slot (middle half) and odd k: `r = sum z_{k+1} z_{k-1} conj(z_k)^2` and a
   reliability `kappa = 1 / var(D)` from the three harmonics' SNRs, plus a 0.6 rad^2 floor for
   errors that aren't noise.
7. **Slot timing.** The grid offset (modulo a slot) where doubled triplet phases agree best
   within (frequency, pitch) cells, the curve smoothed before its peak is taken.
8. **Filter phase bend.** A filter with phase `phi(f)` turns `D_k` by
   `phi(f + f0) - 2 phi(f) + phi(f - f0)`, which depends on pitch as well as frequency. C4's
   8-pole crystal filter (TX and RX) reaches 200 deg near the band edges at a 300 Hz pitch.
   `phi` is piecewise linear on knots that crowd the band edges, fitted to the doubled phases
   by Gauss-Newton on wrapped residuals with a smoothness penalty, starting from `phi = 0` on
   triplets near mid-band (this also fixes the polarity) and widening outward 100 Hz at a time.
   Four smoothness settings are tried and the fit that best explains the doubled phases wins.
9. **Soft bits.** Per (slot, bit), `sum kappa cos(D - bend)` over the bit's carriers;
   `LLR = 2 x that`, in 1/16 nat.
10. **Cues** (`cues.py`). Harmonic-band energies of the 64 ms spectrum at the tracked pitch
    (shifted by df) minus the noise floor's share.

## Results

`python -m nascosto.c5_wm_rx.bench` marks each corpus clip with `reftx.py` (a stand-in sender
written to MODULATION.md, using C5's own tracker on the clean clip; not C3), sends it through
C4 (`ssb_crystal8`, TX and RX filter, random carrier phase), and scores what C5 reads. Pitch GPE
is against C7's YIN track of the clean clip.

| Clip | max abs df error, Hz | GPE 0 dB | raw BER 0 dB | raw BER +3 dB | marked slots read, 0 / +3 dB | MI per read bit, 0 dB |
|---|---|---|---|---|---|---|
| female_libri198 | 0.93 | 0.065 | 0.112 | 0.089 | 0.54 / 0.60 | 0.58 |
| libri_2428_m | 0.91 | 0.017 | 0.105 | 0.082 | 0.36 / 0.43 | 0.58 |
| libri_251_m | 2.70 | 0.077 | 0.099 | 0.077 | 0.38 / 0.46 | 0.59 |
| libri_3081_f | 0.53 | 0.090 | 0.067 | 0.043 | 0.65 / 0.71 | 0.66 |
| libri_3536_f | 1.18 | 0.038 | 0.101 | 0.090 | 0.48 / 0.52 | 0.58 |
| libri_6313_f | 1.63 | 0.042 | 0.105 | 0.094 | 0.34 / 0.42 | 0.58 |
| libri_652_m | 1.67 | 0.022 | 0.084 | 0.063 | 0.31 / 0.39 | 0.63 |
| libri_777_m | 1.76 | 0.005 | 0.089 | 0.070 | 0.28 / 0.36 | 0.64 |

Each row pools four tuning errors (-80, -50, +50, +80 Hz), seed 11. All eight clips together:

| Gate (SPEC.md, C5) | Target | Measured | |
|---|---|---|---|
| df error at 0 dB, df in +-80 Hz | <= 1.5 Hz | 55 of 64 points (0 and +3 dB) within 1.5 Hz, median 0.49 Hz, worst 2.70 Hz (libri_251_m at negative offsets) | not met |
| Pitch GPE at 0 dB | <= 10% | mean 4.4%, worst 10.4% | met |
| Raw BER at +3 dB | <= 12% | pooled 7.5%, worst point 16.5% | met |
| Raw BER at 0 dB | <= 20% | pooled 9.4%, worst point 16.0% | met |

Raw BER counts decided bits only (C7's definition), after C5 sends bits under 0.5 nat as
erasures. Without that threshold the same receiver reads about 15-17% at 0 dB and 14-16% at
+3 dB, carrying the same information (see Limits). Mean mutual information per **sent** bit:
0.088 at 0 dB, 0.126 at +3 dB.


## Layout version 2 (Mode H)

`demod2.py`. Everything is found blind from the received audio: tuning error, pitch, slot timing,
the pulse phase and the filters' phase bend. The bit positions come from C3's own `layout.py`.

1. **Track.** The same tracker as layout version 1 (steps 1 to 3 above): one tuning error for the
   clip, a pitch per 10 ms frame.
2. **Slot timing.** The sender holds every harmonic's phase still at slot middles and turns it in
   between, so `u_k = z_k conj(z_{k-1})` moves fastest at slot edges. The phase speed of every
   harmonic pair from 600 to 2700 Hz (40 ms windows, 2 kHz) is folded over the 32 ms grid; the
   peak of its first harmonic is the slot edge. Over 48 runs (8 clips, 0 / 3 / 6 dB, two tuning
   errors) the grid lands within 30 samples of the truth, once 77 off. An earlier try that picked
   the offset where the slots looked most like references plus QPSK was wrong by up to 114
   samples: the glide is smooth, so that metric is nearly flat.
3. **Harmonics per slot.** `z_k` for every harmonic of the layout at the slot middle: 40 ms Hann
   window (as C3's filter) times the slot's middle half, on 8 kHz analytic audio with the tuning
   error taken off. Each slot is read on a grid of pitch scales (+-2% in 0.25% steps) around the
   tracked pitch, and the scale with the most harmonic energy is kept.
4. **Pulse phase.** If the receiver's pitch phase is off by theta, every `u_k` turns by theta.
   Per slot, a log-likelihood over theta: the reference pair (`k0 + 1` against `k0`) wants 0, each
   data pair one of the four points (a von Mises mixture). A Viterbi path along each run of
   voiced slots ties them together; each step may move by what the two slots' pitch scales
   predict, plus 0.45 rad of wander. The references settle the quarter-turn ambiguity of the data.
5. **Filter bend.** `u_k` picks up `phi(k f0) - phi((k - 1) f0)`, the filter's group delay times
   the pitch. Its constant part is a delay and goes into theta. The rest is fitted as a
   piecewise-linear `phi(f)`, knots every 25 Hz near the band edges: smoothly from 800 to 2200 Hz
   first, then knot by knot outwards with each new knot searched over a whole turn (a crystal
   filter's delay climbs too fast near 2700 Hz for a local fit to follow; data alone repeat every
   quarter turn, so a prior keeps the search near the straight extrapolation). Then the pulse
   phase is found again; two rounds.
6. **Soft bits.** Per data pair, the posterior of its four points (von Mises, concentration
   1 / variance) gives each of its two bits an LLR. The phase variance is the two harmonics' noise
   (`0.5 / snr` each), plus 0.24 rad^2, plus `0.16 (k / 20)^2` (pitch error grows with `k`), plus
   up to 7 rad^2 on a ramp from 2300 to 2700 Hz, where the bend fit can't follow C4's crystal
   filter. These four numbers were fitted to the most information per sent bit over the corpus
   at 0 to 6 dB; the old guess (0.12 rad^2 and nothing else) carried half as much.
7. **Counting check.** A tuning error read one pitch off counts harmonics one off, and the
   references then stop agreeing with the data's pulse phase. When the comb finds `df +- f0`
   nearly as likely, both are read and the count whose references agree better (by 0.05) wins.

`python -m nascosto.c5_wm_rx.bench --bits 48` marks each clip with **C3's own sender** (treble
lift, then `PitchPhaseEmbedder`, random bits, seed 11), sends it through C4 (`ssb_crystal8` at
TX and RX, random carrier phase), and scores what C5 reads against the places C3 actually sent
(`c3_wm_tx.measure.places`). "bit/s" is the mutual information of the int8 LLRs, summed over
the sent bits and divided by the clip's length, pauses included: what a perfect code could carry.
Each row pools -80 and +20 Hz off tune.

| Clip | bit/s 0 / 3 / 6 dB | raw BER 0 / 3 / 6 dB | marked slots read, 0 dB | worst timing error, samples |
|---|---|---|---|---|
| female_libri198 | 12 / 13 / 22 | 19% / 21% / 17% | 0.65 | 15 |
| libri_2428_m | 25 / 42 / 52 | 16% / 10% / 11% | 0.53 | 11 |
| libri_251_m | 18 / 26 / 35 | 17% / 13% / 12% | 0.58 | 15 |
| libri_3081_f | 27 / 43 / 50 | 13% / 9% / 8% | 0.81 | 8 |
| libri_3536_f | 21 / 32 / 40 | 14% / 11% / 10% | 0.61 | 13 |
| libri_6313_f | 4 / 0 / 11 | 23% / 28% / 21% | 0.51 | 30 |
| libri_652_m | 12 / 14 / 22 | 17% / 19% / 15% | 0.61 | 77 |
| libri_777_m | 12 / 23 / 34 | 18% / 14% / 13% | 0.54 | 9 |
| **All** | **16 / 24 / 33** | 17% / 15% / 13% | 0.61 | 77 |

C3 measured 17 / 24 / 33 bit/s at 0 / 3 / 6 dB (20 Hz off tune) with a reader that was handed
the slot timing and the noise level (`c3_wm_tx/RESULTS.md`). C5 gets the same blind. Other
channels at +3 dB, 20 Hz off tune: `ssb_dsp` 28 bit/s, no filter 27. Mild fading
(`watterson_good`) at +6 dB: 11 bit/s, a third of the steady channel.

Clean, through the crystal filter at 20 dB and 37 Hz off tune: 2.5% (libri_3081_f) and 6.0%
(libri_251_m) of decided bits wrong, 83 and 92 bit/s. C3's own loopback reader, with no
channel and the slot grid handed to it, reads 4.8%.

Raw BER is over decided bits, after bits under 0.5 nat are sent as erasures, as for layout
version 1. Version 1's 2% clean gate and 12% / 20% noisy gates don't fit this layout: the
information per second is the measure (`test_mode_h_information`).

**For C2.** Nothing changes from layout version 1 in the soft-bit scale (int8, 1/16 nat, positive
favours 1, 0 is an erasure) or the slot order (one `WmSlotRx` per slot of the fixed 512-sample
grid, in order, `slot_idx` counted from the grid's first slot in the received audio). What is new
is the length: `n_bits = 48`, place `2 (k mod 24)` and `+1` for harmonic `k`, 0 where nothing was
sent. Below about 80 Hz pitch, harmonics `k` and `k + 24` both carry a place and their LLRs are
added. At 0 dB a read bit carries about 0.4 bit of information and a sent bit 0.07, so the code
rate has to be near 1/10, as `c3_wm_tx/race/RACE.md` predicted.

**Limits.** libri_6313_f reads poorly even with the slot timing handed over (27% at +3 dB), and
fading costs two thirds of the rate. The harmonics above about 2400 Hz carry almost nothing
through C4's crystal filter. Of the slots C5 reads as voiced, a fifth to a quarter carry nothing at 0 to
6 dB, and over half on a clean channel (C3 marks only where its two pitch tracks agree). Their
LLRs look like those of marked slots, so C2 should be given C3's `voiced_mask` to know which
slots were marked. Runtime about 10 s of CPU
per 12 s clip.

## The hiss (contract version 3)

`hissrx.py`, after C3's [`HISS.md`](../c3_wm_tx/HISS.md) (version 1) and its reference reader
`c3_wm_tx/hiss_reader.py`. That reader is told where slot 0 starts and how loud the static is;
this one finds both, and which of the pattern's 64 rows comes first, from the audio alone.

1. **The static's level.** The 5th percentile of the slots' 300-2700 Hz level, over 0.8 (where it
   sits against the static alone on C4's channel, -6 to 12 dB). Pauses hold the static and a
   hiss 16 dB under the voice, so the quietest slots are nearly static.
2. **Cells.** Every symbol correlated with its tone's window (as C3), each cell weighed as C3
   weighs it: by how loud the hiss probably is there (C3's `expected_gain`, the sender's loudness
   rule applied to the level that came in) over the static plus the voice there. Unlike C3's reader, this one takes the voice's level
   from the cell and the 8 round it: a cell that is judged by its own power alone loses weight whenever hiss and noise add up in it.
   It also expects less hiss where only static is heard.
   Without that weighting the known cells hardly stand out from the voice.
3. **Slot start, pattern row and tuning.** Over the loudest 12 s (6 s until 2026-12-31: a fade can last that long),
   from audio thinned to a quarter of its rate, for tuning errors 7 Hz apart
   within +-100 Hz and slot starts 64 samples apart, the known cells are read as each of the 64
   rows, turns undone, added across the band through 36 filter shapes (a start up to 32 samples
   out is a delay, so the shapes cover that as well as C4's crystal bend) and in step over 2 s
   windows, with an FFT over slots for the tuning left over. The strongest 12 are checked over the
   whole clip. A tone's known cells come every 5 slots, so a tuning 6.25 Hz out with the slots
   2/5 of a slot out lines them up nearly as well; those neighbours are checked too (at -6 dB they
   won twice in 32 runs before they were).
4. **Fine start and tuning.** 8-sample steps around the winner, the tuning from a long FFT.
5. **Which place is right.** Unless the winner stands out clearly (`clear_peak`), the best 6 places are each refined and
   read as in step 6, and the one with the most evidence wins. **Evidence** is how much better its known cells are
   explained by a hiss through a slowly moving channel than by noise, in nats. It also says whether there is a hiss at all (`has_hiss_lock`, 36 nats): 80 takes without one, plain speech and
   static, reached 30 at most, and no message was read with less than 43.
6. **Filters, channel, soft bits.** One delay and one bend for the clip, as C3's reader. Then the channel as it moves over time and tones
   (`fading.py`): a sum of slowly turning, slightly delayed copies of a steady channel, 50 to 200 numbers in all, fitted to the known
   cells. How fast it moves, how far the paths are apart and how loud the hiss is are picked by evidence too, so a steady channel is averaged over the whole take and a
   fading one followed. The fit also says how unsure it is in each cell, and unsure cells get small soft bits.
7. **Again, with the data** (`reread_hiss`). Once C2 has a likely place for a message, the other places that repeat a coded bit say
   what each cell probably held, before anything is decoded. That makes most cells known ones, a little, and the channel is fitted again.

What steps 2, 6 and 7 are worth: bits of information a take, 64 takes in mild fading, told where the slots are. Each line adds to the one before.

| | 0 dB | 3 dB |
|---|---|---|
| carrier phase smoothed over fixed stretches (before) | 359 | 541 |
| channel fitted to the known cells | 417 | 624 |
| voice judged by the cells round about, less hiss in pauses | 505 | 771 |

Step 7 adds about 5%.

`bench.evaluate_hiss()` sends Mode H and the hiss with C3's sender (random hiss bits), C4's
crystal filters at both ends, and reads the hiss blind from the channel output cut 0 to 4,662
samples in (a different cut per clip), so the grid and the pattern row are not where the audio starts. "Perfect
code" is C3's `information()` (binned, as its `RESULTS.md`), "at its word" C3's `at_its_word()`:
what a code gets that believes the int8 LLRs. Bit/s over the whole clip, pauses included.

| Clip | perfect code, -6 / -3 / 0 / 3 dB | at its word, 0 / 3 dB | slots found |
|---|---|---|---|
| female_libri198 | 19 / 33 / 51 / 75 | 51 / 74 | 4 of 4 |
| libri_2428_m | 17\* / 30 / 50 / 75 | 49 / 72 | 4 of 4\* |
| libri_251_m | 18 / 34 / 55 / 79 | 53 / 77 | 4 of 4 |
| libri_3081_f | 17 / 29 / 46 / 66 | 44 / 63 | 4 of 4 |
| libri_3536_f | 14\* / 30 / 47 / 71 | 45 / 65 | 4 of 4\* |
| libri_6313_f | 10 / 16 / 25 / 33 | 21 / 29 | 4 of 4 |
| libri_652_m | 14 / 25 / 41 / 60 | 40 / 58 | 4 of 4 |
| libri_777_m | 17 / 33 / 55 / 88 | 53 / 83 | 4 of 4 |
| **All, 20 Hz off tune** | **16\* / 29 / 46 / 69** | **45 / 65** | 32 of 32\* |
| C3's reader, told the start and the static (`RESULTS.md`) | 16 / 28 / 47 / 69 | | |
| All, -80 Hz off tune | - / - / 47 / 66 | 45 / 64 | 16 of 16 |
| All, mild fading (`watterson_good`), 20 Hz off tune | - / - / - / 33, and 51 at 6 dB | 30 at 3 dB, 48 at 6 dB | 15 of 16 |

\* Those two runs at -6 dB lost the slots (1 and 0 bit/s) until the 6.25 Hz neighbours were
checked (step 3); run again with that check they found them and read 17 and 14 bit/s. The rest
of the table is from the run before it.

The table is from before 2026-12-31, when steps 5 to 7 and the voice's level in step 2 were added. Three of its clips since: libri_3081_f reads 65 bit/s at 0 dB at its
word and libri_251_m 78, with the voice subtracted as `demodulate_both` does; libri_6313_f 29.

Mode H read beside the hiss: libri_3081_f at 0 / 3 dB, 37 Hz off tune, 27 / 37 bit/s
(`test_mode_h_beside_the_hiss`). C3 measured Mode H dropping from 19 / 27 to 13 / 18 bit/s under
the hiss over eight clips, with the timing handed to it.

**For C2.** One `HissSlotRx` for every slot of the received audio, `slot_idx` 0, 1, 2 ... from
the first slot the reader found (it starts within half a slot of the first sample, as Mode H's
slots do, so the two numberings name the same 32 ms when both find the same grid). LLRs are int8
in 1/64 nat, positive favours 1, 0 for bits weaker than 1/128 nat (about 30% of them). The
sender's slot number modulo 64 is not in the contract but C5 knows it:
`(rx.last_hiss["pattern_row"] + slot_idx) % 64`. If C2 frames on 64-slot boundaries, that is free
frame sync. `df_hz` is the hiss's own tuning estimate (within 0.1 Hz on every run above, steady channel);
`snr_db` is voice and hiss over static in the slot, 300-2700 Hz, as C3's `hiss_reader.slots()`.

**Limits.** Unmarked audio still gets LLRs: small ones (0.04 nat on average) that cost a code
that believes them about 0.15% of the bits; `has_hiss_lock(rx.last_hiss)` tells. Runtime about 7 s of CPU per 12 s clip,
nearly all in the slot search; a tuning estimate passed as `df_hint` (Mode H's `rx.last["df"]`,
say) cuts it to about a quarter.

## Limits and notes for the other components (layout version 1)

- **The soft values matter more than the raw BER.** At 0-3 dB about half the bits C5 reads
  are weak. Erasing those under 0.5 nat cuts the raw BER by about a third and costs about 1% of
  the information (mutual information per sent bit). The flip side: at 0 dB the link carries
  only about 0.08 bit of information per sent bit (coverage about 45% of marked slots, about
  0.5 bit per read bit), far below the 0.5 that a rate-1/2 code needs. M2 (post-FEC BLER at
  0 dB) needs a much lower code rate or longer interleaving than SPEC.md's budget assumes.
- **Clean floor.** Through a noiseless crystal-filter channel the raw BER sits near 10%,
  almost all of it from the two ends' pitch tracks disagreeing by more than 1% (with the
  sender's own track at the receiver: 2%). How much of that belongs to the stand-in sender's
  tracker will show once C3's embedder can be dropped in.
- **Unmarked voiced slots** read as weak zeros (natural speech leans `D_k` toward 0); C2's
  whitening is what keeps them from adding up to a frame.
- **Counting errors.** A monotone low voice can still land on `df +- f0` at 0 dB when the
  odd/even check is not decisive; the result is then about 50% BER for that over.
- **Runtime.** About 10-20 s of CPU per 12 s clip in Python (numpy/scipy only).
