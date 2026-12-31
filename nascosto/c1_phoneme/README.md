# C1: phoneme front end and token packer

Speech in, timed SottoTTS phonemes out (`extract`), and those phonemes to very few bytes and back
(`pack`, `unpack`). Measured 2026-12-28 with `tools/measure.py`.

## Against the gate

| Gate (SPEC.md section 4) | Measured on the eight human clips | Met |
|---|---|---|
| no symbol lost by the codec | 0 lost, human and synthesized, at every setting | yes |
| timing off by 15 ms at most | 12 ms at most | yes |
| streaming phone errors 12% at most | 6.4% (95% range 4.8 to 8.0) with `CtcPhones` | yes |
| bit rate 50 bps at most | **66.8 bps** (worst clip 70.0) | **no, 34% over** |

**Why the bit rate misses.** People here say 10.9 phones a second, counting pauses. With a predictor
that looks four symbols back, the symbols take about 39 bps and lengths good to 15 ms take 27. The
spec's bigram needs 85 in all. Doubling the training text gained 0.7 bps, and adding a word model
8% of the symbols, so a better predictor of this kind won't close the gap.

**What would meet 50 bps:** sending no timing, 40.4 bps. C6 found that this costs no intelligibility:
word errors are 6 to 7% with identities alone against 7 to 9% with exact times, and the receiver can
line the phones up with the voice it hears. Coarser timing also gets under 50 (47.8 bps at up to
120 ms), but don't use it: C6's word errors rise to 27 to 29% on an 80 ms grid already.

## What each saving is worth

One stream, no losses, in bps:

| Packer setting | human | synthesized, everyday | synthesized, ham |
|---|---|---|---|
| 15 ms timing, bigram (the spec's idea) | 84.6 | 90.4 | 91.0 |
| 15 ms timing, trigram | 74.4 | 80.7 | 84.5 |
| **15 ms timing, 5-gram (default)** | **66.8** | 70.9 | 81.5 |
| 60 ms timing | 51.7 | 53.9 | 63.7 |
| 120 ms timing | 47.8 | 48.4 | 59.2 |
| no timing sent | 40.4 | 41.4 | 52.1 |

- Call signs and numbers cost about a fifth more than prose: the predictor learned from novels.
- Stress marks and word spaces are nearly free (about 1 bps), so dropping them saves nothing, and C6's
  word errors go from 9 to 25% without them.
- Merging sound-alikes the receiver could tell apart by voicing (P/B, S/Z, ...) saves under 1 bps:
  the predictor mostly knew already.
- Merging vowels that the receiver could restore from the formants saves next to nothing either. The
  symbols go from 37.6 bps to 37.8 with 7 sorts of vowel, 37.8 with 3, and 36.4 with a single one:
  what a vowel no longer costs, the consonants after it cost more, being harder to guess. C6's word
  errors rise to 21 to 26% with 6 sorts. So a low-rate profile of 18 to 26 bps (pull request 226)
  can't be reached by merging vowels and dropping timing (`tools/measure_classes.py`).

### Lost blocks

One stream decodes up to the first lost block and is nonsense after it. `TokenCodec(packet_bytes=N)`
cuts it into packets of N bytes that each stand alone, so a loss costs that packet and nothing
else. `unpack` takes N zero bytes as a lost packet: **whoever joins C2's blocks must put zeros where
one failed, not leave it out.** Fresh starts and padding cost a lot:

| Human clips, bps | one stream | 24-byte packets | 16 | 12 | 8 |
|---|---|---|---|---|---|
| 15 ms timing | 66.8 | 78.4 | 83.7 | 89.2 | 101.3 |
| 120 ms timing | 47.8 | 60.8 | 62.8 | 62.8 | 69.9 |
| no timing sent | 40.4 | 51.0 | 51.0 | 53.9 | 57.5 |

On C2's branch a block is 4 bytes, so a 16-byte packet needs four good blocks in a row. It holds
about 1.5 to 2.5 s of speech, and none of it is usable until all of it is in, so the spec's 300 to
450 ms of receiver delay can't be met at these rates.

### Does it fit the hidden channel?

Not yet. 40.4 bps with no timing, or 51 to 54 in packets, has to go where C3's measurements put a
perfect code at 7, 11 and 14 bps (0, 3 and 6 dB) for the layout on main. The 2-bit layouts under
trial on `claude/nascosto-c3-race` reach 27, 35 and 46 at best, and could just carry a single stream
at about 6 dB; the gentler ones carry less.

The one idea here that gets near is to let the receiver help. It hears the voice too, so the sender
can name only a class of phones that sound *unlike* each other, and the receiver picks within the
class by ear. `tools/measure_classes.py` tries it on the human clips with noise added:

| Classes | bps, no timing | phones wrong at 6 dB | at 3 dB | at 0 dB | at -3 dB |
|---|---|---|---|---|---|
| all 37 phones | 34.1 | 0% | 0% | 0% | 0% |
| 8 | 31.0 | 5% | 5% | 5% | 7% |
| 6 | 27.5 | 10% | 10% | 11% | 13% |
| 4 | 21.1 | 18% | 20% | 22% | 27% |
| 3 | 17.0 | 25% | 29% | 32% | 40% |
| for comparison: `CtcWords` on the noisy voice, nothing sent | 0 | 17% | 32% | 52% | 76% |

It is an experiment, not in the codec. It is flattered by being told where each phone starts and
ends, and held back by a small classifier. The rates count neither packets nor CRC.

C6 loses a third of the words when 10% of the phones are missing, so 4 classes is likely too few.
Eight look usable, for 31 bps against 34: a small saving, so more hidden bits matter more.

**Suggested trade:** change the gate to no timing at 50 bps at most, which `TokenCodec(timing="none")`
meets, and put the effort into C3's bits. The default stays at 15 ms until the gate changes.

## Recognizers

They run as they would live, 100 ms at a time, behind the `Recognizer` protocol. Phone errors:

| Class | Model | human | synth., everyday | synth., ham | TIMIT sample |
|---|---|---|---|---|---|
| **`CtcPhones`** (a CTC phone model, the gate's kind) | ZIPA small CTC, int8 | **6.4%** | 11.8% | 18.5% | 22.9% |
| **`CtcWords`** (words, then SottoTTS's front end; what the pipeline is measured with) | NVIDIA FastConformer streaming multi, 80 ms ahead, int8 | 3.8% | 6.9% | 19.6% | |
| the same | NVIDIA FastConformer streaming 80 ms, int8 | 3.3% | 4.9% | 14.9% | 20.9% |
| `TinyPhones` | sherpa-onnx keyword spotter zh-en 3M | 10.7% | 43.1% | 32.2% | 21.4% |

- **Timing** of phone starts, median error against the aligner on the human clips: 18, 68, 62 and 18 ms.
- **Delay** from the end of a phone to its event: about 1.0 to 1.2 s (95%: under 1.8 s).
- **Packed at 15 ms**, what they heard takes 70.5, 68.5, 67.3 and 67.8 bps on the human clips.
- `CtcPhones` and `TinyPhones` give no usable word spaces or stress. `spelling.py` puts them back by
  likelihood, about 95% right on known phones, which also brings the rate down from 100 bps.
- `TinyPhones` is the size an embedded transmitter could carry. It meets the 12% on the human clips
  but drops whole stretches of the synthesized ones.

| Model | Source | Size | Licence |
|---|---|---|---|
| ZIPA small CTC (64 M weights) | sherpa-onnx release `asr-models`, `sherpa-onnx-zipa-small-crctc-multi-lang-int8-2026-02-12.tar.bz2` | 71 MB | CC BY 4.0 |
| FastConformer hybrid large streaming multi (114 M) | [NVIDIA on Hugging Face](https://huggingface.co/nvidia/stt_en_fastconformer_hybrid_large_streaming_multi), converted with [tools/export_words_model.py](tools/export_words_model.py); ready to use in [sotto's release](https://github.com/baitisj/sotto/releases/tag/nascosto-words-1) | 132 MB | CC BY 4.0 |
| FastConformer hybrid large streaming 80 ms (114 M) | same release, `sherpa-onnx-nemo-streaming-fast-conformer-ctc-en-80ms-int8.tar.bz2` | 132 MB | NVIDIA's NGC terms of use, says its [NGC page](https://catalog.ngc.nvidia.com/orgs/nvidia/teams/nemo/models/stt_en_fastconformer_hybrid_large_streaming_80ms); so the one above is used |
| KWS zipformer zh-en (3 M) | release `kws-models`, `sherpa-onnx-kws-zipformer-zh-en-3M-2025-12-20.tar.bz2` | 13 MB | Apache-2.0 according to a redistributor; the archive holds no licence file |

`open_recognizer(folder)` picks the class by what the model writes. On the human clips the multi model makes 5.9% word errors 80 ms ahead, and
8.8% and 7.9% at 480 and 1040 ms, so listening further ahead didn't pay.

ZIPA isn't a streaming model. It is run over a sliding window: 4 s back, 0.32 s of new speech,
0.64 s ahead. A custom model replaces it by subclassing `_Base` or by meeting `Recognizer`.

```python
from nascosto.c1_phoneme import CtcPhones, SpeechFrontend, TokenCodec, reference_events
c1 = SpeechFrontend(CtcPhones("path/to/zipa"), TokenCodec(timing="none", packet_bytes=16))
events = c1.unpack(c1.pack(c1.extract(pcm)))
oracle = reference_events()["libri_777_m"]      # no model needed
```

## Where the references come from

- **Human clips.** The words are LibriSpeech's own (`nascosto/data/transcripts.json`) for seven
  clips. The eighth, female_libri198, isn't there; two recognizers that C1 doesn't use agree on it
  but for one word (`data/corpus_text.json`). SottoTTS's front end turns the words into phonemes,
  with ten corrected. So the reference is what a dictionary says, not what a listener heard.
  `CtcWords` spells with the same front end, which helps its score.
- **Times** come from PocketSphinx, a forced aligner. Against TIMIT's hand labels its phone starts
  have a median error of 10 ms, 75% within 20 ms. Against SottoTTS's own timing: 18 ms.
- **Synthesized phrases** (18 clips, 102 s, apart from C7's own set in `nascosto/data/synth`) are
  spoken by SottoTTS (Sweet and Micro), which gives exact phonemes and times. Its sound runs 50 ms
  ahead of its own lengths; `tools/synth.py` allows for that, and C6 should too.
- **TIMIT sample** (NLTK's 160 sentences) has hand labels of what was really said. Even the right
  words, spelled by dictionary, differ from those labels by 17%, so 21 to 23% is close to the floor.
- ZIPA was trained on LibriSpeech among others, and its paper doesn't say which part, so the 6.4%
  may be a little kind. The human set is 98 s in all.

## Remaking the data

`tables.npz` (0.5 MB) holds the predictor and phone lengths. The text is NLTK's Project Gutenberg
selection (public domain, Austen left out because a test clip is hers); the lengths come from six
LibriSpeech clips outside the test set. No test clip was used for training. Tuning used the six clips
and half of the TIMIT sample, with one exception: that ZIPA writes "go" with əʊ was noticed on a test
clip (it lowered the error by 0.2 points). Nothing from TIMIT is in this repository; its licence is
non-commercial.

```sh
pip install numpy soundfile pocketsphinx onnxruntime kaldi-native-fbank sherpa-onnx scikit-learn
python nascosto/c1_phoneme/tools/make_reference.py
python nascosto/c1_phoneme/tools/make_duration_clips.py WAVS
python nascosto/c1_phoneme/tools/train_tables.py GUTENBERG
python nascosto/c1_phoneme/tools/synth.py SYNTH
python nascosto/c1_phoneme/tools/measure.py SYNTH --zipa DIR --words DIR --tiny DIR --timit DIR
python nascosto/c1_phoneme/tools/measure_classes.py TIMIT GUTENBERG --words DIR
```

### The word predictor

`word_tables.npz` (8 MB) is what WordCodec packs words with. It is all whole numbers, so both ends agree on any computer:
- **Two tables**, the chance of each of 65,000 words after the two before it: one as books have it, one as talks do (KenLM trigram models). The coder starts
  halfway between them and leans on whichever foresees the message better, word by word. The receiver does the same, so nothing has to be sent for it.
- **150,000 rarer words,** mostly names. One costs about 23 bits, where its phonemes take about 48. It is found by its sound, and the receiver can then say it as the
  word it is. They cover somewhat more than half of the words that the tables don't have.

[tools/train_word_tables.py](tools/train_word_tables.py) made it and says how, from ten parts of the [Common Pile](https://huggingface.co/common-pile):
- 610 million words of [Project Gutenberg](https://huggingface.co/datasets/common-pile/project_gutenberg) books, in the public domain
- 495 million words of [talks and videos](https://huggingface.co/datasets/common-pile/youtube) whose makers put them under CC BY
- made-up amateur radio exchanges

Any book or video that quotes a test clip was left out whole. **Both ends need the same file:** messages packed with another one can't be read, and that includes
messages from before 2026-12-31.

Whole messages, times and all:

| | the 8 test clips | books it hasn't seen, bits a word | talks it hasn't seen |
|---|---|---|---|
| one table, no rare words (before) | 387 bytes | 9.5 | 9.0 |
| **now** | 365 bytes, 6% less | 9.0 | 8.4 |

For the words alone, trigram bits a word on the test clips, estimated with KenLM where not built:

| Predictor | Bits a word | Size |
|---|---|---|
| one table (before) | 9.3 | 1.7 MB |
| two tables: this one | 9.0 | 7 MB |
| two tables, one more word back, rarer runs kept | 8.6 | about 40 MB |

A memory of the words already said in the message saved under half a percent, and was left out.

`pack` and `unpack` need only NumPy.
