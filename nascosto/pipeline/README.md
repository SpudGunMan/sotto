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

- **The synthetic voice speaks only when the whole message arrived.** Until then the listener hears plain SSB. The first and last packet carry a
  mark in their checksum, which costs no bits, so the receiver knows when it has everything.
- **The message got smaller.** As no packet has to make sense alone, the packets are pieces of one stream without times inside: 48 bit/s
  with the real recognizer, where 66 were asked. All of it goes out.
- **Most of the harm is gone, but this recognizer brings no gain yet.** With everything real, word errors at 3 dB fell from 37% to 23%, and at 6 dB from 34% to 20%. Plain SSB has 20% and 17%.
- **With C1's word recognizer it beats plain SSB at 3 dB**, 15% against 20%: its messages are smaller (37 bit/s) and more often right.
  Its licence needs checking before anyone ships it.
- **Perfect phonemes would halve the errors at 0 dB**, 23% against 48%. So the recognizer is now what costs most.
- **From 9 dB up the synthetic voice does harm.** Plain SSB is better there, and in fading by far, even with nothing lost.

## Gates

| Gate | Asked | Measured | |
|---|---|---|---|
| M1, Mode H alone | PESQ drop 0.25, STOI 0.015, words 0.5%, PAPR 0.5 dB | **0.35**, 0.006, -0.4%, -0.3 dB | fail |
| M1, with the hiss | the same | **1.74**, **0.033**, **1.0%**, -0.1 dB | fail |
| M2, link at 0 dB | 10% of blocks lost, tuning within 1.5 Hz, no false blocks | **23%**, 0.02 Hz, none | fail |
| M3, perfect phonemes | 4 dB gain, STOI 0.72 at 0 dB | over 15 dB, **0.64** | fail, on STOI |
| M4, everything real | 3 dB gain; 20% word errors at 3 dB in mild fading | **-3.1 dB**; **40%** | fail |

- M1 is held against the voice with its treble lifted, as C3's own gate is. So Mode H misses M1 without the hiss too.
- M3's gain is a lower bound: the boosted voice meets 15% at every level tried. Its STOI limit is C6's vocoder (SPEC.md section 4).
- M2 heard no false block in 16 plain clips. That is far too few to show 1 in 10,000. It loses fewer blocks than before (61%) because
  fewer are asked for.
- M4's gain is read where each curve crosses 15%, so the synthetic voice's errors at 9 dB decide it.

## Word errors, one real part at a time

Percent, 8 human clips, crystal filter, 50 Hz off tune, no fading.

| | -9 dB | -6 | -3 | 0 | 3 | 6 | 9 | 12 | 15 |
|---|---|---|---|---|---|---|---|---|---|
| plain SSB | 98 | 93 | 79 | 48 | 20 | 17 | 10 | 9 | 8 |
| marked, ordinary receiver | 98 | 92 | 79 | 50 | 34 | 14 | 11 | 7 | 10 |
| perfect phonemes and times (M3) | 8 | 7 | 7 | 9 | 9 | 8 | 12 | 10 | 6 |
| the same, packed by WordCodec | 6 | 9 | 10 | 9 | 9 | 9 | 11 | 10 | 6 |
| real recognizer, nothing lost | 16 | 17 | 20 | 20 | 20 | 20 | 19 | 10 | 7 |
| word recognizer, nothing lost | 10 | 12 | 12 | 12 | 14 | 14 | 20 | 7 | 7 |
| perfect phonemes, real link | 98 | 92 | 79 | 23 | 18 | 11 | 11 | 10 | 6 |
| **all real (M4)** | 99 | 93 | 80 | 48 | 23 | 20 | 17 | 9 | 7 |
| the same before this rule | 99 | 92 | 76 | 58 | 37 | 34 | 26 | 10 | 6 |
| **all real, word recognizer** | 99 | 96 | 82 | 45 | 15 | 14 | 17 | 6 | 7 |

Mild fading (`watterson_good`):

| | -9 dB | -6 | -3 | 0 | 3 | 6 | 9 | 12 | 15 |
|---|---|---|---|---|---|---|---|---|---|
| plain SSB | 96 | 94 | 82 | 72 | 44 | 37 | 19 | 11 | 9 |
| real recognizer, nothing lost | 20 | 16 | 18 | 14 | 23 | 18 | 22 | 34 | 23 |
| **all real (M4)** | 98 | 95 | 86 | 73 | 40 | 42 | 26 | 34 | 22 |
| the same before this rule | 97 | 96 | 83 | 68 | 69 | 58 | 40 | 33 | 12 |
| **all real, word recognizer** | 99 | 95 | 84 | 67 | 45 | 43 | 22 | 22 | 26 |

- **How far to trust these:** one recording a point, about 290 words. Differences under 5 to 10 points may be chance.
- The recognizer that scores them (Parakeet) sometimes writes nothing at all for a clip. `measured.json` also has the
  figures with such clips heard again in halves; the order stays.

What each change does, real recognizer, no fading (word errors in percent, whole messages of 8):

| | 0 dB | 3 | 6 | 9 |
|---|---|---|---|---|
| plain SSB | 48 | 20 | 17 | 10 |
| before | 58 | 37 | 34 | 26 |
| the rule by itself | 48, 0 whole | 25, 2 | 18, 2 | 11, 2 |
| and no packet held back | 49, 0 | 29, 3 | 18, 5 | 15, 6 |
| and one stream (the default now) | 48, 0 | 23, 6 | 20, 7 | 17, 7 |
| the same with the word recognizer | 45, 2 | 15, 6 | 14, 7 | 17, 7 |

The rule takes the harm away, mostly by keeping the synthetic voice quiet. One stream makes most messages whole, but this recognizer's own errors
are about as many as plain SSB's at 3 dB and up. Only a better recognizer turns whole messages into a gain.

## The link

Whole messages of 8, no fading:

| | -3 dB | 0 | 3 | 6 | 9 | 12 | 15 |
|---|---|---|---|---|---|---|---|
| real recognizer | 0 | 0 | 6 | 7 | 7 | 7 | 7 |
| word recognizer | 0 | 2 | 6 | 7 | 7 | 7 | 8 |
| perfect phonemes | 0 | 5 | 6 | 7 | 7 | 8 | 8 |

- Asked and sent: 48 bit/s with the real recognizer, 37 with the word recognizer and with perfect phonemes.
- In mild fading hardly any message is whole below 9 dB.
- No wrong packet in 432 messages.
- What pays: up to 4 packets share a stretch of slots, so strong and weak seconds even out. Packets used to be held back when they
  didn't fit (`min_block_info`). Now that only whole messages count, all are sent.

## What to do next

1. **Go back to plain SSB when it is good enough.** At 9 dB, and in fading up to 15 dB, the synthetic voice adds errors. The receiver knows how
   strong the signal is.
2. **Settle the recognizer.** `CtcWords` is better on both counts. Its licence needs checking (`c1_phoneme/README.md`).
3. **Fading.** TUNING_RESULTS.md has ideas.

## How it is joined

- One message is one WordCodec stream, cut into 16-byte packets of one C2 block each. Up to 4 blocks are interleaved (`c2_fec/interleave.py`).
- `Receiver` speaks only when `Heard.whole`; `rx.info["whole"]` says so. `PipelineConfig(one_stream=False, whole_only=False)` gives back packets that
  stand alone, where a lost one costs only its own words.
- With packets that stand alone, C2 doesn't report which it missed. The gaps between slots tell, and each unbroken run of packets is lined up
  with the voice by itself. C6 fills the gaps with the analog voice.
- The sender shares the clip out so that the poorest block gets as much as possible. Here it knows the whole clip beforehand; a live sender
  would run a packet or two late and need a tail.
- C5 finds the sender's clock only to within a multiple of 2.05 s. `receive(starts_at_s=...)` has to be right to 1 s.

## Run it

```sh
python -m pytest -q nascosto/tests/test_e2e_gates.py                    # a minute
python -m pytest -q -n auto --dist loadgroup nascosto/tests             # everything, 4 minutes on 4 cores (pip install pytest-xdist)
python -m nascosto.pipeline.sweep OUT --asr parakeet:DIR --zipa DIR     # all of the above, 40 minutes on 4 cores
                                                                        # --words DIR adds the word recognizer: 90 minutes
NASCOSTO_SWEEP=OUT python -m pytest nascosto/tests/test_e2e_gates.py -k milestone    # hold M1 to M4 against it
```

`pip install sherpa-onnx kaldi_native_fbank`. Both models are in sherpa-onnx's GitHub releases, tag `asr-models`:
`sherpa-onnx-nemo-parakeet-tdt-0.6b-v2-int8` and `sherpa-onnx-zipa-small-crctc-multi-lang-int8-2026-02-12`. `espeak-ng` should be installed: C6's voices learned its spelling.
`measured.json` is the sweep's summary. `linkbench.py` scores the link alone in a minute; [TUNING.md](TUNING.md) is the brief for improving it.
