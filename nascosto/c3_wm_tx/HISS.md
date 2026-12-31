# The hiss: bits between and under the words (C3 sends, C5 reads)

A second carrier beside Mode H, version 1. Jeff chose its sound on 2026-12-29 after four rounds of listening,
for weak signals: at 0 dB it carries about three times what Mode H does, and the receiver needs no pitch for it.

It is 75 faint tones whose loudness follows the voice. Known symbols among the data give the receiver the
tuning, the carrier phase and the filters' bend. `hiss.py` sends it, `hiss_reader.py` reads it.

## What a receiver may rely on

**Tones.** Tone `i`, 0 to 74, is at `(11 + i) * 31.25 Hz`: 343.75 to 2656.25 Hz.

**Symbols.** Slots are those of `MODULATION.md`: 512 samples at 16 kHz. In slot `j`, tone `i` sends one complex
symbol `s` as

    amplitude * Re( s w(n - n0) exp(2 pi i_ (11 + i) n / 512) ),   n0 = 512 j + ((316 i) mod 512)

with `n` the sample number from the start of slot 0 and `i_` the imaginary unit. `w` is 768 samples long: a quarter sine up over 256,
256 at one, a quarter sine down over 256. A tone's symbols overlap by 256 samples at constant power, and the
tones change at different times. Both matter to the ear: when all tones changed together the hiss sounded like DMR.

**Pattern.** Every symbol is turned by a known number of quarter turns, `TURNS[j mod 64][i]`. The table is filled row by
row from xorshift32 (shifts 13, 17, 5) started at `0x4E415343`, taking the top two bits after each step. It repeats every 64
slots, 2.048 s. Its first values are 3 1 0 1 2 3 2 2.

**Known cells.** Where `(i + 2 (j mod 64)) mod 5 = 0`, the symbol is 1 before the turn: 15 tones in every slot.

**Data.** The other 60 tones carry two bits each, lowest tone first: `(+-1 +- i_) / sqrt(2)`, plus for a 1. The first bit is the
real part. That is 120 bits a slot, 3750 a second. Most of them are lost: see below.

**Loudness follows the voice's own level**, so a receiver can guess it from what it hears, and should trust loud
moments more. Under speech the tones below 1000 Hz are 30 dB down, and those above 1300 Hz at full strength.

## What a receiver must not rely on

The exact loudness. It is the sender's choice and may change without a new version. Today, with the talker's mean level
as 0 dB (`hiss.py`):

| The voice | The hiss |
|---|---|
| louder than +2 dB | 8 dB under it, moment by moment |
| -8 dB and below | 26 dB under it, and in between in proportion |
| a pause, at least 80 ms from any word | 16 dB under the mean level, on all tones |

After 2 s without speech the mean level sinks by 3 dB a second, so a long silence goes quiet.

## Reading it

1. Take off a trial tuning error and correlate every symbol with its tone. Undo `TURNS`.
2. **Tuning:** the known cells add up in step across the band and over seconds only at the right tuning. The steps
   of 31.25 Hz can't be mistaken for each other, because the pattern differs from tone to tone.
3. **Filters:** one delay and one bend, from the known cells of the whole passage.
4. **Carrier phase:** the known cells again, over about 2 s. In fading, let it differ along the band.
5. **Soft values:** real and imaginary part, weighed by the hiss expected there and by one over static plus voice in that cell.

Tuning found this way is good to 0.1 Hz and also serves Mode H. The reader here is told where slot 0 starts and how loud
the static is. The known cells can give the start as well, but that isn't built.

## What C2 and C5 need

Contract version 3 carries the hiss beside the slots there were, so one slot of the grid can have both:

| | Sender | Receiver |
|---|---|---|
| Mode A, B or H | `WmSlotTx` | `WmSlotRx` |
| The hiss | `HissSlotTx`: 120 bits | `HissSlotRx`: 120 LLRs, tuning, SNR |

C3 takes them with `embed(..., hiss=slots)`. C2's side is `HissTransport`, C5's `HissDemodulator`. LLRs are in 1/64 nat,
finer than the 1/16 of `WmSlotRx`, because most hiss bits are worth only a few hundredths of a nat.

For C5: `hiss_reader.slots(*read(...), ...)` makes `HissSlotRx` for whole clips, and `python -m nascosto.c3_wm_tx.hiss_reader` prints
the bits left, the figures to match. What it is told and C5 has to find: where the slots start, which of the 64 rows of
the pattern comes first, and how loud the static is.

For C2: at 0 dB each bit sent is worth about 1/80 of a bit on these clips, so a code has to spread each bit over a hundred or more, by a low rate,
repetition or both. The hiss is uneven, strong in loud speech and nearly gone in quiet speech, so spread over as many seconds as the delay
allows. RESULTS.md has figures.
