# C2 on the hiss and Mode H

`HissFec` carries payload bytes over C3's hiss (contract version 3) and, as extra copies of the same bits, over Mode
H's 48-bit slots. It implements `HissTransport`, and `FecTransport` for 48 bits a slot. Modes A and B stay with
`SlotFec` ([README.md](README.md)).

```python
from nascosto.c2_fec import HissConfig, HissDecoder, HissFec
fec = HissFec()                                     # both ends need the same block_bytes, span and crc_bits
room = fec.hiss_capacity_bytes(n_slots)
hiss = fec.encode_hiss(payload[:room], n_slots)     # raises PayloadTooLong when it doesn't fit
modeh = fec.encode_slots(payload[:room], mask)      # the same blocks for Mode H; mask: C3's voiced_mask(pcm)
marked = PitchPhaseEmbedder().embed(pcm, modeh, hiss=hiss)

rx = WmReceiver()                                   # C5
hiss_rx, (modeh_rx, cues) = rx.demodulate_hiss(heard), rx.demodulate(heard, bits_per_slot=48)
blocks = fec.decode_hiss(hiss_rx, modeh_rx, rx.last_hiss["pattern_row"])
```

`decode_hiss` works without Mode H's slots and without the pattern row, and `decode_slots` takes Mode H's slots alone. `HissDecoder` is the same receiver a few slots at a time. It keeps one block of slots in memory.

## Results in short

- **At 0 dB, 95% of blocks arrive with both carriers read,** and 93% with the hiss alone, at the default layout: 8 bytes
  every 4.1 s, 15.6 bit/s. At -3 dB it is 82% and 69%, at -6 dB 41% and 27%.
- **It works through C5,** which finds the slots, tuning and static by itself: 93% at 0 dB, 78% at -3 dB, 29% at -6 dB.
- **Slower layouts reach lower.** 8 bytes every 6.1 s (10.4 bit/s) get 97% through at -3 dB, and every 8.2 s (7.8 bit/s)
  94% at -6 dB.
- **Fading costs 5 to 6 dB:** at 0 dB the default gets 52% through mild fading and 56% through moderate.
- **False alarms:** none in 192,000 blocks' worth of plain speech and static, so under 1.6 in 100,000. SPEC.md asks for 1 in 10,000.
- **It is less than C1 needs.** Phonemes take 40 to 67 bit/s. This gives 8 to 21.
- **The wait is the block:** 2 to 8 s. Shorter blocks at the same bit rate fail on quiet speech, where the hiss is nearly gone.

## How it works

- **Blocks.** The hiss is in every slot, voiced or not, so a block always takes `span` slots and the next follows at
  once. 8 payload bytes and a CRC-16. The number of filling bytes in a message's last block is XORed into the CRC.
- **Code.** A polar code with 512 coded bits, decoded with a list of 32 and the CRC to choose (`polar.py`). `conv.py`'s
  code gets 90%, 71% and 27% of the same blocks through at 0, -3 and -6 dB, against 95%, 82% and 41%. On plain
  white noise the polar code needs 1.7 dB less for 5% loss.
- **Slot map.** A slot offers 168 places: the hiss's 120 bits in C3's order, then Mode H's 48. Counting places from the
  start of the block, place `p` holds coded bit `317 p mod 512`. Each coded bit is thus sent 30 times on the hiss, spread
  over all tones and the whole block, and up to 12 times on Mode H. The receiver adds up the soft values of all it heard.
  A carrier or slot that isn't there adds nothing and shifts nothing.
- **Whitening.** Each place is XORed with a bit of xorshift32 (13, 17, 5) seeded with `0x4E415346`, 32 bits a step, highest first,
  starting again with each block. It doesn't repeat inside a block. So a block read half its length off is noise,
  though the copies of its bits would line up.
- **Finding blocks.** There is no sync word. C5 knows the sender's slot number modulo 64 from the hiss's pattern
  (`pattern_row`), so a block can start only at every 64th slot, or every 32nd for spans like 96, and the receiver tries
  those. Without the pattern row, or with Mode H alone, it tries every slot and asks for a clearer fit.
- **Believing them.** A CRC pass must also fit what was heard better than chance would (`framing.surprise`). Noise that passes
  the CRC scores 11 bits below that line, give or take 3. A block that follows an accepted one at the right distance may be
  6 bits below it.

**What C2 relies on.** Mode H's slots must be numbered like the hiss's; C5 does that when it finds the same slot grid for both. Soft
values must be to scale between the two carriers and from slot to slot. C2 takes the hiss's as 1/64 nat and Mode H's as
1/16, as C5 gives them, and brings both to nats before it adds them. Mode H's count at 0.6 of their word (`voiced_trust`), which is
what they turned out to be worth.

`block_idx` is right if the receiver joined during the message's first block. If it joined later, all numbers are too low by the same amount.

## Blocks received, by layout

Share of blocks that arrive, the 8 corpus clips counting alike. Crystal filters, 20 Hz off tune. The noise is C4's, in 2.4 kHz over the
whole clip. "Both" reads the hiss and Mode H, both of which are always sent. Random marks went through the channel once per level, and every
layout was tried on what was heard, starting at every fourth slot. Neighbouring tries share most of their slots, so a figure is good to a few percent.

### No fading

| Payload | Block takes | bit/s sent | Read | -6 dB | -3 dB | 0 dB | 3 dB |
|---|---|---|---|---|---|---|---|
| 4 bytes | 2.0 s | 15.6 | both | 40% | 69% | 88% | 96% |
| 4 bytes | 2.0 s | 15.6 | hiss | 26% | 57% | 84% | 93% |
| 4 bytes | 2.0 s | 15.6 | Mode H | 1% | 6% | 18% | 32% |
| 4 bytes | 3.1 s | 10.4 | both | 62% | 90% | 99% | 100% |
| 4 bytes | 3.1 s | 10.4 | hiss | 50% (1 wrong) | 86% | 97% | 99% |
| 4 bytes | 3.1 s | 10.4 | Mode H | 4% | 14% | 37% | 54% |
| 4 bytes | 4.1 s | 7.8 | both | 81% | 97% | 100% | 100% |
| 4 bytes | 4.1 s | 7.8 | hiss | 73% | 95% | 99% | 100% |
| 4 bytes | 4.1 s | 7.8 | Mode H | 7% | 25% | 52% | 69% |
| 8 bytes | 3.1 s | 20.8 | both | 22% | 64% | 86% | 97% |
| 8 bytes | 3.1 s | 20.8 | hiss | 12% | 43% | 80% (1 wrong) | 94% |
| 8 bytes | 3.1 s | 20.8 | Mode H | 0% | 2% | 8% | 19% |
| 8 bytes | 4.1 s | 15.6 | both | 41% | 82% | 95% | 99% |
| 8 bytes | 4.1 s | 15.6 | hiss | 27% | 69% | 93% | 98% |
| 8 bytes | 4.1 s | 15.6 | Mode H | 0% | 6% | 17% (1 wrong) | 35% |
| 8 bytes | 6.1 s | 10.4 | both | 76% | 97% | 100% | 100% |
| 8 bytes | 6.1 s | 10.4 | hiss | 62% | 93% | 100% | 100% |
| 8 bytes | 6.1 s | 10.4 | Mode H | 2% (1 wrong) | 16% | 33% (1 wrong) | 55% |
| 8 bytes | 8.2 s | 7.8 | both | 94% | 99% | 100% | 100% |
| 8 bytes | 8.2 s | 7.8 | hiss | 87% | 99% | 100% | 100% |
| 8 bytes | 8.2 s | 7.8 | Mode H | 7% | 25% | 45% | 69% (1 wrong) |
| 16 bytes | 8.2 s | 15.6 | both | 46% | 86% | 98% | 100% |
| 16 bytes | 8.2 s | 15.6 | hiss | 19% | 78% | 94% | 100% |
| 16 bytes | 8.2 s | 15.6 | Mode H | 0% | 2% | 18% | 32% |

### Mild fading (`watterson_good`)

| Payload | Block takes | bit/s sent | Read | -6 dB | -3 dB | 0 dB | 3 dB |
|---|---|---|---|---|---|---|---|
| 4 bytes | 2.0 s | 15.6 | both | 9% | 27% | 49% | 66% |
| 4 bytes | 2.0 s | 15.6 | hiss | 6% | 21% | 39% | 57% (1 wrong) |
| 4 bytes | 3.1 s | 10.4 | both | 17% | 43% | 66% | 82% |
| 4 bytes | 3.1 s | 10.4 | hiss | 11% | 34% | 55% | 74% |
| 4 bytes | 4.1 s | 7.8 | both | 27% | 57% | 78% | 90% |
| 4 bytes | 4.1 s | 7.8 | hiss | 17% | 47% | 69% | 85% |
| 8 bytes | 3.1 s | 20.8 | both | 4% | 19% | 38% | 60% (1 wrong) |
| 8 bytes | 3.1 s | 20.8 | hiss | 2% | 11% | 29% | 48% |
| 8 bytes | 4.1 s | 15.6 | both | 7% | 29% | 52% | 77% |
| 8 bytes | 4.1 s | 15.6 | hiss | 4% | 19% | 42% | 62% |
| 8 bytes | 6.1 s | 10.4 | both | 14% | 48% | 76% | 92% |
| 8 bytes | 6.1 s | 10.4 | hiss | 10% | 34% | 64% | 84% |
| 8 bytes | 8.2 s | 7.8 | both | 23% | 63% | 89% | 98% |
| 8 bytes | 8.2 s | 7.8 | hiss | 15% | 49% | 80% | 96% (1 wrong) |
| 16 bytes | 8.2 s | 15.6 | both | 6% | 23% | 54% | 81% |
| 16 bytes | 8.2 s | 15.6 | hiss | 2% (1 wrong) | 13% | 35% | 67% |

### Moderate fading (`watterson_mod`)

| Payload | Block takes | bit/s sent | Read | -6 dB | -3 dB | 0 dB | 3 dB |
|---|---|---|---|---|---|---|---|
| 4 bytes | 2.0 s | 15.6 | both | 11% | 26% | 47% | 67% |
| 4 bytes | 2.0 s | 15.6 | hiss | 9% | 20% | 37% | 60% |
| 4 bytes | 3.1 s | 10.4 | both | 19% | 42% | 68% | 84% |
| 4 bytes | 3.1 s | 10.4 | hiss | 15% | 31% | 57% | 80% |
| 4 bytes | 4.1 s | 7.8 | both | 29% | 59% | 82% | 93% |
| 4 bytes | 4.1 s | 7.8 | hiss | 22% | 46% | 75% | 91% |
| 8 bytes | 3.1 s | 20.8 | both | 4% | 17% | 38% (1 wrong) | 63% |
| 8 bytes | 3.1 s | 20.8 | hiss | 2% | 13% | 25% (1 wrong) | 52% |
| 8 bytes | 4.1 s | 15.6 | both | 8% | 28% | 56% (1 wrong) | 77% |
| 8 bytes | 4.1 s | 15.6 | hiss | 4% | 20% | 39% | 71% |
| 8 bytes | 6.1 s | 10.4 | both | 17% | 51% | 79% | 95% |
| 8 bytes | 6.1 s | 10.4 | hiss | 10% | 36% | 70% | 92% |
| 8 bytes | 8.2 s | 7.8 | both | 31% | 69% (1 wrong) | 92% | 99% |
| 8 bytes | 8.2 s | 7.8 | hiss | 19% | 55% | 85% | 98% |
| 16 bytes | 8.2 s | 15.6 | both | 1% | 25% (1 wrong) | 61% | 84% |
| 16 bytes | 8.2 s | 15.6 | hiss | 0% | 11% | 43% | 78% |

"Wrong" counts blocks accepted with other bytes than were sent, of roughly 2,000 tries a cell. All are at the easier threshold for a block that is due.

## End to end through C5

Real payloads at the default layout: C3 sends, C4's crystal filters and noise, C5 reads both carriers with nothing told. The
recording starts up to 0.3 s into the message. 20 Hz off tune, each clip played three times.

| SNR | Blocks sent | Both | Hiss alone | Both, pattern row not told | Wrong |
|---|---|---|---|---|---|
| -6 dB | 59 | 17 | 11 | 17 | 0 |
| -3 dB | 59 | 46 | 44 | 44 | 0 |
| 0 dB | 59 | 55 | 55 | 55 | 0 |
| 3 dB | 59 | 59 | 57 | 59 | 0 |

One recording a clip, so a figure is good to about 10%. Fading wasn't run through C5.

## End to end with C3's reader

The same with C3's `hiss_reader`, which is told where slot 0 is and how loud the static is. C5 reads Mode H.

| Fading | SNR | Blocks sent | Both | Hiss alone | Mode H alone | Wrong | Payload bit/s, both | False blocks, unmarked |
|---|---|---|---|---|---|---|---|---|
| none | -6 dB | 66 | 28 | 19 | 0 | 0/0/0 | 6.1 | 0 |
| none | -3 dB | 66 | 51 | 49 | 3 | 0/0/0 | 11.1 | 0 |
| none | 0 dB | 66 | 60 | 62 | 16 | 0/0/0 | 13.1 | 0 |
| none | 3 dB | 66 | 65 | 65 | 21 | 0/0/0 | 14.2 | 0 |
| none | 10 dB | 66 | 66 | 66 | 44 | 0/0/0 | 14.4 | 0 |
| none | no noise | 66 | 66 | 66 | 50 | 0/0/0 | 14.4 | 0 |
| mild | -6 dB | 66 | 11 | 7 | 0 | 0/0/0 | 2.4 | 0 |
| mild | -3 dB | 66 | 25 | 14 | 1 | 0/0/0 | 5.4 | 0 |
| mild | 0 dB | 66 | 47 | 37 | 3 | 0/0/0 | 10.2 | 0 |
| mild | 3 dB | 66 | 56 | 51 | 10 | 0/0/0 | 12.2 | 0 |
| moderate | -6 dB | 66 | 5 | 4 | 0 | 0/0/0 | 1.1 | 0 |
| moderate | -3 dB | 66 | 16 | 13 | 0 | 0/0/0 | 3.5 | 0 |
| moderate | 0 dB | 66 | 39 | 30 | 2 | 0/0/0 | 8.5 | 0 |
| moderate | 3 dB | 66 | 51 | 45 | 3 | 0/0/0 | 11.1 | 0 |

"Mode H alone" is Mode H as it is under the hiss, which covers it: without the hiss it carries about 1.5 times as much
(C3's RESULTS.md). At 15.6 bit/s it is too fast for Mode H on its own. Give it a longer span.

## False alarms

Each try is one place where a block could be. A receiver that waits for the first block makes two a block's length.
Turning the soft values at random, as another whitening would, makes many trials out of the 98 s of speech.

| Input | Tries | CRC passes | Believed | Believed where a block is due |
|---|---|---|---|---|
| Speech, no noise | 96,000 | 57 | 0 | 0 |
| Speech at 3 dB | 96,000 | 40 | 0 | 3 |
| Speech at -3 dB | 96,000 | 42 | 0 | 0 |
| Static | 96,000 | 39 | 0 | 4 |

Without the pattern row there are 128 tries a block, at a threshold 6 bits higher. None of about 11,000 chance CRC passes on white noise,
made with a shorter CRC to get that many, reached it. The highest was 5.5.

The last column is the easier threshold: about 2 in 100,000 where a message has just ended or faded.

## C3's reader on a clean signal

Told of an SNR of 50 dB or more, `hiss_reader` loses the tuning and reads nothing. It reads best when told of no more than 20 dB,
on a clean signal too, and `hiss_check.py` does that.

## Run it

```sh
python -m pytest -q nascosto/tests/test_c2_hiss.py
python -m nascosto.c2_fec.hiss_check            # the layouts and end to end, 70 minutes on 4 cores
python -m nascosto.c2_fec.hiss_check false      # false alarms, 15 minutes
python -m nascosto.c2_fec.hiss_check c5         # end to end through C5, 10 minutes
```

One decode takes 19 ms in Python, once every 2 s with the pattern row. Without it that is one every slot, 2 ms each in batches.

## Not done

- Fading through C5.
- Spreading blocks over each other in time. In a trial it gained a few percent of blocks at 0 dB for twice the wait.
- Fixed-point arithmetic and the C port.
