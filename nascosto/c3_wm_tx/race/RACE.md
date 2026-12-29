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

## Through crystal filters, off tune

`race/onair.py`, over C4's `HfSsbChannel` with its crystal filter in the transmitter and the receiver.
The receiver gets the audio, the slot grid and the noise level. It finds the tuning error, the
carrier phase, the filters' phase bend, the pitch, the voicing and the pulse phase itself. Bits per
second a perfect code could carry:

| Tuning error | Scheme | 0 dB | 3 dB | 6 dB |
|---|---|---|---|---|
| 1.5 Hz | Layout version 1 | 7 | 10 | 13 |
| | 3b, each harmonic against its neighbour | 12 | 22 | 30 |
| | 3b, each harmonic against the carrier | 8 | 18 | 25 |
| | 3b, each harmonic against itself a slot ago | 7 | 16 | 20 |
| 20 Hz | Layout version 1 | 6 | 9 | 12 |
| | 3b, each harmonic against its neighbour | 14 | 26 | 37 |
| | 3b, each harmonic against the carrier | 9 | 14 | 27 |
| | 3b, each harmonic against itself a slot ago | 11 | 14 | 23 |
| 80 Hz | Layout version 1 | 7 | 10 | 13 |
| | 3b, each harmonic against its neighbour | 13 | 26 | 35 |
| | 3b, each harmonic against the carrier | 6 | 18 | 25 |
| | 3b, each harmonic against itself a slot ago | 10 | 14 | 20 |

- **The lead shrinks to between 1.7 and 3 times.** Coding the difference between neighbouring harmonics is the
  best form here: the carrier phase drops out, and most of the filter's bend with it.
- **Tuning is found to 0.2 Hz** at 6 dB in every clip, and nearly always at 3 dB. At 0 dB one clip in
  eight can lose it altogether.
- The filter's bend is searched for as one number, the shape of a typical crystal filter. It fits C4's
  filter closely; a real one may fit less well. Learning it from the data made things worse.
- **Fading is not tested yet**, nor blind slot timing or word error rate. One bit pattern and one noise
  pattern per clip, so 1 or 2 bit/s means nothing.

## The tremolo

Jeff heard "two simultaneous slightly-shifted pitches at once - a tremolo" in the 3b clips, and asked
whether a faster one would distract less. `race/tremolo.py` tries it. The bits stay on 32 ms slots;
to change faster, each harmonic is turned by a further known pattern that the receiver takes off.

He heard something real. While a harmonic turns by up to 180 degrees in 32 ms it runs up to 16 Hz off
the pitch at its average speed, each harmonic by its own amount. "Shifted pitch" is the share of the
energy below 1200 Hz that sits 8 to 40 Hz off the pitch, and "breath" the share further off. Flutter
is how far the envelope of each ear-wide band is moved at 4 to 40 Hz.

| Changes | Shifted pitch | Breath | Flutter | PESQ drop | 0 / 3 / 6 dB, own pitch | 0 / 3 / 6 dB, perfect pitch |
|---|---|---|---|---|---|---|
| Original voice | 8% | 1% | | | | |
| Every 32 ms, gliding (3b) | 27% | 2% | 1.3 dB | 0.94 | 22 / 33 / 43 | 91 / 112 / 133 |
| Every 16 ms, gliding | 48% | 5% | 1.8 dB | 1.81 | 16 / 23 / 30 | 87 / 107 / 127 |
| Every 8 ms, gliding | 47% | 22% | 2.3 dB | 2.28 | 6 / 8 / 12 | 86 / 103 / 120 |
| Every second pitch pulse | 45% | 20% | 2.1 dB | 2.29 | not run | 87 / 106 / 124 |
| Every pitch pulse | 36% | 40% | 2.8 dB | 2.67 | none | 87 / 105 / 121 |
| Every 32 ms, in 4 ms at a pulse | 29% | 5% | 1.5 dB | 1.66 | 25 / 36 / 47 | 93 / 113 / 135 |
| The same, 1 bit, 90 degrees at most | 16% | 3% | 1.3 dB | 1.24 | not run | 47 / 57 / 68 |
| 32 ms in 4 ms, nothing below 600 Hz | 20% | 3% | 1.1 dB | 1.01 | 15 / 21 / 30 | 59 / 76 / 95 |
| **32 ms gliding, nothing below 600 Hz** | **19%** | **1%** | **1.0 dB** | **0.50** | 14 / 18 / 27 | 58 / 76 / 95 |

- **Faster doesn't hide it on these numbers.** The energy moves further from the pitch: first a
  stronger second pitch, then breath and roughness. Only listening can say which is less annoying.
- **Faster also costs bits.** The energy per bit is unchanged, but the receiver has more trouble lining
  up. With a change on every pitch pulse this reader couldn't lock at all; a better one might.
- **Leaving the harmonics below 600 Hz alone helps most** for the bits it costs, about a third to
  almost a half.
- "Own pitch" is without tuning error or filters, as in the second table of this file.

## Against pull request 226

Jeff found the 32 ms versions with nothing marked below 600 Hz reasonable and asked how they compare
with pull request 226 (`dqpsk_split`, 600 to 2700 Hz, with a +6 dB per octave treble lift). Both mark the
same harmonics with 2 bits per 32 ms. They differ in what a harmonic is read against: 226 uses
**itself one slot ago**, this file's version **the harmonic below it in the same slot**.

Told the pitch, timing and tuning, white noise only (`tremolo.py`), bit/s at 0 / 3 / 6 dB:

| | As spoken | With 226's treble lift | PESQ drop, with lift |
|---|---|---|---|
| 226, read slot against slot | 28 / 37 / 48 | 35 / 46 / 59 | 0.36 |
| 32 ms, nothing below 600 Hz, absolute phase | 58 / 76 / 95 | 74 / 93 / 113 | 0.49 |

226's own table says 29 / 39 / 50 with the lift. Ours is a little kinder to it; the reader differs.

Receiver finds everything itself, crystal filter at both ends, 20 Hz off tune (`onair.py`, the same
marked audio read both ways, two references at 600 Hz and up):

| | Clean tracker | Clean tracker, lift | 226's tracker | 226's tracker, lift | The last, with mild fading |
|---|---|---|---|---|---|
| Against the harmonic below | 13 / 20 / 28 | 17 / 24 / 32 | 12 / 19 / 31 | 17 / 23 / 34 | 7 / 12 / 16 |
| Against itself a slot ago (226's way) | 6 / 9 / 13 | 8 / 11 / 18 | 5 / 10 / 14 | 7 / 11 / 18 | 5 / 8 / 9 |

- **The treble lift is worth keeping:** 3 to 5 bit/s at 0 to 6 dB for the version read against the harmonic below.
- **226's pitch tracker made no clear difference here**, though it finds more of the voice.
- 226 has no reader that finds the pitch itself. A first one for its exact layout, with its unmarked lows as
  references (`pr226.py`), gets 4 / 6 / 10 with the lift, so the 8 / 11 / 18 above is the kinder figure for
  it. A better reader could raise either form.
- Mild fading is one run with one seed (`watterson_good`).

Jeff picked the first row's reading, on top of 226. It is layout version 2 in `MODULATION.md`, and C3's
Mode H; its own numbers are in `RESULTS.md`.
Settings: `SCHEMES=3b LOW=600 PLOW=600`, and `DQ=600` for 226 in `tremolo.py`.

## What idea 3b would change

| Where | Change |
|---|---|
| SPEC.md | Section 2's rule that tuning error cancels would go; coded between neighbours, the carrier phase still does. The C3 gate on PESQ would move from 0.25 to about 1.0; STOI still passes. |
| `contracts/` | `WmSlotTx` and `WmSlotRx` hold 4 bits a slot. This needs up to about 50, and the number changes with the pitch. That is a new contract version. |
| MODULATION.md | Layout version 2: harmonic `k` from 300 to 2700 Hz is set to one of four angles from its neighbour below, against the pitch phase, and two low harmonics clear of the filter edge are references. |
| C2 | A code position belongs to a slot **and a harmonic**, so that a misjudged pitch loses bits without shifting the rest. About 35% of raw bits are wrong, so the rate has to be near 1/10, not 1/2, with soft values doing the work. |
| C5 | A new reader: find the tuning error, track the pitch, then the phase of the pitch pulse, slot by slot (`onair.py` does all of it, slowly and not as the audio arrives). |
