# The whole pipeline

C1 to C6 joined, and SPEC.md's milestones M1 to M4 measured through it. Measured 2026-12-30, with the link as Gemini tuned it
([TUNING.md](TUNING.md) is the brief, [TUNING_RESULTS.md](TUNING_RESULTS.md) what was done).

```python
from nascosto.c1_phoneme import CtcPhones, SpeechFrontend
from nascosto.pipeline import receive, transmit

tx = transmit(pcm, frontend=SpeechFrontend(CtcPhones("path/to/zipa")))      # tx.marked, tx.payload, tx.events, tx.info
rx = receive(heard)                                                         # rx.boosted, rx.blocks, rx.events, rx.cues, rx.info
```

`link.py` has the same in steps, with every part open to a stand-in.

## Results in short

- **The tuning worked.** With the real recognizer, 72% of the packets arrive at 3 dB, where 40% did, and 78% at 6 dB, where 60% did.
  Nearly all that go out arrive from 3 dB up; the rest are held back, because they don't fit.
- **The listener gains little so far.** Plain SSB reaches 15% word errors at 6.7 dB, the pipeline at 11.0 dB (11.3 before the tuning).
- **What is missing hurts most now.** Where the whole message arrives, the result is as good as with a perfect link. Where a piece is missing,
  it is mostly worse than plain SSB. The recognizer asks for 66 bit/s and 52 go out, so for 6 of the 8 clips something is always missing.
- **With perfect phonemes it is already close.** They ask for 51 bit/s. Playing the synthetic voice only when the whole message arrived, and plain SSB
  otherwise, would give 13% word errors at 3 dB, where plain SSB has 20%: about 4 dB better. That is worked out from the
  points measured, with a receiver that knows whether all has arrived. It isn't built.
- **Mild fading** still stops the link below 9 dB.

## Gates

| Gate | Asked | Measured | |
|---|---|---|---|
| M1, Mode H alone | PESQ drop 0.25, STOI 0.015, words 0.5%, PAPR 0.5 dB | **0.37**, 0.006, 0.0%, -0.3 dB | fail |
| M1, with the hiss | the same | **1.75**, **0.033**, **0.7%**, -0.3 dB | fail |
| M2, link at 0 dB | 10% of blocks lost, tuning within 1.5 Hz, no false blocks | **61%**, 0.1 Hz, none | fail |
| M3, perfect phonemes | 4 dB gain, STOI 0.72 at 0 dB | over 15 dB, **0.64** | fail, on STOI |
| M4, everything real | 3 dB gain; 20% word errors at 3 dB in mild fading | **-4.4 dB**; **69%** | fail |

- M1 is held against the voice with its treble lifted, as C3's own gate is. So Mode H misses M1 without the hiss too.
- M3's gain is a lower bound: the boosted voice meets 15% at every level tried. Its STOI limit is C6's vocoder (SPEC.md section 4).
- M2 heard no false block in 16 plain clips, nor did 115 clips of made-up noise. That is far too few to show 1 in 10,000.

## Word errors, one real part at a time

Percent, 8 human clips, crystal filter, 50 Hz off tune, no fading.

| | -9 dB | -6 | -3 | 0 | 3 | 6 | 9 | 12 | 15 |
|---|---|---|---|---|---|---|---|---|---|
| plain SSB | 98 | 93 | 79 | 48 | 20 | 17 | 10 | 9 | 8 |
| marked, ordinary receiver | 98 | 95 | 82 | 48 | 24 | 15 | 8 | 8 | 7 |
| perfect phonemes and times (M3) | 11 | 8 | 9 | 10 | 11 | 9 | 10 | 10 | 6 |
| the same, packed by WordCodec | 10 | 10 | 10 | 10 | 11 | 10 | 12 | 10 | 6 |
| real recognizer, nothing lost | 15 | 13 | 16 | 16 | 16 | 17 | 23 | 10 | 6 |
| perfect phonemes, real link | 97 | 95 | 75 | 45 | 20 | 14 | 16 | 10 | 6 |
| the same before the tuning | 99 | 93 | 82 | 57 | 39 | 13 | 18 | 8 | 8 |
| **all real (M4)** | 99 | 92 | 76 | 58 | 37 | 34 | 26 | 10 | 6 |
| the same before the tuning | 100 | 95 | 81 | 62 | 43 | 47 | 34 | 9 | 8 |

Mild fading (`watterson_good`):

| | -9 dB | -6 | -3 | 0 | 3 | 6 | 9 | 12 | 15 |
|---|---|---|---|---|---|---|---|---|---|
| plain SSB | 96 | 94 | 82 | 72 | 44 | 37 | 19 | 11 | 9 |
| real recognizer, nothing lost | 15 | 12 | 13 | 14 | 16 | 23 | 24 | 33 | 11 |
| **all real (M4)** | 97 | 96 | 83 | 68 | 69 | 58 | 40 | 33 | 12 |
| the same before the tuning | 98 | 96 | 83 | 73 | 67 | 63 | 55 | 23 | 12 |

- **How far to trust these:** one recording a point, about 290 words. Differences under 5 to 10 points may be chance.
- The recognizer that scores them (Parakeet) sometimes writes nothing at all for a clip that changes voice midway. `measured.json` also has the
  figures with such clips heard again in halves; the order stays.
- At 6 and 9 dB C6 still plays the synthetic voice, though plain SSB is as good or better there.

## The link

Real recognizer, no fading:

| | -3 dB | 0 | 3 | 6 | 9 | 15 |
|---|---|---|---|---|---|---|
| Bit/s asked | 66 | 66 | 66 | 66 | 66 | 66 |
| Bit/s sent | 52 | 52 | 52 | 52 | 52 | 52 |
| Bit/s that arrive | 0 | 20 | 47 | 51 | 52 | 52 |
| the same before the tuning | 4 | 12 | 26 | 39 | 46 | 48 |

- `linkbench --full` on noise that wasn't used for the tuning: 0.268 before, 0.398 after, no wrong packet.
- What pays: up to 4 packets share a stretch of slots, so strong and weak seconds even out, and packets that don't fit are held back
  (`min_block_info`). They are held back from the end of the message.
- What it costs: at -3 dB and at 0 dB in fading, a few packets used to arrive and now hardly any do.

## What to do next

1. **Never leave the message incomplete.** Tell the receiver how many packets there are, and play plain SSB until all have arrived.
2. **Ask for less.** `CtcWords` packs into 51 bit/s, as few as perfect phonemes. Its licence needs checking (`c1_phoneme/README.md`).
3. **Fading.** TUNING_RESULTS.md has ideas.

## How it is joined

- One 16-byte WordCodec packet is one C2 block, so a lost block costs its own words only. Up to 4 blocks are interleaved (`c2_fec/interleave.py`).
- C2 doesn't report what it missed. The gaps between slots tell, and each unbroken run of packets is lined up
  with the voice by itself. C6 fills the gaps with the analog voice.
- The sender shares the clip out so that the poorest block gets as much as possible. Here it knows the whole clip beforehand; a live sender
  would run a packet or two late and need a tail.
- C5 finds the sender's clock only to within a multiple of 2.05 s. `receive(starts_at_s=...)` has to be right to 1 s.

## Run it

```sh
python -m pytest -q nascosto/tests/test_e2e_gates.py                    # a minute
python -m pytest -q -n auto --dist loadgroup nascosto/tests             # everything, 4 minutes on 4 cores (pip install pytest-xdist)
python -m nascosto.pipeline.sweep OUT --asr parakeet:DIR --zipa DIR     # all of the above, 40 minutes on 4 cores
NASCOSTO_SWEEP=OUT python -m pytest nascosto/tests/test_e2e_gates.py -k milestone    # hold M1 to M4 against it
```

`pip install sherpa-onnx kaldi_native_fbank`. Both models are in sherpa-onnx's GitHub releases, tag `asr-models`:
`sherpa-onnx-nemo-parakeet-tdt-0.6b-v2-int8` and `sherpa-onnx-zipa-small-crctc-multi-lang-int8-2026-02-12`. `espeak-ng` should be installed: C6's voices learned its spelling.
`measured.json` is the sweep's summary. `linkbench.py` scores the link alone in a minute; [TUNING.md](TUNING.md) is the brief for improving it.
