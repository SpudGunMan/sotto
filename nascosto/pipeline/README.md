# The whole pipeline

C1 to C6 joined, and SPEC.md's milestones M1 to M4 measured through it. Measured 2026-12-30, with the link as Gemini tuned it
([TUNING.md](TUNING.md) is the brief, [TUNING_RESULTS.md](TUNING_RESULTS.md) what was done).

```python
from nascosto.c1_phoneme import SpeechFrontend, open_recognizer
from nascosto.pipeline import receive, transmit

tx = transmit(pcm, frontend=SpeechFrontend(open_recognizer("path/to/model")))      # tx.marked, tx.payload, tx.events, tx.info
rx = receive(heard)                                                         # rx.boosted, rx.blocks, rx.events, rx.cues, rx.info
```

`link.py` has the same in steps, with every part open to a stand-in.

## Results in short

- **Weak signals gain a lot.** Word errors at 0 dB are 28%, where plain SSB has 48%. In mild fading they are 27% at 3 dB and 25% at 6 dB, where
  plain SSB has 44% and 37%.
- **The recognizer is now a word model under CC BY 4.0.** The word model used before, under NVIDIA's own terms, measured
  a little better at 0 dB and in fading; that is within chance here. The phone model (ZIPA) is clearly worse: its messages are a quarter longer.
- **The synthetic voice speaks only when it helps:** when the whole message arrived, and the voice is less than about 6 dB over the noise. Then it speaks to the
  end. Otherwise the listener hears plain SSB.
- **M4 is still missed.** From 3 to 9 dB both the pipeline and plain SSB are near 15% word errors, where M4 reads the gain, so there is none to read.

## Gates

| Gate | Asked | Measured | |
|---|---|---|---|
| M1, Mode H alone | PESQ drop 0.25, STOI 0.015, words 0.5%, PAPR 0.5 dB | **0.35**, 0.006, -0.4%, -0.6 dB | fail |
| M1, with the hiss | the same | **1.74**, **0.032**, **0.7%**, -0.4 dB | fail |
| M2, link at 0 dB | 10% of blocks lost, tuning within 1.5 Hz, no false blocks | **25%**, 0.02 Hz, none | fail |
| M3, perfect phonemes | 4 dB gain, STOI 0.72 at 0 dB | over 15 dB, **0.64** | fail, on STOI |
| M4, everything real | 3 dB gain; 20% word errors at 3 dB in mild fading | **-0.7 dB**; **27%** | fail |

- M1 is held against the voice with its treble lifted, as C3's own gate is. So Mode H misses M1 without the hiss too.
- M3's gain is a lower bound: the boosted voice meets 15% at every level tried. Its STOI limit is C6's vocoder (SPEC.md section 4).
- M2 heard no false block in 16 plain clips. That is far too few to show 1 in 10,000. It counts blocks, and a mixed message now
  arrives all together or hardly at all.
- M4's gain is read where each curve crosses 15%, near 7 dB. A word or two moves that crossing by a decibel, as both curves are nearly flat there.

## Word errors, one real part at a time

Percent, 8 human clips, crystal filter, 50 Hz off tune, no fading.

| | -9 dB | -6 | -3 | 0 | 3 | 6 | 9 | 12 | 15 |
|---|---|---|---|---|---|---|---|---|---|
| plain SSB | 98 | 93 | 79 | 48 | 20 | 17 | 10 | 9 | 8 |
| marked, ordinary receiver | 99 | 94 | 77 | 50 | 26 | 12 | 9 | 7 | 10 |
| perfect phonemes and times (M3) | 11 | 8 | 10 | 9 | 10 | 10 | 9 | 7 | 10 |
| the same, packed by WordCodec | 9 | 9 | 9 | 8 | 9 | 10 | 9 | 7 | 10 |
| real recognizer, nothing lost | 10 | 10 | 12 | 12 | 13 | 16 | 14 | 8 | 8 |
| perfect phonemes, real link | 99 | 94 | 77 | 19 | 15 | 10 | 9 | 7 | 10 |
| **all real (M4)** | 99 | 92 | 69 | 28 | 16 | 16 | 14 | 8 | 8 |
| with the word model used before | 99 | 92 | 65 | 23 | 18 | 14 | 14 | 7 | 7 |
| with the phone model (ZIPA) | 98 | 95 | 81 | 45 | 22 | 19 | 12 | 7 | 8 |

Mild fading (`watterson_good`):

| | -9 dB | -6 | -3 | 0 | 3 | 6 | 9 | 12 | 15 |
|---|---|---|---|---|---|---|---|---|---|
| plain SSB | 96 | 94 | 82 | 72 | 44 | 37 | 19 | 11 | 9 |
| real recognizer, nothing lost | 14 | 10 | 11 | 13 | 12 | 18 | 15 | 13 | 9 |
| perfect phonemes, real link | 98 | 94 | 87 | 67 | 25 | 20 | 18 | 12 | 12 |
| **all real (M4)** | 98 | 96 | 85 | 65 | 27 | 25 | 18 | 13 | 9 |
| with the word model used before | 98 | 96 | 85 | 66 | 20 | 23 | 21 | 11 | 8 |
| with the phone model (ZIPA) | 98 | 94 | 85 | 71 | 38 | 40 | 24 | 13 | 9 |

- **How far to trust these:** one recording a point, about 290 words. Differences under 5 to 10 points may be chance.
- The recognizer that scores them (Parakeet) sometimes writes nothing at all for a clip. `measured.json` also has the
  figures with such clips heard again in halves; the order stays.

## The link

Whole messages of 8, no fading:

| | -3 dB | 0 | 3 | 6 | 9 | 12 | 15 |
|---|---|---|---|---|---|---|---|
| real recognizer | 1 | 5 | 7 | 7 | 8 | 8 | 7 |
| with the phone model (ZIPA) | 0 | 1 | 6 | 7 | 7 | 7 | 7 |
| perfect phonemes | 0 | 6 | 7 | 7 | 8 | 8 | 8 |

Mild fading:

| | -3 dB | 0 | 3 | 6 | 9 | 12 | 15 |
|---|---|---|---|---|---|---|---|
| real recognizer | 0 | 1 | 5 | 6 | 7 | 8 | 8 |
| with the phone model (ZIPA) | 0 | 0 | 3 | 1 | 7 | 7 | 7 |
| perfect phonemes | 0 | 1 | 6 | 5 | 7 | 8 | 8 |

- Asked and sent: 37 bit/s, as with perfect phonemes; 48 with the phone model.
- No wrong packet in 288 messages.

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
| synthetic voice, phone model (ZIPA) | 18 | 24 | 25 | 22 |
| synthetic voice, word model used before | 13 | 15 | 19 | 15 |
| messages | 25 | 13 | 13 | 13 |

- C6 used to change between the two voices inside a message in fading. At 12 dB that made 37% word errors, where either voice alone had 16% to 23%.

## What to do next

1. **A better reading of M4.** Eight clips and one recording a point leave 5 to 10 points to chance. More noise seeds near 0 to 6 dB would settle it.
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
python -m nascosto.pipeline.sweep OUT --asr parakeet:DIR --c1 DIR       # all of the above, 70 minutes on 4 cores
NASCOSTO_SWEEP=OUT python -m pytest nascosto/tests/test_e2e_gates.py -k milestone    # hold M1 to M4 against it
```

`pip install sherpa-onnx`. Parakeet is in sherpa-onnx's GitHub releases, tag `asr-models`:
`sherpa-onnx-nemo-parakeet-tdt-0.6b-v2-int8`. For `--c1`, get the word model from [sotto's release](https://github.com/baitisj/sotto/releases/tag/nascosto-words-1); `c1_phoneme/tools/export_words_model.py` made it. `espeak-ng` should be installed: C6's voices learned its spelling.
`measured.json` is the sweep's summary. `linkbench.py` scores the link alone in a minute; [TUNING.md](TUNING.md) is the brief for improving it.
