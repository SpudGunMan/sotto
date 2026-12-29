# Nascosto

*Hide a whisper of speech data inside normal analog radio voice so a smart receiver can pull your words out of heavy static—while an old-fashioned radio still hears you normally.*

**Nascosto** (Italian for *"hidden"*) is an experimental amateur-radio voice mode built inside the **Sotto** project. It explores a "mad scientist" question: **can we give ordinary analog Single Sideband (SSB) ham radio a digital "rocket boost" at very weak signal levels without breaking compatibility with 50-year-old analog radios?**

---

## The Problem: Analog Static vs. the Digital Cliff

When you talk on HF (shortwave) radio across hundreds or thousands of miles using **SSB** (Single Sideband—the workhorse analog voice mode of amateur radio):

- **Analog SSB** degrades smoothly as the signal fades. Even in heavy static, a human ear can sometimes pick out rhythm, pitch, and familiar words—until the noise finally swallows consonants like *s*, *t*, *k*, and *f*, and the voice turns into mush.
- **Digital voice modes** sound crystal-clear right up until the signal gets too weak—and then they hit a **"digital cliff"** and drop out completely. Plus, anyone listening on a regular analog radio hears nothing but robot buzz.

**Nascosto tries to get the best of both worlds:** transmit normal analog SSB voice, but hide tiny, super-compact clues about *what sounds you are saying* inside parts of your voice that human ears barely notice.

---

## How Nascosto Evolved from the Sotto Family

Nascosto didn't start from scratch—it snaps together three ideas that already grew up inside the **Sotto** ecosystem:

1. **Sotto (the voice codec):**
   Sotto was built to squeeze human speech into tiny bitrates (down to 1200 bits/sec and below) for small handheld radios. Instead of recording raw audio waves, Sotto models speech the way your vocal tract makes it: a **pitch** (how fast your vocal cords vibrate), a **spectral shape** (20 frequency bands shaped by your mouth and tongue), and **hiss** (the airy noise of consonants like *s* and *sh*).
2. **SottoTTS (tiny phoneme-to-speech synthesis):**
   Next came SottoTTS (`c/tts/stts_net.c`), neural voices as small as **8–17 KB** (smaller than a single phone photo!) that turn a list of **phonemes**—the ~64 basic building-block sounds of English—directly into Sotto's 20-band speech parameters. It runs using integer math alone, small enough for microcontrollers like an ESP32.
3. **Sotto's Harmonic Phase Watermark (`docs/watermark.html`):**
   To send a ham radio callsign through an analog FM repeater without adding audible beeps, Sotto developed a trick: gently nudging the **phase** (exact timing alignment) of the **odd harmonics** (higher overtones between 500 and 2600 Hz) during vowels—packing **4 bits every 32 milliseconds** invisibly into normal speech.
4. **Nascosto (putting it all together for HF SSB):**
   Nascosto asks: *What if we replace that repeating callsign in the harmonic watermark with a live stream of SottoTTS phonemes—and at the receiver, combine those hidden phonemes with whatever pitch and voice energy still pokes through the static?*

```mermaid
flowchart LR
  M["Your Voice (Mic)"] --> A["1. Spot the phonemes (~45 bits/sec)"]
  M --> B["2. Nudge odd-harmonic phases (500-2600 Hz)"]
  A -->|"Error-protected bits"| B
  B --> R["Standard SSB Radio TX"]
  R -->|"Static, fading, slight detuning"| OLD["Legacy Analog Radio (hears normal voice!)"]
  R -->|"Static, fading, slight detuning"| RX["Nascosto Receiver"]
  RX -->|"Hidden phonemes + surviving pitch & tone hints"| S["Blend real voice + SottoTTS synth"]
  S --> OUT["Clean, Intelligible Voice"]
```

---

## How the Secret Signal Works (Without Ruining Your Voice)

### 1. Overtones and the Ear's "Blind Spot"
When you say a vowel like *"ahhh"*, your vocal cords vibrate at a base pitch $f_0$ (say, 140 times per second for a lower voice, or 220 for a higher voice). Like a guitar string, your voice also produces a ladder of **harmonics** (overtones) at $2f_0, 3f_0, 4f_0, 5f_0, \dots$

Your ear is *amazing* at noticing how loud each overtone is (that's how you tell *"ee"* from *"oo"*). Surprisingly, your ear is almost completely deaf to small shifts in the **phase** (whether an overtone wave starts slightly earlier or later) of individual higher overtones—as long as those shifts happen smoothly.

Nascosto leaves the **even harmonics** ($2f_0, 4f_0, 6f_0, \dots$) alone as reference mileposts, and gently turns the **odd harmonics** ($3f_0, 5f_0, 7f_0, \dots$) between 500 and 2600 Hz to encode `0` or `1` bits.

### 2. Surviving Radio Detuning Automatically
On HF SSB, the receiving radio's tuning knob is almost never exact—it's usually off by 10 to 80 Hz, which shifts every overtone up or down by the same offset $\Delta f$. Radio filters also delay different frequencies slightly.

By measuring each odd harmonic's phase *relative to the average of its two even neighbors* (called the **second phase difference**):

$$D_k = \phi_k - \tfrac{1}{2}(\phi_{k-1} + \phi_{k+1})$$

both constant tuning phase errors and linear filter delays **cancel out automatically**. The receiver estimates the pitch $f_0$ and tuning offset $\Delta f$ together from the harmonic spacing, then reads out the hidden bits.

### 3. Vowels Carry Cargo for Quiet Consonants
Unvoiced consonants like *s*, *t*, *p*, and *f* are just puffs of air—they have no musical harmonics, so you can't hide phase bits inside them. Instead, Nascosto treats voiced vowels like little cargo trucks: the phoneme stream is buffered slightly (~300–400 ms) and protected with error-correcting codes so each vowel carries the phoneme IDs for *both* itself and the quiet consonants next to it.

### 4. Rebuilding the Voice Without Hallucinating
At the receiver, Nascosto doesn't throw away your real voice:
- **Strong signal:** You hear your normal analog SSB voice.
- **Medium static:** The decoded phonemes guide a smart noise filter so your real voice comes through cleaner.
- **Heavy static (buried in noise):** Nascosto smoothly cross-fades into **SottoTTS** synthesis—but instead of sounding like a generic robot, it steers the synthesizer with **your actual pitch, rhythm, and whichever frequency bands still peek above the static**.

---

## Standing on the Shoulders of Giants (Prior Art)

Nascosto sits at a unique crossroads of four well-studied ideas in radio and speech science:

| Research Area | Notable Prior Work | How It Relates to Nascosto |
|---|---|---|
| **Hidden side-info in legacy voice** | **Geiser, Jax & Vary (RWTH Aachen, 2005)** hid 100–300 bps of high-frequency voice clues inside old telephone audio so upgraded phones sounded wideband while old phones worked normally. **Eurocontrol / ATC watermarking** hid callsigns inside aviation radio voice. | Same core trick (backward-compatible side information), but they aimed at *clean* channels (making good audio sound richer or showing text), whereas Nascosto aims at pulling speech out of *heavy HF static*. |
| **Ultra-low-bitrate phonetic vocoders** | **Picone & Doddington (1989)**, **Lee & Cox (2001)**, and **McCree (2006)** proved you can transmit understandable speech at ~150–300 bps by recognizing phonemes at the sender and resynthesizing them at the receiver. | Proves the ~50 bps phoneme budget is real—but pure phonetic vocoders replace the audio completely, so analog radios can't hear them. |
| **Cliff-free HF digital voice** | **FreeDV RADE (David Rowe VK5DGR & Jean-Marc Valin, 2024–2026)** uses a neural "Radio Autoencoder" over HF OFDM to beat analog SSB at weak signals with smooth analog-like fadeout instead of a hard digital cliff. | Shares Nascosto's weak-signal HF goal and graceful degradation—except RADE replaces the SSB waveform with OFDM data, whereas Nascosto stays listenable on legacy analog SSB rigs. |
| **Hybrid AI speech restoration** | Recent **generative + predictive enhancers** (such as **GAP-URGENet**, 2026) blend traditional noise filtering with neural speech resynthesis. | Very similar to Nascosto's receiver blender—except receiver-only AI enhancers **hallucinate plausible-sounding wrong words** in heavy static (bad for callsigns and numbers!). Nascosto's hidden transmitter phonemes anchor the reconstruction to what was *actually said*. |

**The big open experiment:** Every piece works on its own, and the central scientific question Nascosto is built to test is whether the hidden harmonic-phase data channel can reliably decode **3–6 dB deeper into static** than raw human SSB listening under real HF detuning, filter distortion, and fading.

---

## Project Architecture & Status

Nascosto is split into seven cleanly isolated components (`C1`–`C7`) behind frozen interfaces (`contracts/`) so multiple developers or agents can build and test each piece independently—starting on a **desktop PC** (Python + C99) with an **ESP32** as the first embedded radio target.

- Full technical specification, frozen interfaces, and automated speech-quality gates (STOI, PESQ, Whisper WER): [`SPEC.md`](SPEC.md)
- Frozen Python & C99 contracts: [`contracts/`](contracts/)
- 8-voice 16 kHz evaluation corpus manifest: [`data/corpus_manifest.json`](data/corpus_manifest.json)

### Quick Check (Wave 0)
```sh
python3 -m pytest -v nascosto/tests/test_contracts.py
```

---

## License

MIT (matching Sotto).
