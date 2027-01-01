# The whole pipeline

C1 to C6 joined, and SPEC.md's milestones M1 to M4 measured through it. Measured 2026-12-31, with the link as Gemini tuned it
([TUNING.md](TUNING.md) is the brief, [TUNING_RESULTS.md](TUNING_RESULTS.md) what was done).

```python
from nascosto.c1_phoneme import SpeechFrontend, open_recognizer
from nascosto.pipeline import receive, transmit

tx = transmit(pcm, frontend=SpeechFrontend(open_recognizer("path/to/model")))      # tx.marked, tx.payload, tx.events, tx.info
rx = receive(heard)                                                         # rx.boosted, rx.blocks, rx.events, rx.cues, rx.info
rx = receive(heard, voice=NeuralVoice("path/to/nascosto-voice"))            # the neural voice, from nascosto.c6_neural
```

`link.py` has the same in steps, with every part open to a stand-in.

## Results in short

- **With the neural voice** ([c6_neural](../c6_neural/README.md)) **M3 and M4 are met, for the first time.** M2 was already. Word errors are 18% at
  0 dB and 8% at 3 dB, where plain SSB has 48% and 20%. The gain at 15% word errors is 5.9 dB, where M4 asks 3.
- **In mild fading** they are 32% at 0 dB, 9% at 3 dB and 8% at 6 dB, where plain SSB has 72%, 44% and 37%.
- **At -3 dB** they are 24%, where plain SSB has 79%, and 6 of 8 messages arrive whole. At -6 dB nothing gets through.
- **The new voice sounds like the talker, not like a synthesizer.** STOI at 0 dB is 0.75 with everything real, where C6's own voice and plain SSB have about 0.55.
- **It speaks whenever the whole message arrived.** Otherwise the listener hears plain SSB. C6's own voice, which `receive` uses when it gets no other, also
  stays silent when the voice is more than about 6 dB over the noise.
- **M1 still fails:** with the hiss the marked voice sounds noisier to an ordinary receiver.
- The neural voice needs a 105 MB download and onnxruntime.

## Compression and levelling before marking

`voice_prep.py`, on unless `PipelineConfig(prep=None)`. **Every table below was measured without it.** The recognizer still hears the recording as it is.

An SSB transmitter is limited by its peaks. The marked corpus clips peak 21 dB over their own mean, so nearly all of the transmitter went unused, by the
voice and the hidden signal alike. Three smooth gains (slow levelling, 4:1 syllable compression, a look-ahead limiter) bring that to 13 dB. Whole messages of
8, no fading, 50 Hz off tune, **at the same peak power**; the level is what the clips would have on average without compression:

| | -12 dB | -9 | -6 | -3 |
|---|---|---|---|---|
| without | | 0 | 1 | 6 |
| **with (4:1)** | 5 | 8 | | |
| gentler (2:1) | | 8 | | |
| stronger (8:1) | | 8 | | |

In mild fading, at -3 dB: 8 of 8 whole, 4 without.

Word errors of the marked voice as an ordinary receiver hears it, 20 Hz off tune, percent, also at the same peak power:

| | no noise | 0 dB | -6 dB |
|---|---|---|---|
| without | 2 | 46 | 87 |
| **with** | 3 | 6 | 21 |

- At the same *mean* power it changes little: 8 of 8 whole at 0 dB, 7 without. C4's `snr_db` is relative to the mean, so the sweep and `linkbench` don't show the gain.
- **An upper estimate for a real radio.** Its own ALC and speech processor already do part of this. Not tried on the air. Turn the radio's processor off:
  it would work on the marks too.
- One set of noise, 8 clips. The -12 dB, gentler and stronger figures are from before the band filter below, which changed none that were read again. The compressed voice hasn't been judged by ear.
- What is sent has nothing over 2850 Hz or under 100: an SSB transmitter hardly sends that, and raised "s" sounds took up most of the sound card's range.
- Everything sent now peaks at 0.85 of full scale. Before, a loud recording could go over full scale once marked (+1.3 dB in one clip), and a quiet one lost
  slots: 72 of 116 left at 40 dB under.

## Gates

With the neural voice. With C6's own, M3 fails on STOI (0.64) and M4 on gain (0.6 dB).

| Gate | Asked | Measured | |
|---|---|---|---|
| M1, Mode H alone | PESQ drop 0.25, STOI 0.015, words 0.5%, PAPR 0.5 dB | **0.36**, 0.006, -0.4%, -0.5 dB | fail |
| M1, with the hiss | the same | **1.74**, **0.033**, 0.0%, -0.1 dB | fail |
| M2, link at 0 dB | 10% of blocks lost, tuning within 1.5 Hz, no false blocks | 6% (one message of 16), 0.02 Hz, none | pass |
| M3, perfect phonemes | 4 dB gain, STOI 0.72 at 0 dB | 11.2 dB, 0.77 | pass |
| M4, everything real | 3 dB gain; 20% word errors at 3 dB in mild fading | 5.9 dB; 9% | pass |

- M1 is held against the voice with its treble lifted, as C3's own gate is. So Mode H misses M1 without the hiss too.
- M2 heard no false block in 16 plain clips. That is far too few to show 1 in 10,000. It counts blocks, and a message is now
  one block.
- M4's gain is read where each curve crosses 15%. C6's own voice lies flat along that line, so one word moved its crossing by decibels. The neural voice
  crosses it steeply, near 1 dB.
- **M4 holds on more noise.** The gate reads one set. With three more, the mean of all four is a gain of 6.1 dB, and 16% in fading at 3 dB. The sets differ
  there: 9%, 10%, 15% and 31%, as 0, 0, 1 and 2 of 8 messages were lost.

Word errors over all four sets, percent, and over the three new ones with the voice compressed before marking (at the same mean power):

| | 0 dB | 3 | 6 | 9 | fading, 3 dB | fading, 6 dB |
|---|---|---|---|---|---|---|
| plain SSB | 48 | 25 | 17 | 12 | 48 | 34 |
| all real | 18 | 7 | 8 | 6 | 16 | 11 |
| **all real, compressed** | 10 | 9 | 8 | 7 | 12 | 8 |

With compression all 144 messages arrived whole. No wrong packet in either.

## Word errors, one real part at a time

Percent, 8 human clips, crystal filter, 50 Hz off tune, no fading. The neural voice speaks, except where C6's own is named.

| | -9 dB | -6 | -3 | 0 | 3 | 6 | 9 | 12 | 15 |
|---|---|---|---|---|---|---|---|---|---|
| plain SSB | 98 | 93 | 79 | 48 | 20 | 17 | 10 | 9 | 8 |
| marked, ordinary receiver | 99 | 93 | 81 | 47 | 25 | 14 | 9 | 9 | 9 |
| perfect phonemes and times (M3) | 22 | 16 | 14 | 8 | 7 | 7 | 4 | 4 | 4 |
| the same, packed by WordCodec | 23 | 15 | 12 | 8 | 7 | 6 | 4 | 4 | 5 |
| real recognizer, nothing lost | 27 | 17 | 14 | 10 | 8 | 8 | 5 | 5 | 6 |
| the same, C6's own voice | 11 | 13 | 12 | 12 | 13 | 15 | 13 | 9 | 8 |
| perfect phonemes, real link | 99 | 93 | 34 | 18 | 7 | 6 | 4 | 4 | 5 |
| **all real (M4)** | 99 | 91 | 24 | 18 | 8 | 8 | 5 | 5 | 6 |
| the same, C6's own voice | 99 | 91 | 26 | 20 | 13 | 15 | 13 | 9 | 8 |

Mild fading (`watterson_good`):

| | -9 dB | -6 | -3 | 0 | 3 | 6 | 9 | 12 | 15 |
|---|---|---|---|---|---|---|---|---|---|
| plain SSB | 96 | 94 | 82 | 72 | 44 | 37 | 19 | 11 | 9 |
| real recognizer, nothing lost | 26 | 23 | 20 | 14 | 9 | 8 | 4 | 8 | 4 |
| the same, C6's own voice | 9 | 9 | 9 | 11 | 15 | 13 | 14 | 11 | 11 |
| perfect phonemes, real link | 99 | 94 | 63 | 29 | 9 | 9 | 3 | 7 | 5 |
| **all real (M4)** | 89 | 96 | 70 | 32 | 9 | 8 | 4 | 8 | 4 |
| the same, C6's own voice | 88 | 96 | 69 | 32 | 15 | 13 | 14 | 11 | 11 |

- **Under -3 dB C6's own voice is the better one,** if the message arrives: it needs nothing from the audio but pitch and loudness. Today no message arrives
  there without compression. With it, they do (above), and the levels meant there are at the same peak power: C4 then has the voice about 8 dB higher.
- **With compression before marking** (`voice_prep.py`, which these tables don't have), messages delivered, the neural voice gets 13% at -3 dB, 8% at 0 dB
  and 7% in fading at 3 dB, at the same mean power.
- **How far to trust these:** one recording a point, about 290 words. Differences under 5 to 10 points may be chance.
- The recognizer that scores them (Parakeet) sometimes writes nothing at all for a clip. `measured.json` also has the
  figures with such clips heard again in halves; the order stays.

## The link

Whole messages of 8, no fading:

| | -3 dB | 0 | 3 | 6 | 9 | 12 | 15 |
|---|---|---|---|---|---|---|---|
| real recognizer | 6 | 7 | 8 | 8 | 8 | 8 | 8 |
| the round before | 6 | 7 | 8 | 8 | 8 | 8 | 8 |
| perfect phonemes | 5 | 7 | 8 | 8 | 8 | 8 | 8 |

Mild fading:

| | -3 dB | 0 | 3 | 6 | 9 | 12 | 15 |
|---|---|---|---|---|---|---|---|
| real recognizer | 2 | 6 | 8 | 8 | 8 | 8 | 8 |
| the round before | 1 | 5 | 6 | 4 | 7 | 8 | 8 |
| perfect phonemes | 3 | 6 | 8 | 8 | 8 | 8 | 8 |

- Asked and sent: 32 bit/s.
- No wrong packet in 288 messages.

**Fading, this round.** 64 recorded takes in mild fading, at 0 and 3 dB: 31 came through whole before. Told where the hiss was, 37 did, so 6 were lost
only in finding it; most of the rest because the receiver didn't know the channel and the noise well enough. Whole messages:

| | 0 dB, of 32 | 3 dB, of 32 |
|---|---|---|
| the round before | 13 | 18 |
| the same, told where the hiss is | 16 | 21 |
| **now, told nothing** | 25 | 29 |

The settings were picked on those 64. On recordings that were used for nothing else:

| | 0 dB, of 16 | 3 dB, of 16 | faster fading (`watterson_mod`), 3 dB, of 8 | the same at 6 dB, of 8 |
|---|---|---|---|---|
| the round before | 7 | 11 | 5 | 6 |
| **now** | 10 | 14 | 7 | 8 |

- How it works is in `c5_wm_rx/README.md`, "The hiss", steps 2 and 5 to 7.
- Without fading little changes: 12 of 16 at -3 dB, 11 the round before.
- What is still lost at 3 dB mostly lies in a fade nearly from beginning to end.

**One long block, the round before.** Tried on 40 recorded transmissions that aren't among those above. Whole messages of 8:

| | bits, checksums included | -3 dB | 0 | fading, 0 dB | fading, 3 dB |
|---|---|---|---|---|---|
| 16-byte packets, the word predictor before | 558 | 1 | 6 | 1 | 4 |
| 16-byte packets, the new one | 522 | 1 | 6 | 1 | 4 |
| one block of up to 64 bytes in 4096 coded bits | 403 | 5 | 6 | 3 | 6 |

Whole messages of 16, on two more sets of noise that were used for nothing else:

| | -3 dB | 0 | fading, 3 dB | fading, 6 dB |
|---|---|---|---|---|
| 16-byte packets | 0 | 12 | 7 | 12 |
| one long block | 11 | 14 | 7 | 13 |

- **One long block.** A message counts only as a whole, so cutting it up gains nothing. A long code gets closer to what the channel can carry, and one
  checksum does for all. The same 48 bytes at -3 dB: 2 of 8 whole with 1024 coded bits, 4 with 2048, 6 with 4096, and no more with 8192.
- **The cliff is steep.** At -3 dB, 48 bytes arrive in 6 of 8 and 56 bytes in 2. So every byte saved counts just there.
- **At -6 dB** 16 bytes arrive in 5 of 8, and 32 in none. That is about a dozen words, a third of what is said.
- **A core message with the rest on top** (idea 2 of TUNING_RESULTS.md) was the plan for this round. The two would have to share what the link carries:
  about 690 bits a clip at 0 dB, 500 at -3 and 210 at -6. A core that arrives at -6 dB needs nearly all of that, and the rest would then fail at 0 dB.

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

1. **On the air.** Everything here is simulated.
2. **Fades longer than the message.** Nothing the receiver does can bring back what never arrived. The message would have to go on after the voice, or be
   sent again.
3. **Below -3 dB** the message would have to be a third of its size, or be sent for longer than the voice lasts.
4. **Smaller messages still.** Since the tables above were measured, two word tables and a list of rare words have made messages 6% smaller
   (`c1_phoneme/README.md`). Whole messages of 32, four sets of noise, compression off, the old messages and the new ones in the same noise:

   | | -5 dB | -3 dB | fading, 0 dB |
   |---|---|---|---|
   | before | 3 | 26 | 22 |
   | **now** | 10 | 24 | 22 |

   So it helps at the edge, and elsewhere no difference shows. Word tables of 40 MB would save about 4% more. A small language model would make the words 14%
   (SmolLM2-135M) to 19% (SmolLM2-360M) smaller than the first table did; it takes hundreds of MB and exactly the same arithmetic at both ends. Letting the
   receiver's own recognizer guess first saves nothing at 0 dB and below.

## How it is joined

- One message is one WordCodec stream, sent as one C2 block of up to 64 bytes over up to 14 s, or as several if it is longer
  (`c2_fec/interleave.py`).
- `Receiver` reads the hiss again (`WmReceiver.reread_hiss`, `InterleavedFec.decode_again`) up to 3 times while packets are missing, with what
  the repeats of each coded bit, or the packets found so far, say was sent.
- `Receiver` speaks only when `Heard.whole` and, with C6's own voice, the signal is weak (`plain_above_db`); `rx.info["whole"]` and `rx.info["spoken"]` say so. `PipelineConfig(one_stream=False, whole_only=False)` gives back packets that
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
python -m nascosto.pipeline.sweep OUT --asr parakeet:DIR --c1 DIR --voice DIR    # all of the above, 70 minutes on 4 cores
NASCOSTO_SWEEP=OUT python -m pytest nascosto/tests/test_e2e_gates.py -k milestone    # hold M1 to M4 against it
```

`pip install sherpa-onnx`. Parakeet is in sherpa-onnx's GitHub releases, tag `asr-models`:
`sherpa-onnx-nemo-parakeet-tdt-0.6b-v2-int8`. For `--c1`, get the word model from [sotto's release](https://github.com/baitisj/sotto/releases/tag/nascosto-words-1); `c1_phoneme/tools/export_words_model.py` made it. `espeak-ng` should be installed: C6's voices learned its spelling.
`measured.json` is the sweep's summary. `linkbench.py` scores the link alone in a minute; [TUNING.md](TUNING.md) is the brief for improving it.
