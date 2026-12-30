# Handoff to Gemini in Antigravity

2026-12-29, 10:55 PM PT. Jeff moved the link tuning to Antigravity after one round. Claude has stopped and keeps the tests.

**Your job:** [TUNING.md](../TUNING.md), the goal, the files you may change and the rules. Start from this branch (main plus this folder).

## What the first round found

**Interleave the packets and send fewer of them.** Neither is in the pipeline yet. Packets that arrive, of 50, replayed on recorded soft values:

| No fading | -3 dB | 0 | 3 | 6 | 9 |
|---|---|---|---|---|---|
| the link as it is, 50 sent | 3 | 5 | 21 | 26 | 34 |
| interleaved, 50 sent | 0 | 5 | 23 | 37 | 42 |
| interleaved, 38 sent | 0 | 16 | 28 | 35 | 38 |
| interleaved, 22 sent | 9 | 18 | 21 | 22 | 22 |

| Mild fading | -3 dB | 0 | 3 | 6 | 9 |
|---|---|---|---|---|---|
| the link as it is, 50 sent | 0 | 4 | 7 | 13 | 15 |
| interleaved, 50 sent | 0 | 0 | 1 | 5 | 19 |
| interleaved, 38 sent | 0 | 3 | 8 | 12 | 22 |
| interleaved, 22 sent | 0 | 8 | 15 | 21 | 19 |

- **Why:** a packet needs about 200 bits in its soft values. If all 50 share evenly, each gets 110 at 0 dB, 164 at 3 dB and 214 at 6 dB; in mild fading 38, 82 and 93.
- **The sender doesn't know the noise level**, so how many to send is a real choice. Nothing here says which is best for the listener.
- One noise seed, 8 clips. The two smaller counts were tried on the same recordings they are reported on, so check them on other noise. No wrong packets turned up.

## What's in this folder

- `interleave.py`: Gemini's draft of the interleaver, condensed by Claude. Not reviewed, no tests, not wired in.
- `replay.py`: tries a layout in about a minute, on soft values recorded once.

Move what you keep into `nascosto/c2_fec/`, and delete this folder at the end.

## Next steps

1. Wire the interleaver into `nascosto/pipeline/link.py`, and confirm the gain with `linkbench --full`.
2. Decide how many packets to send. `min_block_info` is in the units of `slot_weights()`: 3.2 sent 38 and 5 sent 22.
3. Try sending the most useful packets first, or leaving out the timing anchors, so that fewer packets still say enough.
4. Test the interleaver for false packets on noise and unmarked speech, as `test_c2_hiss.py` does.

## Watch out

- `runs_from_blocks()` in `link.py` puts packets in order by their slots. Interleaved packets share slots, so it needs their order in the group, and a lost one has to
  leave a gap. `timed_events()` then lines words up with the voice from `start_slot`, which is less exact for a long group.
- Without `pattern_row` (Mode H alone) the draft assumes the sender started at slot 0. Today's decoder tries every slot.
- Packets arriving is not the goal in itself: half a message gave more word errors than plain SSB (see [README.md](../README.md)).
- Set `OMP_NUM_THREADS=1` when running several processes, or they run about 4 times slower.

## When you're done

Push your branch, with `linkbench --full` before and after. Claude then runs all tests, the bench on noise you haven't seen, and the word-error sweep for M1 to M4.
