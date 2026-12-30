# The whole pipeline

C1 to C6 joined, and SPEC.md's milestones M1 to M4 measured through it. Measured 2026-12-30.

```python
from nascosto.c1_phoneme import CtcPhones, SpeechFrontend
from nascosto.pipeline import receive, transmit

tx = transmit(pcm, frontend=SpeechFrontend(CtcPhones("path/to/zipa")))      # tx.marked, tx.payload, tx.events, tx.info
rx = receive(heard)                                                         # rx.boosted, rx.blocks, rx.events, rx.cues, rx.info
```

`link.py` has the same in steps, with every part open to a stand-in.

## Results in short

- **It works from end to end, and doesn't help yet.** Plain SSB reaches 15% word errors at 6.9 dB, the pipeline at 11.5 dB:
  4.6 dB worse, where M4 asks for 3 dB better.
- **The hidden link loses the most.** With every packet delivered, word errors stay at 13 to 15% from -9 to +3 dB. Over the real
  link, 18% of the packets arrive at 0 dB and 40% at 3 dB, and word errors are 62% and 43%.
- **Half a message is worse than none.** At 3 dB plain SSB has 20% word errors and the pipeline 43%. The jumps between the two
  voices in mid-sentence are the likely cause: in the one clip looked at closely, the synthetic voice was 8 dB louder.
- **The real recognizer costs less:** about 5 points of word errors, and 15 bit/s more to send.
- **C6 is not the problem.** With perfect phonemes it holds 8 to 12% down to -9 dB.

## Gates

| Gate | Asked | Measured | |
|---|---|---|---|
| M1, Mode H alone | PESQ drop 0.25, STOI 0.015, words 0.5%, PAPR 0.5 dB | **0.34**, 0.005, 0.0%, -0.4 dB | fail |
| M1, with the hiss | the same | **1.70**, **0.032**, **1.0%**, -0.3 dB | fail |
| M2, link at 0 dB | 10% of blocks lost, tuning within 1.5 Hz, no false blocks | **69%**, 0.5 Hz, none | fail |
| M3, perfect phonemes | 4 dB gain, STOI 0.72 at 0 dB | over 15 dB, **0.64** | fail, on STOI |
| M4, everything real | 3 dB gain; 20% word errors at 3 dB in mild fading | **-4.6 dB**; **67%** | fail |

- M1 is held against the voice with its treble lifted, as C3's own gate is. So Mode H misses M1 without the hiss too.
- M3's gain is a lower bound: the boosted voice meets 15% at every level tried. Its STOI limit is C6's vocoder (SPEC.md section 4).
- M2 heard no false block in 16 plain clips. That is far too few to show 1 in 10,000; `c2_fec/HISS.md` has a longer
  test, of C2's older block layout.

## Word errors, one real part at a time

Percent, 8 human clips, crystal filter, 50 Hz off tune, no fading.

| | -9 dB | -6 | -3 | 0 | 3 | 6 | 9 | 12 | 15 |
|---|---|---|---|---|---|---|---|---|---|
| plain SSB | 98 | 93 | 79 | 48 | 20 | 17 | 10 | 9 | 8 |
| marked, ordinary receiver | 99 | 90 | 82 | 51 | 25 | 15 | 9 | 8 | 7 |
| perfect phonemes and times (M3) | 12 | 9 | 10 | 10 | 10 | 11 | 8 | 8 | 8 |
| the same, packed by WordCodec | 6 | 9 | 9 | 9 | 11 | 8 | 9 | 8 | 8 |
| real recognizer, nothing lost | 13 | 15 | 15 | 14 | 15 | 21 | 24 | 9 | 8 |
| perfect phonemes, real link | 99 | 93 | 82 | 57 | 39 | 13 | 18 | 8 | 8 |
| **all real (M4)** | 100 | 95 | 81 | 62 | 43 | 47 | 34 | 9 | 8 |

Mild fading (`watterson_good`):

| | -9 dB | -6 | -3 | 0 | 3 | 6 | 9 | 12 | 15 |
|---|---|---|---|---|---|---|---|---|---|
| plain SSB | 96 | 94 | 82 | 72 | 44 | 37 | 19 | 11 | 9 |
| real recognizer, nothing lost | 16 | 13 | 14 | 17 | 16 | 22 | 24 | 24 | 13 |
| **all real (M4)** | 98 | 96 | 83 | 73 | 67 | 63 | 55 | 23 | 12 |

- **How far to trust these:** one recording a point, about 290 words. Differences under 5 to 10 points may be chance.
- The recognizer that scores them (Parakeet) sometimes writes nothing at all for a clip that changes voice midway. Hearing such clips again
  in halves takes at most 6 points off the no-fading rows and 17 off the fading ones, and the order stays. `measured.json` has both.
- At 6 and 9 dB C6 still plays the synthetic voice, though plain SSB is as good or better there.

## The link

| No fading | -3 dB | 0 | 3 | 6 | 9 | 15 |
|---|---|---|---|---|---|---|
| Bit/s asked, real recognizer | 66 | 66 | 66 | 66 | 66 | 66 |
| Bit/s that arrive | 4 | 12 | 26 | 39 | 46 | 48 |
| Bit/s in the soft values, hiss and Mode H | 34 | 56 | 82 | 108 | 129 | 126 |

- **The code is good.** A packet's 128 bits get through when the block's soft values hold about 200 bits (1.6 times as many), nearly
  always from 220 up. At 1.6 times, 0 dB has room for some 35 bit/s and 3 dB for 50.
- **The room is spread unevenly.** At 6 dB blocks hold 5 to 691 bits, with a median of 272. So 1 in 5 fails with enough for all.
- **WordCodec needs more than its 22 to 35 bit/s** on these clips: 43 in one stream and 51 in packets with perfect phonemes, 54 and 66 with
  `CtcPhones`. That recognizer gets 21% of the words slightly wrong or unknown, and these are spelled out.
- **A very clean signal reads worse.** One 6 s take lost every block at 40 dB and none at 20 dB. C6 plays the analog voice
  there, so it does no harm but in a loopback test.

## What to tune first

M4 needs 15% word errors at about 3.9 dB, where the link has room for some 53 bit/s if every block got its share.

1. **Send words, not phones.** `CtcWords` packs into 51 bit/s, as few as perfect phonemes, with half the phone errors
   (3.2% against 6.4%). Its licence needs checking (`c1_phoneme/README.md`).
2. **Give every block its share.** Spread packets over each other in time, or choose block lengths by what the receiver will really get.
3. **Don't mix two voices in a sentence.** Match their loudness, and stay with the analog voice when too little arrives.

Only together do 1 and 2 come near enough for M4, with nothing to spare. Fading needs more than that.

## How it is joined

- One 16-byte WordCodec packet is one C2 block, so a lost block costs its own words only.
- C2's adaptive decoder doesn't report what it missed. The gaps between slots tell, and each unbroken run of packets is lined up
  with the voice by itself. C6 fills the gaps with the analog voice.
- The sender picks the slowest rate at which all its packets fit. Here it knows the whole clip beforehand; a live sender
  would run a packet or two late and need a tail.
- C5 finds the sender's clock only to within a multiple of 2.05 s. `receive(starts_at_s=...)` has to be right to 1 s.
- C2 is set as in its tests (length 1024, `boxplus`, adaptive spans), plus a span of 32 slots, without which 66 bit/s don't fit.

## Run it

```sh
python -m pytest -q nascosto/tests/test_e2e_gates.py                    # a minute; what CI runs
python -m nascosto.pipeline.sweep OUT --asr parakeet:DIR --zipa DIR     # all of the above, 40 minutes on 4 cores
NASCOSTO_SWEEP=OUT python -m pytest nascosto/tests/test_e2e_gates.py -k milestone    # hold M1 to M4 against it
```

`pip install sherpa-onnx kaldi_native_fbank`. Both models are in sherpa-onnx's GitHub releases, tag `asr-models`:
`sherpa-onnx-nemo-parakeet-tdt-0.6b-v2-int8` and `sherpa-onnx-zipa-small-crctc-multi-lang-int8-2026-02-12`. `espeak-ng` should be installed: C6's voices learned its spelling.
`measured.json` is the sweep's summary. `linkbench.py` scores the link alone in a minute; [TUNING.md](TUNING.md) is the brief for improving it.
