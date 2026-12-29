# C2: error correction for the hidden bits

C2 takes payload bytes from C1 and lays them out as bits on the slots C3 can mark. At the other end
it takes C5's soft values and gives back the blocks it is sure of. `SlotFec` implements the
`FecTransport` contract. `StreamDecoder` is the same receiver a few slots at a time.

```python
from nascosto.c2_fec import FecConfig, SlotFec
fec = SlotFec(FecConfig(rate=1 / 3))            # both ends need the same block_bytes, crc_bits, rate, step
room = fec.capacity_bytes(mask)                 # mask: C3's voiced_mask(pcm)
tx = fec.encode_slots(payload[:room], mask)     # raises PayloadTooLong when it doesn't fit
blocks = fec.decode_slots(rx)                   # DecodedBlock list; a block lost in between has crc_ok False
```

## Results in short

- **Gate, lost blocks:** met at rates 2/5, 1/3 and 1/4 (4.4%, 3.1% and 1.5% lost at Eb/N0 4.5 dB, limit
  5%). At SPEC.md's rate 1/2 it depends on what "5% edge mismatch" means: 2.0% lost if 5% of the
  voicing edges are misplaced, 8.9% if 5% of all slots are misread. The latter needs about 5 dB.
- **Gate, false alarms:** met. No false block in 100,000 blocks' worth of unmarked speech
  over rates 1/2, 1/3 and 1/4, and one in 72,000 of noise and artificial input ([below](#false-alarms)).
- **Bit budget:** it doesn't close on SPEC.md's first plan of 38 to 52 bit/s, nor on section 7's 18 to
  26. On the corpus clips' own voicing C2 delivers about 15 bit/s at rate 1/2 on a clean channel, 10 at
  rate 1/3, and 8 at rate 1/4, which holds up to about 15% raw bit errors.
- **Raw errors and rate 1/2 don't fit together.** C5's gate allows 12% at +3 dB and 20% at 0 dB. Rate
  1/2 loses 40% of blocks at 12% and nearly all at 20%, however good the soft values are.
- **Lookahead:** a 4-byte block at rate 1/2 takes 1.2 s of speech at 50% voicing. SPEC.md's 300 to 450 ms
  holds about 28 coded bits, which is no block at all.
- **Layout version 2** isn't supported yet. [What it needs](#layout-version-2) is below.

## How it works

- **Code.** Tail-biting K=7 convolutional code, rate-1/4 mother (133, 171, 165, 135 octal; the first
  two are the usual rate-1/2 pair). The sender uses as many of the mother code's bits as the wanted
  rate allows. The decoder is a soft Viterbi, in 32-bit floats for now.
- **Block.** 4 payload bytes and a CRC-12 by default. The block number (modulo 4) and the length of a
  message's last block are folded into the CRC, so they cost no bits.
- **Slot map.** A block takes a whole number of 8-slot steps (256 ms), as many as it needs to fill
  enough voiced slots. Within it, each place on the slot grid always carries the same coded bit. The
  receiver tries the few lengths a block can have, and the CRC picks. It never counts voiced slots to
  find its place, so a slot the two ends disagree about costs that slot and nothing after it.
- **Whitening.** The coded bits are XORed with a 15-bit shift register's sequence. Natural speech
  leans towards 0, and without whitening that reads as a valid run of zeros.
- **Finding blocks.** There is no sync word. The receiver tries every place a block could be. For
  each CRC pass it works out how unlikely such a good fit would be by chance, in bits (`surprise`). It
  believes one 12 bits beyond chance, or two or three clearer than chance that agree on spacing and
  number, or a weaker one where the next block is due. On a poor channel a session's first block
  therefore comes out together with the second or third.
- **Polarity.** If C5's phase estimate is 180 degrees out, every bit is upside down. Every generator
  has odd weight, so such a block decodes to its complement, and one more CRC check finds it.

## The gate

SPEC.md: "Synthetic 50% bursty erasures + 5% edge mismatch: BLER < 5% at Eb/N0 <= 4.5 dB; unmarked
FAR < 1e-4." The terms, as `bench.py` defines them:

- **Eb/N0** charges every coded bit sent against the payload bits only, so the CRC and the slots that
  fill up a block's last step are paid for. A slot the receiver misses still cost its energy. An
  unvoiced slot carries no mark and costs nothing.
- **50% erasures:** half the slots are unvoiced, in bursts of 5 slots on average, and the sender knows
  which.
- **5% edge mismatch** can mean two things. Either the receiver puts 5% of the voicing edges one slot
  off, or it does that often enough that 5% of all slots are misread (one edge in four).
- **An unmarked slot that is read anyway** gives the cosine of a random phase, leaning to bit 0. The
  "wild" rows make it as strong as a marked slot, which real speech is not.

Share of blocks lost at Eb/N0 4.5 dB, Mode A. The limit is 5%. (2,000 blocks a figure, so 5% is known to about 0.5.)

| Rate | No mismatch | 5% of edges | 5% of all slots | 5% of all slots, wild | Payload bit/s at 50% voiced |
|---|---|---|---|---|---|
| 1/2 | 1.7% | 2.0% | 8.9% | 11.1% | 18.6 |
| 2/5 | 0.5% | 1.2% | 4.4% | 5.6% | 15.7 |
| 1/3 | 0.8% | 0.5% | 3.1% | 2.8% | 13.7 |
| 1/4 | 0.5% | 0.6% | 1.5% | 1.9% | 10.6 |

The same at other levels, with 5% of all slots misread:

| Rate | 3 dB | 4.5 dB | 6 dB | 8 dB |
|---|---|---|---|---|
| 1/2 | 33.0% | 8.9% | 1.8% | 0.6% |
| 2/5 | 24.0% | 4.4% | 0.4% | 0.2% |
| 1/3 | 20.3% | 3.1% | 0.5% | 0.1% |
| 1/4 | 15.4% | 1.5% | 0.4% | 0.1% |

Mode B, with 5% of all slots misread, at 4.5 dB: 6.8% at rate 1/2, 3.2% at rate 2/5, 2.7% at rate 1/3, 2.9% at rate 1/4. It carries half as much (10.1 bit/s at rate 1/2).

If the 50% is read as marked slots that never arrive, instead of slots the sender knows are unvoiced, no rate here copes at 4.5 dB: 99% lost at 1/2, 97% lost at 2/5, 96% lost at 1/3, 88% lost at 1/4. Half of the energy is gone and the losses are uneven.

## Bits per second against raw errors, voicing and rate

Payload bit/s that arrive, with the share of blocks lost in brackets. Mode A, 5% of all slots misread, 4-byte blocks. "Perfect code" is the most any code could carry through the same bits.

**The corpus clips' own voicing (C3's `voiced_mask`, 36% of slots)**

| Raw bit errors | Perfect code | Rate 1/2 | Rate 2/5 | Rate 1/3 | Rate 1/4 |
|---|---|---|---|---|---|
| 2% | 41.3 | 14.9 (2%) | 12.1 (0%) | 10.3 (0%) | 7.9 (0%) |
| 5% | 36.5 | 14.4 (5%) | 12.1 (0%) | 10.3 (0%) | 7.9 (0%) |
| 8% | 32.1 | 13.4 (12%) | 11.9 (2%) | 10.2 (1%) | 7.9 (0%) |
| 12% | 26.6 | 9.1 (40%) | 11.0 (9%) | 9.9 (4%) | 7.9 (0%) |
| 15% | 22.8 | 4.5 (70%) | 8.8 (27%) | 8.6 (16%) | 7.6 (3%) |
| 20% | 17.0 | 0.2 (99%) | 1.9 (84%) | 4.2 (59%) | 6.3 (21%) |

**40% voiced**

| Raw bit errors | Perfect code | Rate 1/2 | Rate 2/5 | Rate 1/3 | Rate 1/4 |
|---|---|---|---|---|---|
| 2% | 45.9 | 16.4 (1%) | 13.2 (0%) | 11.4 (0%) | 8.6 (0%) |
| 5% | 40.6 | 16.0 (3%) | 13.2 (0%) | 11.3 (0%) | 8.6 (0%) |
| 8% | 35.6 | 15.0 (10%) | 13.0 (2%) | 11.3 (0%) | 8.3 (4%) |
| 12% | 29.5 | 11.2 (32%) | 12.1 (8%) | 11.0 (3%) | 8.2 (4%) |
| 15% | 25.3 | 5.8 (65%) | 9.8 (26%) | 9.8 (14%) | 8.1 (6%) |
| 20% | 18.9 | 0.2 (98%) | 1.9 (85%) | 5.1 (55%) | 6.6 (23%) |

**50% voiced**

| Raw bit errors | Perfect code | Rate 1/2 | Rate 2/5 | Rate 1/3 | Rate 1/4 |
|---|---|---|---|---|---|
| 2% | 57.4 | 20.5 (0%) | 16.5 (0%) | 14.2 (0%) | 10.8 (0%) |
| 5% | 50.8 | 20.3 (2%) | 16.5 (0%) | 14.2 (0%) | 10.8 (0%) |
| 8% | 44.6 | 19.6 (5%) | 16.4 (1%) | 14.2 (0%) | 10.8 (0%) |
| 12% | 37.0 | 15.1 (26%) | 15.5 (6%) | 14.0 (1%) | 10.7 (1%) |
| 15% | 31.7 | 9.4 (54%) | 12.7 (23%) | 13.0 (8%) | 10.8 (0%) |
| 20% | 23.7 | 0.8 (96%) | 4.3 (74%) | 7.4 (48%) | 9.5 (12%) |

**60% voiced**

| Raw bit errors | Perfect code | Rate 1/2 | Rate 2/5 | Rate 1/3 | Rate 1/4 |
|---|---|---|---|---|---|
| 2% | 68.9 | 24.3 (0%) | 19.8 (0%) | 17.0 (0%) | 13.0 (0%) |
| 5% | 61.0 | 23.9 (2%) | 19.8 (0%) | 17.0 (0%) | 13.0 (0%) |
| 8% | 53.5 | 23.1 (5%) | 19.7 (0%) | 17.0 (0%) | 13.0 (0%) |
| 12% | 44.4 | 19.1 (22%) | 19.1 (3%) | 16.9 (1%) | 13.0 (0%) |
| 15% | 38.0 | 13.0 (47%) | 17.0 (14%) | 16.0 (6%) | 12.9 (0%) |
| 20% | 28.4 | 1.2 (95%) | 6.8 (66%) | 10.4 (39%) | 11.5 (11%) |

The lowest rate is the steadiest: at rate 1/4 almost nothing is lost up to 15% raw errors. In the
places where many blocks are lost, a few per thousand of those accepted are wrong, or right but given
another block's number.

## Lookahead

A block can't be decoded before it is over, so its length is the wait. 50% voiced, 5% of all slots
misread.

| Payload + CRC, bits | Rate 1/2: block takes, mean (95%) | bit/s (lost) at 5% raw errors | at 12% | Rate 1/3: block takes | bit/s (lost) at 5% | at 12% |
|---|---|---|---|---|---|---|
| 8 + 8 | 0.5 s (1.02 s) | 11.7 (4%) | 10.0 (17%) | 0.62 s (1.02 s) | 8.7 (1%) | 8.4 (4%) |
| 16 + 8 | 0.72 s (1.28 s) | 16.8 (4%) | 13.4 (23%) | 0.89 s (1.28 s) | 12.2 (0%) | 11.9 (3%) |
| 16 + 12 | 0.8 s (1.28 s) | 15.0 (3%) | 12.4 (19%) | 0.94 s (1.54 s) | 10.7 (0%) | 10.5 (2%) |
| 32 + 8 | 1.1 s (1.79 s) | 21.8 (2%) | 16.1 (28%) | 1.22 s (1.79 s) | 15.4 (1%) | 15.1 (2%) |
| 32 + 12 | 1.22 s (2.05 s) | 20.0 (2%) | 14.6 (28%) | 1.45 s (2.05 s) | 14.1 (0%) | 13.9 (2%) |
| 64 + 12 | 1.98 s (3.07 s) | 24.2 (3%) | 14.7 (41%) | 2.3 s (3.33 s) | 16.8 (0%) | 16.5 (2%) |
| 64 + 16 | 2.07 s (3.07 s) | 23.3 (2%) | 13.5 (43%) | 2.32 s (3.33 s) | 16.1 (0%) | 15.8 (2%) |
| 96 + 16 | 2.89 s (4.1 s) | 24.9 (3%) | 10.7 (58%) | 3.19 s (4.35 s) | 17.4 (0%) | 16.9 (3%) |

- Below 4 bytes the CRC eats the gain, and above 8 bytes little more is gained.
- CRC-8 saves 4 bits a block but lets through wrong blocks: 20 in 1,200 at rate 1/2 and 12% raw errors,
  against 1 with CRC-12.

## False alarms

| Input | Rate | Blocks' worth of voiced slots | CRC passes | False blocks | 95% upper limit |
|---|---|---|---|---|---|
| The corpus clips, unmarked | 1/2 | 43,168 | 29,706 | 0 | 6.9e-05 |
| Random phases leaning 80% to 0 | 1/2 | 31,974 | 20,188 | 0 | 9.4e-05 |
| White noise | 1/2 | 31,974 | 20,107 | 1 | 1.5e-04 |
| Four strong 0s in every voiced slot | 1/2 | 8,000 | 4,931 | 0 | 3.7e-04 |
| The corpus clips, unmarked | 1/3 | 28,779 | 40,591 | 0 | 1.0e-04 |
| The corpus clips, unmarked | 1/4 | 28,777 | 63,197 | 0 | 1.0e-04 |

The one false block came from white noise, 13 bits beyond chance where 12 are asked. It puts noise at
3 in 100,000 blocks, though these runs alone can't rule out 1.5 in 10,000. `FecConfig(single_margin=16)`
would have refused it.

A "block's worth" is as many voiced slots as a block needs (22, 33 or 44), so the rate is false blocks
per block. There are only 98 s of unmarked speech, so each pass over it draws another whitening
sequence, which makes a new trial of the receiver on the same soft values.

An earlier version judged blocks by the plain share of soft values that agreed. It passed on
artificial noise and then raised a false alarm on unmarked speech, where a few strong harmonics
outweigh the rest. `surprise` takes the sizes of the soft values into account, and noise, leaning
input and speech now score alike.

## Real speech, through C3 and C4

`speech_check.py` sends random bytes through C3 (layout version 1), C4's 300-2700 Hz filter and noise,
and C3's loopback reader, which is told the slot timing and that tuning is exact.

| Rate | SNR | Raw bit errors | Marked slots missed | Slots heard but not marked | Blocks received | Misplaced | Wrong | Payload bit/s | False blocks, unmarked |
|---|---|---|---|---|---|---|---|---|---|
| 1/2 | none | 1.4% | 2% | 5% of all | 134 of 136 | 0 | 0 | 14.6 | 0 |
| 1/2 | 20 dB | 9.6% | 11% | 3% of all | 108 of 136 | 0 | 0 | 11.8 | 0 |
| 1/2 | 10 dB | 15.8% | 30% | 2% of all | 20 of 136 | 3 | 0 | 2.2 | 0 |
| 1/2 | 6 dB | 18.9% | 44% | 1% of all | 7 of 136 | 0 | 0 | 0.8 | 0 |
| 1/3 | none | 1.5% | 2% | 5% of all | 92 of 92 | 0 | 0 | 10.0 | 0 |
| 1/3 | 20 dB | 9.4% | 11% | 4% of all | 91 of 92 | 0 | 0 | 9.9 | 0 |
| 1/3 | 10 dB | 15.7% | 30% | 2% of all | 51 of 92 | 1 | 1 | 5.6 | 0 |
| 1/3 | 6 dB | 18.6% | 43% | 1% of all | 16 of 92 | 5 | 0 | 1.7 | 0 |
| 1/4 | none | 1.3% | 2% | 5% of all | 69 of 69 | 0 | 0 | 7.5 | 0 |
| 1/4 | 20 dB | 9.2% | 11% | 4% of all | 68 of 69 | 0 | 0 | 7.4 | 0 |
| 1/4 | 10 dB | 16.1% | 30% | 2% of all | 58 of 69 | 0 | 1 | 6.3 | 0 |
| 1/4 | 6 dB | 19.0% | 43% | 2% of all | 25 of 69 | 0 | 1 | 2.7 | 0 |

Misplaced blocks hold the right bytes under another block's number. C3's RESULTS.md puts a perfect code
at 41, 32, 21 and 17 bit/s for these four levels, so C2 at its best rate delivers 36%, 37%, 30% and 16% of
that. 3 and 0 dB weren't run.

At 10 dB the reader misses 30% of the marked slots and gets 16% of the bits wrong. That is where the
low rates earn their keep. Below that, layout version 1 leaves too little to work with.

## Layout version 2

Mode H (C3's MODULATION.md) offers many weak bits in place of a few strong ones: about 0.1 bit of
information in each at 35% raw errors. A code for it has to send each payload bit some 25 times, much
lower than the 1/4 to 1/6 in SPEC.md section 7. C2's decoder already adds up coded bits that are sent
more than once. This is the share of a perfect code's payload that it then delivers, losing at most 5%
of blocks, with the block's place known:

| Payload + CRC, bits | 0.05 bit of information per bit sent (39% raw errors) | 0.10 (35%) | 0.30 (24%) |
|---|---|---|---|
| 8 + 8 | 24% | 24% | 29% |
| 16 + 8 | 32% | 35% | 39% |
| 16 + 12 | 28% | 30% | 36% |
| 24 + 12 | 33% | 35% | 41% |
| 32 + 12 | 35% | 38% | 42% |
| 64 + 12 | 40% | 41% | 45% |
| 64 + 16 | 35% | 38% | 43% |

With 4-byte blocks that is 35 to 38%. Against RACE.md's 17, 24 and 32 bit/s for a perfect code at 0, 3
and 6 dB, it comes to about **6, 9 and 12 bit/s**, and a 4-byte block takes about 5, 3.5 and 2.6 seconds.
These are estimates: they take every bit to be equally reliable, and they leave out block search and
fading. Two bytes with CRC-8 deliver nearly the same share in half the time, at the price of more wrong
blocks. One byte delivers a quarter. A stronger code (K=9, or a list decoder) should gain something, which hasn't been
measured.

**Carries over as it is:** the code and decoder, the CRC with its block numbers, whitening, the 8-slot
steps, the block search and the false-alarm test.

**Has to change for 48-bit slots:**

- `encode_slots` accepts 2 or 4 bits a slot, and `StreamDecoder` keeps 4 soft values a slot. Both need 48.
- Block length has to be set in voiced slots. It is now worked out from bits per slot, and in Mode H the
  number of bits really sent (12 to 40 or so) depends on the pitch.
- `rate` stops at 1/4. Lower rates repeat coded bits, which the slot map and decoder already do.
- The slot map's stride should be checked for slots where only some harmonics exist, so that each block
  bit still gets its share. The whitening sequence should be made longer than 85 slots.
- The upside-down test can go: Mode H's reference harmonics settle the phase.
- Every figure on this page has to be measured again, with C5's soft values.

## Layouts that were tried and dropped

Share of blocks lost at rate 1/2 and Eb/N0 4.5 dB, measured with an earlier receiver (commit 48c3bc9).

| Layout | No mismatch | 5% of edges | 5% of all slots |
|---|---|---|---|
| Bits packed onto voiced slots only | 1.3% | 26.6% | 76.3% |
| Every block the same number of slots | 23.5% | 24.2% | 30.8% |
| As now, but the receiver counts voiced slots to find a block's end | 2.1% | 4.0% | 19.1% |

The last one also failed on real speech without any noise, because a receiver there heard up to 1.5
times as many voiced slots as were marked.

## Run it

```sh
python -m pytest -q nascosto/tests/test_c2_fec.py
python -m nascosto.c2_fec.bench          # gate, table, lookahead, low, false: 1.5 hours on 4 cores; writes measured.json
python -m nascosto.c2_fec.speech_check   # through C3 and C4
```

## Not done

- The phonotactic reranker SPEC.md lists as optional. It needs C1's token format.
- Fixed-point arithmetic and the C99 port (wave 3).
- Fading. The "marked slots that never arrive" figures are the nearest thing to it here.
- A stream that never pauses keeps all its slots in memory. A long-running receiver should drop old ones.
