# C1: phoneme front end and token packer

Speech in, timed SottoTTS phonemes out (`extract`), and those phonemes to very few bytes and back
(`pack`, `unpack`). Measured 2026-12-28 with `tools/measure.py`.

## Against the gate

| Gate (SPEC.md section 4) | Measured on the eight human clips | Met |
|---|---|---|
| no symbol lost by the codec | 0 lost, human and synthesized, at every setting | yes |
| timing off by 15 ms at most | 12 ms at most | yes |
| streaming phone errors 12% at most | 6.7% (95% range 5.0 to 8.3) with `CtcPhones` | yes |
| bit rate 50 bps at most | **67.0 bps** (worst clip 70.7) | **no, 34% over** |

**Why the bit rate misses.** People here say 10.9 phones a second, counting pauses. With a predictor
that looks four symbols back, the symbols take about 39 bps and lengths good to 15 ms take 27. The
spec's bigram needs 85 in all. Doubling the training text gained 0.7 bps, and adding a word model
8% of the symbols, so a better predictor of this kind won't close the gap.

**What would meet 50 bps:** letting a boundary move up to 120 ms (47.9 bps). Nothing else tried did.

## What each saving is worth

One stream, no losses, in bps:

| Packer setting | human | synthesized, everyday | synthesized, ham |
|---|---|---|---|
| 15 ms timing, bigram (the spec's idea) | 85.0 | 90.4 | 91.0 |
| 15 ms timing, trigram | 74.7 | 80.7 | 84.5 |
| **15 ms timing, 5-gram (default)** | **67.0** | 70.9 | 81.5 |
| 60 ms timing | 51.9 | 53.9 | 63.7 |
| 120 ms timing | 47.9 | 48.4 | 59.2 |
| no timing sent | 40.4 | 41.4 | 52.1 |

- Call signs and numbers cost about a fifth more than prose: the predictor learned from novels.
- Stress marks and word spaces are nearly free (about 1 bps), so dropping them saves nothing.
- Merging sound-alikes the receiver could tell apart by voicing (P/B, S/Z, ...) saves under 1 bps:
  the predictor mostly knew already.

### Lost blocks

One stream decodes up to the first lost block and is nonsense after it. `TokenCodec(packet_bytes=N)`
cuts it into packets of N bytes that each stand alone, so a loss costs that packet and nothing
else. `unpack` takes N zero bytes as a lost packet: **whoever joins C2's blocks must put zeros where
one failed, not leave it out.** Fresh starts and padding cost a lot:

| Human clips, bps | one stream | 24-byte packets | 16 | 12 | 8 |
|---|---|---|---|---|---|
| 15 ms timing | 67.0 | 78.4 | 85.0 | 89.2 | 101.3 |
| 120 ms timing | 47.9 | 62.8 | 61.5 | 62.8 | 69.9 |
| no timing sent | 40.4 | 51.0 | 53.6 | 54.9 | 58.2 |

On C2's branch a block is 4 bytes, so a 16-byte packet needs four good blocks in a row. It holds about 1.5 to 2.4 s of speech, and none of it is usable until all of it is
in, so the spec's 300 to 450 ms of receiver delay can't be met at these rates.

### Does it fit the hidden channel?

No. The spec's 55 to 75 raw bps leave 28 to 37 after a rate-1/2 code, before sync and CRC. The
symbols alone need 38 to 40 with no timing and no protection against lost blocks.

The one idea here that gets near is to let the receiver help. It hears the voice too, so the sender
can name only a class of phones that sound *unlike* each other, and the receiver picks within the
class by ear. `tools/measure_classes.py` tries it on the human clips with noise added:

| Classes | bps, no timing | phones wrong at 6 dB | at 3 dB | at 0 dB | at -3 dB |
|---|---|---|---|---|---|
| all 37 phones | 34.2 | 0% | 0% | 0% | 0% |
| 8 | 31.0 | 5% | 5% | 6% | 7% |
| 6 | 27.6 | 10% | 10% | 11% | 13% |
| 4 | 21.2 | 18% | 19% | 22% | 28% |
| 3 | 17.1 | 24% | 29% | 32% | 40% |
| for comparison: `CtcWords` on the noisy voice, nothing sent | 0 | 17% | 32% | 52% | 76% |

It is an experiment, not in the codec. It is flattered by being told where each phone starts and
ends, and held back by a small classifier. The rates count neither packets nor CRC.

**Suggested trade:** drop the 15 ms rule, since the receiver can line phones up with the pitch and
energy it hears, and either find about twice the hidden bits or build the class scheme with 4 to 6
classes into C1, C2's reranker and C6 together.

## Recognizers

All three run as they would live, 100 ms at a time, behind the `Recognizer` protocol. Phone errors:

| Class | Model | human | synth., everyday | synth., ham | TIMIT sample |
|---|---|---|---|---|---|
| **`CtcPhones`** (a CTC phone model, the gate's kind) | ZIPA small CTC, int8 | **6.7%** | 11.8% | 18.5% | 22.9% |
| `CtcWords` (words, then SottoTTS's front end) | NVIDIA FastConformer streaming 80 ms, int8 | 2.8% | 4.9% | 14.9% | 20.9% |
| `TinyPhones` | sherpa-onnx keyword spotter zh-en 3M | 10.7% | 43.1% | 32.2% | 21.4% |

- **Timing** of phone starts, median error against the aligner on the human clips: 18, 68 and 18 ms.
- **Delay** from the end of a phone to its event: about 1.0 to 1.2 s (95%: under 1.8 s).
- **Packed at 15 ms**, what they heard takes 70.5, 67.3 and 67.8 bps on the human clips.
- `CtcPhones` and `TinyPhones` give no usable word spaces or stress. `spelling.py` puts them back by
  likelihood, about 95% right on known phones, which also brings the rate down from 100 bps.
- `TinyPhones` is the size an embedded transmitter could carry. It meets the 12% on the human clips
  but drops whole stretches of the synthesized ones.

| Model | Source | Size | Licence |
|---|---|---|---|
| ZIPA small CTC (64 M weights) | sherpa-onnx release `asr-models`, `sherpa-onnx-zipa-small-crctc-multi-lang-int8-2026-02-12.tar.bz2` | 71 MB | CC BY 4.0 |
| FastConformer hybrid large streaming 80 ms (114 M) | same release, `sherpa-onnx-nemo-streaming-fast-conformer-ctc-en-80ms-int8.tar.bz2` | 132 MB | NVIDIA NGC terms of use; the archive holds no licence file, so check before shipping it |
| KWS zipformer zh-en (3 M) | release `kws-models`, `sherpa-onnx-kws-zipformer-zh-en-3M-2025-12-20.tar.bz2` | 13 MB | Apache-2.0 according to a redistributor; the archive holds no licence file |

ZIPA isn't a streaming model. It is run over a sliding window: 4 s back, 0.32 s of new speech,
0.64 s ahead. A custom model replaces it by subclassing `_Base` or by meeting `Recognizer`.

```python
from nascosto.c1_phoneme import CtcPhones, SpeechFrontend, TokenCodec, reference_events
c1 = SpeechFrontend(CtcPhones("path/to/zipa"), TokenCodec(timing="120ms", packet_bytes=16))
events = c1.unpack(c1.pack(c1.extract(pcm)))
oracle = reference_events()["libri_777_m"]      # no model needed
```

## Where the references come from

- **Human clips.** The manifest has no labels. The words come from two recognizers that C1 doesn't
  use (Parakeet and Whisper), with their disagreements settled one by one in
  `data/corpus_text.json`. SottoTTS's front end turns them into phonemes, with ten words corrected.
  So the reference is what a dictionary says, not what a listener heard. `CtcWords` spells with the
  same front end, which helps its score.
- **Times** come from PocketSphinx, a forced aligner. Against TIMIT's hand labels its phone starts
  have a median error of 10 ms, 75% within 20 ms. Against SottoTTS's own timing: 18 ms.
- **Synthesized phrases** are spoken by SottoTTS (Sweet and Micro), which gives exact phonemes and
  times. Its sound runs 50 ms ahead of its own lengths; `tools/synth.py` allows for that, and C6
  should too.
- **TIMIT sample** (NLTK's 160 sentences) has hand labels of what was really said. Even the right
  words, spelled by dictionary, differ from those labels by 17%, so 21 to 23% is close to the floor.
- ZIPA was trained on LibriSpeech among others, and its paper doesn't say which part, so the 6.7%
  may be a little kind. The human set is 98 s in all.

## Remaking the data

`tables.npz` (0.5 MB) holds the predictor and phone lengths. The text is NLTK's Project Gutenberg
selection (public domain, Austen left out because a test clip is hers); the lengths come from six
LibriSpeech clips outside the test set. No test clip was used for training. Tuning used the six clips and half of the TIMIT sample, with one
exception: that ZIPA writes "go" with əʊ was noticed on a test clip (6.9% became 6.7%). Nothing from
TIMIT is in this repository; its licence is non-commercial.

```sh
pip install numpy soundfile pocketsphinx onnxruntime kaldi-native-fbank sherpa-onnx scikit-learn
python nascosto/c1_phoneme/tools/make_reference.py
python nascosto/c1_phoneme/tools/make_duration_clips.py WAVS
python nascosto/c1_phoneme/tools/train_tables.py GUTENBERG
python nascosto/c1_phoneme/tools/synth.py SYNTH
python nascosto/c1_phoneme/tools/measure.py SYNTH --zipa DIR --words DIR --tiny DIR --timit DIR
python nascosto/c1_phoneme/tools/measure_classes.py TIMIT GUTENBERG --words DIR
```

`pack` and `unpack` need only NumPy.
