# The neural voice

C6's synthesizer plays the received pitch, loudness and spectrum, filled in from the phonemes, on sotto's parametric
vocoder. That vocoder is the limit: it makes even clean speech score only 0.85 in STOI. This folder replaces the voice, not
the idea. It takes the same two things, the noisy audio and the words that came with it, and makes speech of both at once.

```python
from nascosto.c6_neural import NeuralVoice
from nascosto.pipeline import receive

voice = NeuralVoice("path/to/nascosto-voice")       # keep it: loading takes a second
got = receive(audio, voice=voice)
```

Without `voice` the receiver uses C6's own synthesizer, which needs no download.

## How it works

1. **Where each phoneme is** (`place.py`, `place.onnx`). One network listens to the received audio, another reads the whole
   phoneme string, and their dot products say how well each 11 ms frame fits each phoneme of this very sentence. The best
   way to say them in order, with likely lengths and pauses between words, is then found exactly. The message carries no
   times, so this matters most: with C6's own aligner, or a network that didn't know the sentence, the same voice got two
   to three times as many words wrong.
2. **Clean spectrum** (`mel.onnx`). It sees the received audio finely enough to see single harmonics (23 Hz), and the
   phoneme of each frame. Where harmonics stand out of the noise it follows them; where they don't it knows what should
   be there. It also learns the talker's voice from the parts it can hear, and fills in what sideband never carried, below
   300 and above 2700 Hz. A frame may also have no known phoneme, and it then does what it can by ear.
3. **Sound** (`vocos.onnx`). [Vocos](https://github.com/gemelo-ai/vocos) plays the spectrum at 24 kHz.

## Results

Eight test clips, one set of noise, the messages delivered whole, from the real recognizer. Word errors in percent, then STOI:

| | -3 dB | 0 | 3 | 6 | 9 | fading, 3 dB |
|---|---|---|---|---|---|---|
| plain SSB | 78, 0.49 | 44, 0.53 | 26, 0.58 | 17, 0.63 | 11, 0.66 | 43, 0.56 |
| C6's own voice | **11**, 0.52 | 12, 0.55 | 12, 0.58 | 14, 0.61 | 16, 0.64 | 12, 0.56 |
| **neural voice** | 13, **0.70** | **10, 0.77** | **7, 0.81** | **7, 0.83** | **5, 0.85** | **10, 0.79** |

- C6's own voice says the words clearly, but in its own way at every level. This one gets closer to the talker as the signal gets better, so it
  also beats plain SSB at 6 and 9 dB, and the receiver no longer goes back to plain SSB there.
- At -3 dB it gets no more words right than C6's own voice. Below that, C6's own voice is ahead (`pipeline/README.md`).
- DNSMOS, a model of how good speech sounds to people, at 0 dB: 3.1. C6's own voice 3.0, plain SSB 1.4, the clean recordings 3.3. **One listener's ear
  counts for more, and hasn't been asked yet.**
- It needs the message. Without one it mumbles (84 to 99% word errors), so the listener then hears the audio as received.
- 0.7 s for a 12 s message on one core.
- Phonemes within 60 ms of their place: 95% on held-out speech.
- Tried and left out: training the spectrum against a critic that looks for blurred speech (GAN). Word errors, STOI and DNSMOS were no better.

## Files and licences

| file | size | from |
|---|---|---|
| `place.onnx` | 23 MB | trained here |
| `mel.onnx` | 28 MB | trained here |
| `vocos.onnx` | 54 MB | [charactr/vocos-mel-24khz](https://huggingface.co/charactr/vocos-mel-24khz), MIT, converted by `train/export.py` |

Our two learned from [LibriTTS-R](https://huggingface.co/datasets/mythicinfinity/libritts_r) (CC BY 4.0, Koizumi et al.,
2023: LibriVox readings, cleaned up by Google), sent through C3's hiss and C4's channel with random noise, fading, filters
and levelling. The talkers of the eight test clips were left out. They run with onnxruntime.

## Training again

All on a CPU; 4 cores are enough. `train/prepare.py` makes the examples, `train/fit.py` trains, `train/export.py` writes the
ONNX files. In order:

```
V=vocos-mel-24khz                                     # config.yaml and pytorch_model.bin
python -m nascosto.c6_neural.train.export $V --filters
python -m nascosto.c6_neural.train.prepare $V speech 1000 1 libritts_r/*.parquet
python -m nascosto.c6_neural.train.fit place place.pt 90 speech/HELD_OUT.pkl speech/OTHERS*.pkl
python -m nascosto.c6_neural.train.fit where place.pt speech/*.pkl
python -m nascosto.c6_neural.train.fit mel mel.pt 120 speech/HELD_OUT.pkl speech/OTHERS*.pkl
python -m nascosto.c6_neural.train.export $V place.pt mel.pt nascosto-voice
```
