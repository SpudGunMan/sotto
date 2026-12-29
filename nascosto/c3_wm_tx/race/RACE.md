# More bits for less quality: a race of ideas

An experiment from 2026-12-28, after Jeff heard layout version 1 and called it "absolutely
acceptable". Nothing here is used by C3, and layout version 1 is unchanged.

**The figure to win on** is what a perfect error-correcting code could carry, in bits per second of
the whole clip, pauses included. A real code gets less. Eight corpus clips, white noise, SNR in
2.4 kHz over the whole clip with the hidden signal counted in the power. PESQ and STOI are drops on
clean audio, averaged over the clips.

## With perfect pitch, timing and tuning

`python -m nascosto.c3_wm_tx.race.race`. The receiver is handed the sender's own pitch phase.

| Idea | PESQ drop | STOI drop | 0 dB | 3 dB | 6 dB |
|---|---|---|---|---|---|
| Layout version 1, as merged | 0.16 | 0.002 | 9 | 13 | 16 |
| 1. The same from 300 Hz | 0.22 | 0.002 | 11 | 15 | 18 |
| 1b. From 300 Hz, a bit on every odd harmonic | 0.22 | 0.002 | 12 | 16 | 21 |
| 2. Speech processor, then layout version 1 | 0.15 | 0.011 | 11 | 14 | 17 |
| **3. Every harmonic's phase set, 1 bit each** | 0.73 | 0.011 | **57** | **68** | **79** |
| **3b. Every harmonic's phase set, 2 bits each** | 0.86 | 0.011 | **92** | **113** | **134** |
| 4. Quiet tones in the gaps, 25 dB below the voice | 1.16 | 0.021 | 10 | 19 | 37 |
| 4b. The same, 20 dB below | 1.54 | 0.038 | 31 | 60 | 112 |
| 4c. The same, 15 dB below | 1.95 | 0.064 | 94 | 173 | 304 |
| 5. 3b with gap tones at 20 dB below | 1.82 | 0.050 | 125 | 176 | 251 |
| 5b. Speech processor, then 3b | 0.80 | 0.051 | 95 | 115 | 136 |

For the speech processor rows, quality is against plain speech given the same processing.

## When the receiver has to find the pitch itself

`race/blind.py` and `race/layout1_blind.py`. The receiver tracks pitch and voicing in the noisy audio.
It is still handed the slot grid, exact tuning and the noise level. Slots it wrongly takes for marked
ones count against it.

| | 0 dB | 3 dB | 6 dB |
|---|---|---|---|
| Layout version 1, as merged | 7 | 11 | 14 |
| 3. Every harmonic, 1 bit each | 21 | 28 | 35 |
| **3b. Every harmonic, 2 bits each** | **27** | **35** | **46** |
| 3b, told the coarse pitch and voicing, not the phase | 40 | 55 | 70 |

In idea 3 here, the two lowest harmonics in the band carry no data, so the receiver can line up on
them. The last row says where the rest is lost: at 0 dB the pitch tracker, which was built for clean
speech, misses 40% of the marked bits.

## What it says

- **Setting every harmonic's phase wins.** It carries three to four times what layout version 1 does
  under the same conditions. Layout version 1 reads each bit from three harmonics and squares one,
  which multiplies the noise. Here each harmonic is read once, and the even ones and the strong ones
  from 300 Hz up carry data too.
- **It still falls short of the 38 to 52 bit/s SPEC.md plans at 0 dB.** With a perfect code it gets
  there at about 6 dB. A better pitch tracker is worth up to half as much again.
- **Gap tones are a poor trade on these clips.** Only 24% of slots are surely silent or unvoiced. The
  other 40% that carry nothing are doubtful, and tones there would sit on top of speech. Squeezed
  into 24% of the time, tones averaging 20 dB below the voice are about 14 dB below it while they
  last, which is plainly heard on a clean channel. On a noisy one the static would cover them.
- **The speech processor adds little to the hidden bits** at equal average power (1 to 3 bit/s). It
  lowers the peak-to-average ratio by 2.5 dB, so a peak-limited transmitter sends that much more
  power, for the voice and the bits alike. That is a reason to use one, but not a win for this race.
- **Widening to 300 Hz** alone gives 2 bit/s.

## Not tested

- **Tuning error.** Layout version 1 cancels it; idea 3 does not. The receiver has to follow the
  carrier's phase, and C5's 1.5 Hz gate is not close enough by itself.
- **Filter phase.** The crystal filter's phase bend shifts each harmonic, and here nothing cancels
  it. It changes slowly, so it can be learned, but that costs some of the bits above.
- **Fading**, blind slot timing, word error rate, and how it sounds to a stranger. PESQ is a poor
  judge of phase.
- **One bit pattern and one noise pattern** per clip. Differences of 1 or 2 bit/s mean nothing.

## What idea 3b would change

| Where | Change |
|---|---|
| SPEC.md | Section 2's rule that tuning error and carrier phase cancel would go. The C3 gate on PESQ would move from 0.25 to about 1.0; STOI still passes. |
| `contracts/` | `WmSlotTx` and `WmSlotRx` hold 4 bits a slot. This needs up to about 50, and the number changes with the pitch. That is a new contract version. |
| MODULATION.md | Layout version 2: harmonic `k` from 300 to 2700 Hz stands at one of four known angles against the pitch phase, and the two lowest are references. |
| C2 | A code position belongs to a slot **and a harmonic**, so that a misjudged pitch loses bits without shifting the rest. About 35% of raw bits are wrong, so the rate has to be near 1/10, not 1/2, with soft values doing the work. |
| C5 | A new reader: track the pitch, then the phase of the pitch pulse and of the carrier together, slot by slot (`blind.py` does the first two). Learn the filter's phase bend from the reference harmonics. |
