# Tuning the hidden link: the brief

Jeff's choice of 2026-12-30: Gemini tunes the link, Claude keeps the tests. Read [README.md](README.md) first: it has the
measurements behind this.

## Goal

More of C1's packets should arrive at 0 to 6 dB. The recognizer asks for about 66 bit/s, and 12 arrive at 0 dB, 26 at 3 dB.
The soft values at 3 dB hold 82 bits a second and a good code needs about 1.6 for each one delivered, so some 50 bit/s are
there to be had, about 3 packets in 4. **Aim for 70% of the packets at 3 dB without fading**, with nothing lost at the other levels.

## Where the packets go

- A block needs about 200 bits of information in its soft values for its 128 bits and CRC. Below 144 almost none decode, above 220 all do.
- At 6 dB a block holds 272 bits in the middle, but between 5 and 691. So 1 in 5 fails with enough in total for all.
- The spans are planned from `slot_weights()`, which guesses what each slot will be worth.
- At 0 dB there is only enough for about half the packets. Sending all of them thinly loses nearly all.

## Ideas, most promising first

1. **Spread every packet over a longer stretch**, so that strong and weak seconds even out: two to four blocks interleaved.
2. **Weigh the slots by what C5 really gets from them.** Compare `slot_weights()` with the soft values that arrive.
3. **Send fewer packets when they can't all fit**, and choose which.
4. **Better code or metric:** list size, CRC length, `voiced_trust`, `voiced_cap`, CRC bits spent against false blocks.

These are guesses. Measure one at a time and keep what helps.

## Files

May change:

- `nascosto/c2_fec/`
- `nascosto/c5_wm_rx/`
- `nascosto/pipeline/link.py`
- `nascosto/pipeline/api.py`

Leave alone:

- `nascosto/contracts/`
- `nascosto/c1_phoneme/`, `nascosto/c3_wm_tx/`, `nascosto/c4_channel/`, `nascosto/c6_synth/`, `nascosto/c7_eval/`
- `nascosto/tests/`: add new test files, change no existing test
- `nascosto/pipeline/linkbench.py`, `sweep.py`, `measured.json`, `ctc_events.json`
- `nascosto/SPEC.md` and its limits

If a file on the second list has to change for something good, say so instead of changing it.

## Rules

- The hiss gets no louder and Mode H no stronger: M1 is missed already.
- The receiver knows only the audio, `PipelineConfig` and `starts_at_s`. Nothing about the clip, the noise or the message may reach it another way.
- No constants fitted to the 8 clips or to a noise seed. Claude checks with noise you haven't seen.
- `wrong` stays 0 in the bench, and C2's false-alarm tests keep passing.
- `Transmitter`, `Receiver`, `transmit` and `receive` keep their arguments and results: Nascosto Studio uses them. New fields go at the end, with defaults.
- A block still hands over one 16-byte packet, with `start_slot` and `end_slot` telling where it was, so that C6 finds its words.
- Python lists one item per line. No new packages.

## Measure

```sh
python -m nascosto.pipeline.linkbench                                 # a minute on 4 cores
python -m nascosto.pipeline.linkbench --full --json after.json        # about 6 minutes
python -m pytest -q nascosto/tests/test_c2_fec.py nascosto/tests/test_c2_hiss.py nascosto/tests/test_c5_wm_rx.py nascosto/tests/test_track1_throughput.py nascosto/tests/test_track3_sic_fading.py nascosto/tests/test_e2e_gates.py
```

The quick bench has 24 packets a level, so 2 or 3 packets either way are chance. Decide on `--full`.

Before any tuning, `--full` (seed 100) gives a score of 0.254, with no wrong blocks:

| Packets that arrive | -3 dB | 0 | 3 | 6 | 9 |
|---|---|---|---|---|---|
| no fading | 4% | 16% | 36% | 58% | 68% |
| mild fading | 0% | 10% | 14% | 22% | 26% |

## Hand over

A branch from this one, a commit for each idea that helped, and a note with the `--full` table before and after, and what
was tried and didn't help. Claude then runs the tests, the bench on other noise, and the word-error sweep for M1 to M4.
