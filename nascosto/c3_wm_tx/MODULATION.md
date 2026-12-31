# How Nascosto puts bits into phase (C3 sends, C5 reads)

This is the air interface between `c3_wm_tx` and `c5_wm_rx`. The frozen contracts say what a slot
holds; this file says what it looks like in the audio. It starts from `watermark/harmonic.py` and
differs from it in three places, listed at the end.

There are two layouts, and the number of bits in a slot says which one it has:

| Layout | Mode | `n_bits` | What carries bits |
|---|---|---|---|
| Version 1 | A, B | 4, 2 | Odd harmonics, each against the two beside it. Most of this file. |
| Version 2 | H | 48 | Every harmonic from 600 to 2700 Hz, against the one below it. [Next section](#layout-version-2). |

The hiss, a second carrier that can go on top of any of them, has its own page: [HISS.md](HISS.md).

Jeff picked version 2 on 2026-12-28. Version 1 stays readable. Anything a receiver may rely on changes
only with a new version number.

## Layout version 2

Slots, the slot grid, the pitch track and the rules for uncertain voicing are those of version 1,
below. What differs is what a slot holds.

**What the sender does.** Let `Phi(t)` be the sender's running pitch phase and `psi_k` the phase of
harmonic `k` against `k Phi(t)`, at the middle of the slot. `f` is the median pitch over the slot, and
`k0` the lowest harmonic with `k f >= 600 Hz`.

| Harmonics | Phase |
|---|---|
| below `k0` | as spoken |
| `k0`, `k0 + 1` (the references) | `psi = 0` |
| `k0 + 2` and up, while `k f <= 2700 Hz` | two bits each: `psi_k = psi_{k-1} + step` |

`step` is a quarter turn times 0 to 3, by the two bits below. The first data harmonic, `k0 + 2`, gets
45 degrees more, so all data harmonics stand on 45, 135, 225 or 315 degrees and the references don't.

| First bit, second bit | 1, 1 | 0, 1 | 0, 0 | 1, 0 |
|---|---|---|---|---|
| `step`, degrees | 0 | 90 | 180 | 270 |

Every pitch the tracker can report leaves room for at least three data harmonics.

**Which bits.** A slot holds 48 bits. Harmonic `k` carries

    first bit = 2 (k mod 24),   second bit = 2 (k mod 24) + 1

A position belongs to a harmonic number and not to a count from `k0`, so a pitch read a little
differently at the two ends never shifts the others. Most positions are not sent: a slot has about 20
data harmonics (40 bits) at 100 Hz, 13 at 150 Hz, 9 at 200 Hz and 6 at 250 Hz. The receiver gives the
rest `llr = 0`, and C2 should treat them as erased. Below about 80 Hz, `k` and `k + 24` can both be
there; they carry the same bits, so add their soft values.

**Reading it.** With the pitch phase taken off, and lined up slot by slot as below,

    u_k = z_k conj(z_{k-1}),  turned on by 45 degrees unless k - 1 is a reference
    first bit: llr follows Re u_k     second bit: llr follows Im u_k     (positive favours 1)

`layout.py` has all of this as code: `angles_v2` for the sender, `soft_v2` and `bits_v2` for the reader.

**What cancels, and what the receiver has to find.**

- **Carrier phase cancels**, and a filter's phase bend nearly does, since neighbours are one pitch apart.
- **Pulse phase does not.** If the receiver's `Phi` is off by `theta`, every `u_k` turns by `theta`. It has
  to be found in each slot: the two references give it directly, and all data harmonics standing on the
  45 degree points sharpen it. It moves slowly from slot to slot, as the pitch error says. A shift by a
  quarter turn looks the same on data harmonics alone, so only the references settle it.
- **Tuning error** has to be found first. The part left over turns the carrier phase, which cancels, but
  an error of one whole pitch step miscounts `k`.
- **One harmonic at the edge:** when the two ends disagree on `k0`, the harmonic after the references is
  read wrong and the one before is missed. The others are not affected.
- `race/onair.py` finds all of it blind over C4's channel, for whole clips. It is slow and a test bench,
  but every step is there.

**Treble lift.** In Mode H the sender lifts the treble of its voice before marking it
(`lift.TrebleLift`): 6 dB per octave between 550 and 2600 Hz. It changes no phase rule. A receiver that
judges the voice's own colour (C5's `AnalogCue`) hears the lifted voice, and `lift.gain_db(f)` says how
much to take off.

**What must not be relied on.** The glide between slot middles, as in version 1. And the voice below
600 Hz: it is not marked, but its phase against `Phi` is the talker's own.

# Layout version 1

## What the receiver may rely on

**Slots.** Slot `j` covers samples `[512 j, 512 (j+1))` at 16 kHz, counted from the first sample
given to the embedder. The grid is fixed: a pause never moves it, and bits belong to a slot index,
so a slot that is missed or misread never shifts the ones after it. The receiver doesn't know where
the grid starts; it has to find the offset (modulo 512 samples) from the marks, and C2's framing
settles the rest.

**The quantity that carries a bit.** Let `z_k` be harmonic `k` of the talker's pitch, moved down to
0 Hz with one common phase track (`exp(-i k Phi(t))`, `Phi` the running phase of `f0`). Then

    D_k = arg( z_{k+1} z_{k-1} / z_k^2 ) = psi_{k+1} - 2 psi_k + psi_{k-1}

SPEC.md section 2 writes the half of this. Use the form above: phases are only known modulo 360
degrees, so half of a sum of two of them has two possible values 180 degrees apart, and that is
exactly the distance between a 0 and a 1. `D_k` has no such ambiguity, and it cancels carrier
phase, tuning error and plain delay just the same.

**Bit to phase.**

| Bit | `D_k` at the middle of the slot | `cos D_k` | Sign of `llr` |
|---|---|---|---|
| 0 | 0 degrees | +1 | negative |
| 1 | 180 degrees | -1 | positive |

`llr > 0` favours bit 1 in `WmSlotRx`, so `llr` follows **minus** the real part of the summed
`z_{k+1} z_{k-1} conj(z_k)^2`. (`watermark/` uses the opposite sign, positive for 0.)

**Which harmonics carry which bit.** With `f` the median pitch over the slot, a harmonic `k` is a
carrier when it is odd, `k >= 3`, and `lo <= k f <= hi`. Its bit is fixed by `k` alone:

    bit index = ((k - 1) / 2) mod n_bits

| Mode | `n_bits` | Band (`lo`, `hi`) | Bit of k = 3, 5, 7, 9, 11, 13 ... |
|---|---|---|---|
| A | 4 | 500, 2600 Hz | 1, 2, 3, 0, 1, 2 ... |
| B | 2 | 900, 2000 Hz | 1, 0, 1, 0, 1, 0 ... |

Every carrier of a bit is set to the same `D_k`, so the receiver adds them up.

- At 100 Hz, Mode A has 11 carriers, two or three to a bit. At 200 Hz it has 6.
- Above about 289 Hz, `k = 9` leaves the band and bit 0 has no carrier. Mode B runs out above
  400 Hz. A bit with no carrier is not sent: give it `llr = 0`.
- A small difference in `f` between the two ends only moves a carrier at the band edge in or out.
  It never moves a carrier to another bit.

**Reference partials.** Even harmonics are never touched. `k - 1` and `k + 1` are the references
for `k`, and each even harmonic serves two carriers. Even `k` carries nothing.

**Mode.** One transmission uses one mode throughout, and the receiver is told which
(`bits_per_slot`). A slot with `n_bits = 0` or `voiced = False` is left as it was spoken.

## What the receiver must not rely on

- **Marks between slot middles.** The rotation glides from one slot's angle to the next. The angle
  is right at the middle of a slot and in transit near its ends, so weight the middle: the middle
  half of the slot, or a window that fades towards its ends. The shape of the glide may change
  without a new layout version.
- **The size or direction of the rotation.** `z_k` turned by an angle and by that angle plus 180
  degrees gives the same `D_k`. The sender picks whichever is nearer to where that harmonic
  already is.
- **Every voiced slot being marked.** See the next section.

## Slots where voicing or pitch is uncertain

The sender marks a slot only when all of this holds for the whole slot:

1. The speech is voiced in the full band and after a 300 to 2700 Hz filter, which is what a
   receiver hears.
2. The two pitch tracks agree within 3%. The pitch used is the filtered one.
3. The slot it was handed has `voiced = True` and `n_bits > 0`.

Otherwise the audio passes through unchanged. There is no flag in the audio for this, so:

- `PitchPhaseEmbedder.voiced_mask(pcm)` returns condition 1 and 2 per slot. C2 should be given that
  mask, so that a coded bit is never spent on a slot C3 can't mark.
- A receiver will still see some slots as voiced that carry nothing. Natural speech leans towards
  `D_k = 0`, so such a slot reads as weak zeros and not as noise. C2's whitening keeps that from
  adding up to a valid frame, and C5 should let low confidence shrink the `llr`.

## Notes for the receiver

- **Pitch.** `pitch.PitchTracker(300, 2700)` is what the sender marks against. A receiver that uses
  the same tracker on clean audio reads 1% of bits wrong; sotto's encoder tracker, which makes
  different mistakes, read 2 to 3% wrong. It has not been tried in noise, and it assumes no tuning
  error.
- **Noise.** Weak carriers near 2 kHz go under first. RESULTS.md has the bit errors to expect with
  perfect pitch and tuning.
- **Tuning error.** Partial `k` lands at `k f + df`. Moving by `k f + df` or by `k f` gives the same
  `D_k` as long as `df` stays inside the low-pass filter; with a 30 Hz filter and `df` up to 80 Hz
  it doesn't, so `df` has to be found first.
- **Counting harmonics.** `(f, df)` and `(f, df - f)` describe the same partials with `k` off by
  one. For a low voice both can fall inside +/-80 Hz. Only odd `k` is pulled to 0 or 180 degrees,
  so the count that makes `D_k` line up on odd `k` is the right one. An error of two would need
  `df` to be out by `2 f`, which +/-80 Hz allows only for a pitch below 80 Hz.
- **Filter phase.** A filter's delay cancels. Its phase curvature stays and turns `D_k` by an amount
  that depends on frequency, not on the bit, so estimate it per frequency (as
  `watermark/harmonic.py` `equalizer()` does), before adding the carriers of a bit together.
- **Timing polarity.** Squaring removes the bit and leaves a 180 degree ambiguity. The slope across
  frequency is smooth, and C2 can test both signs.

## Where version 1 differs from `watermark/harmonic.py`

1. **Carriers are dealt out by harmonic number, not by frequency band.** The watermark cuts the band
   into four frequency ranges, one per bit. At 250 Hz one of those ranges holds no odd harmonic, so
   that bit was never sent. Dealing them out also spreads each bit over the band, so one weak
   stretch of spectrum doesn't take a whole bit with it.
2. **The rotation takes the short way round.** The watermark always turns a harmonic by at most 90
   degrees from the original, so neighbouring slots can be almost 180 degrees apart. Here each slot
   moves at most 90 degrees from the previous slot. In a long vowel the total can therefore pass
   90 degrees from the original, which SPEC.md's table rules out.
3. **The glide between slots is longer**: the whole way from one slot's middle to the next (32 ms),
   where the watermark blends over 8 ms.

The first two were tried one at a time with the watermark's own code and pitch tracker, over the
eight corpus clips in Mode A (narrowband PESQ against the original; a perfect copy scores 4.55):

| | PESQ, mean | Clean bit errors | Marked bits read |
|---|---|---|---|
| `watermark/harmonic.py` as it stands | 4.04 | 1.8% | 92% |
| with change 1 | 4.04 | 1.6% | 96% |
| with change 2 | 4.11 | 2.2% | 90% |
| with all three | 4.37 | 2.0% | 96% |

C3 as built also has its own pitch tracker (`pitch.py`). RESULTS.md has its numbers.
