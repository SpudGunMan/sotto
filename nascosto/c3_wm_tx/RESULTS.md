# C3 against its gate

This is layout version 1, Modes A and B, down to [Mode H](#mode-h-layout-version-2).

Measured 2026-12-28 over all eight clips of `data/corpus_manifest.json` (about 98 s), each with
three random bit patterns; a clip's numbers are the average of its three. Make it again with `python -m nascosto.c3_wm_tx.measure --noise`
(needs pesq and pystoi, and soundfile or ffmpeg for the FLACs).

| Gate (SPEC.md, clean audio) | Limit | Mode A (4 bits) | Mode B (2 bits) | |
|---|---|---|---|---|
| STOI drop | 0.015 | 0.002, worst clip 0.003 | 0.001 | pass |
| PESQ drop, narrowband | 0.25 | 0.18, worst clip 0.22 | 0.08, worst clip 0.13 | pass |
| PAPR change | +0.5 dB | -0.56 dB, worst clip +0.22 | -0.46 dB, worst clip +0.01 | pass |
| Raw bit errors, loopback | 2% | 1.1%, worst clip 2.2% | 1.0%, worst clip 2.0% | pass |
| WER change | +0.5 points | not measured | not measured | open |

- **WER is open.** It needs Whisper weights, which come from huggingface.co, and the machine this was
  built on can't reach that site. C7's evaluator can score it wherever the weights are at hand. Seven
  of the eight clips have LibriSpeech text (pull request 221), 239 words in all, so one wrong word
  moves WER by 0.4 points. The gate allows one more wrong word at most, so these clips can't settle
  it. A set of 2,000 words or more could.
- **PESQ hears little of phase**, which is all C3 changes. The number says the spectrum is intact.
  Whether the voice sounds natural needs ears: `measure --listen DIR` writes the pairs.
- **Wideband PESQ** isn't in the gate. Mode A drops 0.21 on average, and 0.26 on two female clips.
- **The loopback reader** finds the pitch by itself from the marked audio but is told where the slots
  start, and there is no channel in between. Blind timing and tuning error are C5's.

## Mode A

| Clip | PESQ drop (nb) | PESQ drop (wb) | STOI drop | PAPR change, dB | Bit errors | Marked bits read | Bits/s sent |
|---|---|---|---|---|---|---|---|
| female_libri198 | 0.18 | 0.21 | 0.002 | -1.21 | 1.9% | 92% | 56 |
| libri_2428_m | 0.18 | 0.22 | 0.002 | -1.49 | 0.2% | 98% | 46 |
| libri_251_m | 0.15 | 0.16 | 0.001 | -0.31 | 0.3% | 99% | 40 |
| libri_3081_f | 0.22 | 0.26 | 0.002 | +0.02 | 0.6% | 97% | 51 |
| libri_3536_f | 0.22 | 0.26 | 0.002 | -1.48 | 2.2% | 95% | 59 |
| libri_6313_f | 0.18 | 0.22 | 0.003 | +0.02 | 1.7% | 95% | 47 |
| libri_652_m | 0.14 | 0.15 | 0.001 | -0.20 | 0.4% | 96% | 25 |
| libri_777_m | 0.15 | 0.17 | 0.002 | +0.22 | 0.7% | 97% | 35 |
| **All** | 0.18 | 0.21 | 0.002 | -0.56 | 1.1% | 96% | 45 |

Of the slots the reader took as voiced, 9% carried nothing.

## Mode B

| Clip | PESQ drop (nb) | PESQ drop (wb) | STOI drop | PAPR change, dB | Bit errors | Marked bits read | Bits/s sent |
|---|---|---|---|---|---|---|---|
| female_libri198 | 0.09 | 0.10 | 0.001 | -0.94 | 2.0% | 98% | 28 |
| libri_2428_m | 0.08 | 0.09 | 0.001 | -1.46 | 0.1% | 99% | 23 |
| libri_251_m | 0.05 | 0.05 | 0.001 | +0.01 | 0.0% | 98% | 20 |
| libri_3081_f | 0.10 | 0.11 | 0.001 | +0.01 | 1.0% | 99% | 26 |
| libri_3536_f | 0.13 | 0.15 | 0.001 | -0.41 | 1.5% | 97% | 30 |
| libri_6313_f | 0.07 | 0.08 | 0.001 | -0.16 | 1.7% | 98% | 23 |
| libri_652_m | 0.07 | 0.07 | 0.001 | -0.33 | 0.2% | 96% | 12 |
| libri_777_m | 0.03 | 0.04 | 0.001 | -0.36 | 0.6% | 98% | 18 |
| **All** | 0.08 | 0.09 | 0.001 | -0.46 | 1.0% | 98% | 22 |

Of the slots the reader took as voiced, 9% carried nothing.

## How many bits there are

SPEC.md section 2 plans on 45 to 60% of slots being voiced, which gives 55 to 75 bit/s in Mode A.
On these clips C3 can safely mark 36%, which gives **45 bit/s in Mode A and 22 in Mode B**, before
error correction, and from 25 to 59 bit/s between talkers. A looser voicing
threshold marked 38% of slots, but then more of what the reader took as voiced carried nothing (14%
against 9%).

## What noise leaves

The same marked clips in white noise, through a 300 to 2700 Hz filter. The reader is given the
sender's own pitch, the slot grid and exact tuning, so pitch, timing and tuning errors, which C5 will have, play no
part. A better way of reading weak harmonics could still beat it. SNR is over the whole clip, pauses included. The capacity
columns come from how trustworthy each soft value turned out to be.

| SNR in 2.4 kHz | Mode A: bit errors | Mode A: most a perfect code could carry | Mode B: bit errors | Mode B: most a perfect code could carry |
|---|---|---|---|---|
| none | 2% | 41 bit/s | 1% | 21 bit/s |
| 20 dB | 11% | 32 bit/s | 13% | 15 bit/s |
| 10 dB | 21% | 21 bit/s | 23% | 10 bit/s |
| 6 dB | 26% | 17 bit/s | 30% | 7 bit/s |
| 3 dB | 29% | 13 bit/s | 33% | 5 bit/s |
| 0 dB | 33% | 10 bit/s | 36% | 4 bit/s |

- C5's gate asks for at most 12% raw errors at +3 dB and 20% at 0 dB. With perfect pitch and tuning
  this reads 29% and 33% over all marked bits. A receiver can lower its number by erasing weak
  bits, which leaves fewer of them.
- At 0 dB about 10 bit/s could get through with a perfect code, against the 38 to 52 bit/s SPEC.md
  plans for phonemes. On these clips the spectrum near 2 kHz is on average 13 dB below that near 500 Hz
  (3 to 22 dB between talkers), and each reading of `D_k` needs three weak harmonics at once.
- **A wider Mode B would be stronger.** Two bits spread over Mode A's 500 to 2600 Hz instead of 900
  to 2000 read 21% wrong at +3 dB where Mode B reads 33%, and carried about 10 bit/s against 5. The
  PESQ drop was 0.18, inside the gate. That was a one-off trial; it needs a change to SPEC.md's
  Mode B band, so it isn't built.

## Mode H (layout version 2)

Jeff chose this design by ear and by bit rate on 2026-12-28, knowing that it costs voice quality. It
misses two limits of the gate above, which was written for Mode A. The voice is scored against itself
with the treble already lifted. Make it again with `measure --mode H --noise`.

| Gate | Limit | Mode H (48 places, about 20 to 40 sent) | |
|---|---|---|---|
| STOI drop | 0.015 | 0.006, worst clip 0.009 | pass |
| PESQ drop, narrowband | 0.25 | 0.39, worst clip 0.60 | **over** |
| PAPR change from marking | +0.5 dB | -0.35 dB, worst clip +0.33 | pass |
| Raw bit errors, loopback | 2% | 4.8%, worst clip 6.8% | **over** |
| WER change | +0.5 points | not measured | open |

- **The bit errors are not all the reader's.** Told the sender's own pitch it still reads 3% wrong: a
  weak harmonic beside a strong one doesn't always settle within a slot. A code that is built for 35 to
  40% errors in noise won't notice.
- **It sends 240 bit/s raw** (164 to 358 between talkers), before error correction. The loopback reader
  finds 91% of them.

What a perfect code could carry, over C4's channel: crystal filters at both ends, and a receiver that
finds the tuning, the pitch and the pulse phase by itself (`race/onair.py`, `SCHEMES=v2 LOW=600 PLOW=600`,
`PRE=1` for the lift). It is told where the slots start and how loud the noise is.

| | 0 dB | 3 dB | 6 dB |
|---|---|---|---|
| 20 Hz off tune | 17 | 24 | 33 bit/s |
| 20 Hz off tune, pull request 226's pitch tracker | 17 | 27 | 38 bit/s |
| 60 Hz off tune, the other way | 14 | 17 | 35 bit/s |
| 20 Hz off tune, no treble lift | 11 | 19 | 28 bit/s |
| 20 Hz off tune, mild fading (`watterson_good`) | 10 | 13 | 18 bit/s |

One bit pattern and one noise seed each, so a few bit/s either way mean nothing.

**The treble lift isn't free.** At the same average power it adds about 5 bit/s. But it raises the
voice's peaks against its average by about 1 to 2 dB inside the SSB band, and a transmitter without a
speech processor is limited by its peaks. At -2 dB with the lift this carries 10 bit/s, against 11 at 0 dB without. So the
lift pays where a processor or compressor evens out the peaks, and gives nothing where none does.

## The hiss (HISS.md)

Jeff chose this one by ear on 2026-12-29, "stronger" of two, for weak signals. It goes on top of Mode H.
What a perfect code could carry over C4's channel, crystal filters at both ends; the receiver finds the tuning, phase and
filters itself and is told where the slots start and how loud the noise is (`python -m nascosto.c3_wm_tx.hiss_reader`):

| Bit/s | -6 dB | -3 dB | 0 dB | 3 dB |
|---|---|---|---|---|
| Mode H alone, 20 Hz off tune | 3 | 9 | 19 | 27 |
| Mode H under the hiss | 2 | 8 | 13 | 18 |
| **The hiss** | **16** | **28** | **47** | **69** |
| **Both** | **18** | **36** | **60** | **87** |
| The hiss, 60 Hz off tune, the other way | 16 | 29 | 45 | 64 |
| The hiss, mild fading (`watterson_good`) | 10 | 19 | 31 | 46 |
| The hiss, moderate fading (`watterson_mod`) | 4 | 16 | 27 | 40 |

At -6 dB in moderate fading one clip in eight or more loses the tuning.

Real data, with a simple code (rate 1/4, constraint length 9, repeated over 2 s): blocks that arrive without an error, of 82.

| Data rate | -6 dB | -3 dB | 0 dB | 3 dB |
|---|---|---|---|---|
| 10 bit/s | 67% | 87% | 94% | 98% |
| 20 bit/s | 22% | 56% | 85% | 93% |
| 30 bit/s | 7% | 29% | 59% | 80% |
| 10 bit/s, mild fading | 28% | 52% | 70% | 85% |

Two seconds is short for it: a block that falls on quiet speech gets little hiss. Longer blocks should do better.

**What it costs.** Against the lifted voice, on a strong signal: PESQ drops 1.9 with Mode H and the hiss, 0.4 with Mode H alone, and
extended STOI is 0.93 against 0.99. The hiss's mean power is 11 dB under the voice, and the peak-to-average ratio rises by 0.4 dB.
Both PESQ and STOI are over C3's gate, which was written for Mode A. The hiss adds no delay: it needs 129 ms of the voice ahead, and Mode H
already waits longer. With it the Python runs about four times faster than real time here, against six without.

One bit pattern per clip and one noise seed for the first table, so a few bit/s either way mean nothing.

## Cost

The delay is 180 ms at most (`StreamingEmbedder.DELAY`): 60 ms of it is the pitch tracker waiting to
be sure, and most of the rest is the slot being marked and the one after it. On one desktop core the
Python runs about ten times faster than real time.

## Where C3 departs from SPEC.md

- SPEC.md limits the rotation to 90 degrees from the original. C3 limits it to 90 degrees from one
  slot to the next, so in a long vowel it can add up to more. In the watermark's own code that
  raised PESQ from 4.04 to 4.11, and it is what makes the longer glide smooth.
- SPEC.md writes `D_k` with halves of the neighbours' phases. MODULATION.md says why C3 uses the
  whole form.
