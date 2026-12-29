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

@SHORT@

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
- **Finding blocks.** There is no sync word. The receiver tries every place a block could be. It
  believes one that follows an accepted block at the right spacing and number, or two that agree with
  each other, or one that agrees almost perfectly with what was heard. A session's first block
  therefore comes out together with the second.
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

@GATE@

## Bits per second against raw errors, voicing and rate

@TABLE@

## Lookahead

@LOOK@

## False alarms

@FALSE@

## Real speech, through C3 and C4

@SPEECH@

## Layouts that were tried and dropped

Measured at rate 1/2 and Eb/N0 4.5 dB with an earlier receiver (commit 48c3bc9).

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
python -m nascosto.c2_fec.bench gate table lookahead false    # about an hour on 4 cores; writes measured.json
python -m nascosto.c2_fec.speech_check                        # through C3 and C4
```

## Not done

- The phonotactic reranker SPEC.md lists as optional. It needs C1's token format.
- Fixed-point arithmetic and the C99 port (wave 3).
- Fading. The synthetic "marked slots lost" rows are the nearest thing to it here.
