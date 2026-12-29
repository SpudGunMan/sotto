# C5: blind (f0, df) tracker, phase demodulator, soft bits and analog cues

`WmReceiver` implements `nascosto.contracts.PhaseDemodulator`:

```python
from nascosto.c5_wm_rx import WmReceiver

rx = WmReceiver()
slots, cues = rx.demodulate(pcm16k, 16000, bits_per_slot=4)   # list[WmSlotRx], list[AnalogCue]
rx.last["df"], rx.last["info"]                                 # what it estimated
```

It reads layout version 1 of [`c3_wm_tx/MODULATION.md`](../c3_wm_tx/MODULATION.md) (on the C3
branch until C3 merges): slot grid of 512 samples, `D_k = arg(z_{k+1} z_{k-1} / z_k^2)` = 0 deg for
bit 0 and 180 deg for bit 1 on odd `k >= 3`, harmonic `k` carrying bit `((k - 1) / 2) mod n_bits`,
Mode A 500-2600 Hz, Mode B 900-2000 Hz.

## Output conventions

| Field | Meaning |
|---|---|
| `WmSlotRx.llr` | int8, **1 unit = 1/16 nat**, positive favours bit 1, saturates at +-127. Bits weaker than 0.5 nat are sent as 0 (erasure). |
| `WmSlotRx.n_bits` | 0 when the slot is not voiced throughout (erasure), else `bits_per_slot` |
| `WmSlotRx.f0_hz` / `df_hz` | median pitch over the slot (df removed) / the global tuning error |
| `AnalogCue` frame `k` | centred on sample `160 k + 80` |
| `AnalogCue.f0_hz` | true pitch with df removed, 0.0 when unvoiced |
| `AnalogCue.rk_db[20]` | sotto's rate-K envelope at `sim/vocoder_lab.KFREQ`, dB of harmonic amplitudes on sotto's int16 scale (`A = a/2` per harmonic, as `sim/sinusoid.amplitudes`), noise power subtracted, floored at max - 50 dB, mean removed |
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


## Limits and notes for the other components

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
