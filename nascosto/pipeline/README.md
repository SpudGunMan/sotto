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

- **With C1's word recognizer, weak signals now gain a lot.** Word errors at 0 dB are 23%, where plain SSB has 48%. In mild fading they are
  20% at 3 dB and 23% at 6 dB, where plain SSB has 44% and 37%.
- **The default recognizer gains little.** Its messages are a quarter longer, so fewer arrive whole, and it mishears more. The word
  recognizer isn't the default because its licence isn't settled.
- **The synthetic voice speaks only when it helps:** when the whole message arrived, and the voice is less than about 6 dB over the noise. Then it speaks to the
  end. Otherwise the listener hears plain SSB.
- **M4 is still missed.** With the word recognizer it would be 1.6 dB of the 3 dB asked, and in fading just about the 20% asked.

## Gates

| Gate | Asked | Measured | |
|---|---|---|---|
| M1, Mode H alone | PESQ drop 0.25, STOI 0.015, words 0.5%, PAPR 0.5 dB | **0.35**, 0.006, -0.4%, -0.6 dB | fail |
| M1, with the hiss | the same | **1.74**, **0.032**, **0.7%**, -0.4 dB | fail |
| M2, link at 0 dB | 10% of blocks lost, tuning within 1.5 Hz, no false blocks | **25%**, 0.02 Hz, none | fail |
| M3, perfect phonemes | 4 dB gain, STOI 0.72 at 0 dB | over 15 dB, **0.64** | fail, on STOI |
| M4, everything real | 3 dB gain; 20% word errors at 3 dB in mild fading | **-1.1 dB**; **38%** | fail |

- M1 is held against the voice with its treble lifted, as C3's own gate is. So Mode H misses M1 without the hiss too.
- M3's gain is a lower bound: the boosted voice meets 15% at every level tried. Its STOI limit is C6's vocoder (SPEC.md section 4).
- M2 heard no false block in 16 plain clips. That is far too few to show 1 in 10,000. It counts blocks, and a mixed message now
  arrives all together or hardly at all.
- M4 is for the default recognizer. Its gain is read where each curve crosses 15%, near 7 dB, where plain SSB is already fairly good.

## Word errors, one real part at a time

Percent, 8 human clips, crystal filter, 50 Hz off tune, no fading.

| | -9 dB | -6 | -3 | 0 | 3 | 6 | 9 | 12 | 15 |
|---|---|---|---|---|---|---|---|---|---|
| plain SSB | 98 | 93 | 79 | 48 | 20 | 17 | 10 | 9 | 8 |
| marked, ordinary receiver | 99 | 94 | 77 | 50 | 26 | 12 | 9 | 7 | 10 |
| perfect phonemes and times (M3) | 11 | 8 | 10 | 9 | 10 | 10 | 9 | 7 | 10 |
| the same, packed by WordCodec | 9 | 9 | 9 | 8 | 9 | 10 | 9 | 7 | 10 |
| real recognizer, nothing lost | 18 | 18 | 20 | 22 | 18 | 19 | 14 | 7 | 8 |
| word recognizer, nothing lost | 11 | 11 | 13 | 13 | 16 | 15 | 14 | 7 | 7 |
| perfect phonemes, real link | 99 | 94 | 77 | 19 | 15 | 10 | 9 | 7 | 10 |
| **all real (M4)** | 98 | 95 | 81 | 45 | 22 | 19 | 12 | 7 | 8 |
| the same the round before | 99 | 93 | 80 | 48 | 23 | 20 | 17 | 9 | 7 |
| **all real, word recognizer** | 99 | 92 | 65 | 23 | 18 | 14 | 14 | 7 | 7 |
| the same the round before | 99 | 96 | 82 | 45 | 15 | 14 | 17 | 6 | 7 |

Mild fading (`watterson_good`):

| | -9 dB | -6 | -3 | 0 | 3 | 6 | 9 | 12 | 15 |
|---|---|---|---|---|---|---|---|---|---|
| plain SSB | 96 | 94 | 82 | 72 | 44 | 37 | 19 | 11 | 9 |
| real recognizer, nothing lost | 19 | 19 | 16 | 16 | 19 | 22 | 19 | 13 | 9 |
| word recognizer, nothing lost | 12 | 10 | 13 | 14 | 13 | 15 | 17 | 11 | 8 |
| perfect phonemes, real link | 98 | 94 | 87 | 67 | 25 | 20 | 18 | 12 | 12 |
| **all real (M4)** | 98 | 94 | 85 | 71 | 38 | 40 | 24 | 13 | 9 |
| the same the round before | 98 | 95 | 86 | 73 | 40 | 42 | 26 | 34 | 22 |
| **all real, word recognizer** | 98 | 96 | 85 | 66 | 20 | 23 | 21 | 11 | 8 |
| the same the round before | 99 | 95 | 84 | 67 | 45 | 43 | 22 | 22 | 26 |

- **How far to trust these:** one recording a point, about 290 words. Differences under 5 to 10 points may be chance.
- The recognizer that scores them (Parakeet) sometimes writes nothing at all for a clip. `measured.json` also has the
  figures with such clips heard again in halves; the order stays.

## The link

Whole messages of 8, no fading:

| | -3 dB | 0 | 3 | 6 | 9 | 12 | 15 |
|---|---|---|---|---|---|---|---|
| real recognizer | 0 | 1 | 6 | 7 | 7 | 7 | 7 |
| word recognizer | 2 | 6 | 7 | 7 | 8 | 8 | 8 |
| the same the round before | 0 | 2 | 6 | 7 | 7 | 7 | 8 |
| perfect phonemes | 0 | 6 | 7 | 7 | 8 | 8 | 8 |

Mild fading:

| | -3 dB | 0 | 3 | 6 | 9 | 12 | 15 |
|---|---|---|---|---|---|---|---|
| real recognizer | 0 | 0 | 3 | 1 | 7 | 7 | 7 |
| word recognizer | 0 | 1 | 6 | 6 | 7 | 8 | 8 |
| the same the round before | 0 | 1 | 1 | 1 | 6 | 7 | 7 |
| perfect phonemes | 0 | 1 | 6 | 5 | 7 | 8 | 8 |

- Asked and sent: 48 bit/s with the real recognizer, 37 with the word recognizer and with perfect phonemes.
- No wrong packet in 432 messages.

What helped, tried on 96 recorded messages that aren't among those above:

| | whole messages | in fading |
|---|---|---|
| up to 4 packets mixed | 52 | 18 of 48 |
| and the missing ones read again | 56 | 22 |
| up to 8 packets mixed: here, the whole message | 61 | 26 |
| both | 71 | 35 |

- **Mixing the whole message.** One that counts only as a whole is as weak as its weakest stretch, and a fade makes a weak stretch. Bigger groups
  lost out while every packet counted by itself (TUNING_RESULTS.md); now they win.
- **Reading twice** is idea 1 of TUNING_RESULTS.md. The bits of a decoded packet show how the channel moved, five times as densely as the known
  cells. With a third of the bits known, the others carried 7% to 26% more information in three faded recordings.

## Where the synthetic voice stops helping

Nothing lost, a third set of recordings, by C6's estimate of the voice's level over the noise. Word errors, percent:

| | under 4 dB | 4 to 6 | 6 to 8 | over 8 |
|---|---|---|---|---|
| plain SSB | 28 | 23 | 13 | 17 |
| synthetic voice, real recognizer | 18 | 24 | 25 | 22 |
| synthetic voice, word recognizer | 13 | 15 | 19 | 15 |
| messages | 25 | 13 | 13 | 13 |

- C6 used to change between the two voices inside a message in fading. At 12 dB that made 37% word errors, where either voice alone had 16% to 23%.

## What to do next

1. **Settle the word recognizer.** The licence of the converted model isn't written down (`c1_phoneme/README.md`). NVIDIA publishes close relatives
   under CC BY 4.0, so converting one of those is a way out.
2. **Below 0 dB** hardly any message is whole. TUNING_RESULTS.md, idea 2: a sturdy core message, and the rest on top.
3. **Lock and checksum**, ideas 6 and 4 there: small gains each.

## How it is joined

- One message is one WordCodec stream, cut into 16-byte packets of one C2 block each. Up to 8 blocks are interleaved over up to 14 s
  (`c2_fec/interleave.py`).
- `Receiver` reads the hiss again (`WmReceiver.reread_hiss`, `InterleavedFec.decode_again`) while packets are missing, up to 3 times.
- `Receiver` speaks only when `Heard.whole` and the signal is weak (`plain_above_db`); `rx.info["whole"]` and `rx.info["spoken"]` say so. `PipelineConfig(one_stream=False, whole_only=False)` gives back packets that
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
