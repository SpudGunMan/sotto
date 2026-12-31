# Nascosto Studio

A desktop app to try Nascosto on real audio: record a voice, look at it and listen, encode it, send
it to a transmitter (keying the radio through rigctld), receive it, decode it and compare.

![Nascosto Studio decoding a simulated take](studio.png)

```sh
python -m nascosto.studio                      # the window
python -m nascosto.studio --backend loopback   # no sound card needed
python -m nascosto.studio --selftest           # headless loopback round trip (exit 0 if blocks arrived)
```

Run it from the repository root (it needs `tts/` for SottoTTS's symbol table).

## What you can do

| Step | How |
|---|---|
| Record | Hold the record button or hold Space anywhere outside a text box. Untick "hold" to click start and stop instead. The level meter shows the input peak. |
| Review | Each take has a waveform (seconds ruler, peak, CLIPPED warning) and Play, Save and Load. Click Play again to stop. |
| Encode | `Encode ▸` (Ctrl+E) turns the recorded voice into marked audio. Shaded bands on its waveform are the 32 ms slots that carry Mode H bits. The line under it says what went out and what didn't fit. The voice is compressed and levelled first, so the marked take is louder and more even than the recording; "Compress and level the voice before marking" in the Codec tab turns that off (`pipeline` codec only). |
| Send | `Send` keys the radio (with rigctld), waits the lead-in, plays the marked audio to the transmitter device, waits the tail and unkeys. Escape or `Stop sending` cuts it short. |
| Receive | `Receive` records the receiver device until you click it again. With "Record the receiver while sending" (Audio tab) every Send records the receiver too, and fills in where the message starts. |
| Simulate | `Simulate channel ▸` puts the marked audio through C4's HF channel (Channel tab) straight into Received, with no audio devices. |
| Decode | `Decode ▸` (Ctrl+D) reads the received audio and rebuilds the voice. The button fills from left to right as it goes: an estimate from the take's length and how long the last decode took on this computer, so it slows near the end when a take needs longer. Click it (or Ctrl+D) while it's decoding to cancel; it asks first, and keeps decoding until you say so. It gives two takes. **4a** is the synthetic voice by itself. **4b** is the boosted result: what the pipeline judges best to listen to. With the neural voice (see below) that is the neural voice whenever the whole message arrived, on strong signals too, so 4a and 4b are the same. With C6's own synthesizer, 4b is its voice on a weak signal and the received audio on a strong one. When part of the message is missing, 4b is always the received audio as it came. The two are never mixed at once, because that is harder to understand than either alone. The line under 4b says which it is. The words that arrived show under 4b: `·` between packets, `…` for a lost one, `/phones/` for a word that was spelled out. |

"Message starts at" next to Receive is where the sender's take begins in the received audio. The
receiver only knows the sender's clock to within 2.05 s, so set it to within a second when you load
or record a take by hand; words land about 2 s off otherwise.

On a short screen the takes scroll as one column; the record button and the log stay put. A
finished step scrolls to its result. The wheel only changes a number box or drop-down you've clicked.

## Codecs

| Codec | What it runs |
|---|---|
| `auto` (default) | `pipeline` when `nascosto.pipeline` has `transmit`/`receive`, else `standin` |
| `pipeline` | The Wave 2 chain, `nascosto.pipeline.transmit(pcm, frontend=, events=, cfg=)` and `receive(audio, cfg=, starts_at_s=)`: adaptive block spans, 16-byte packets, treble lift |
| `standin` | The components joined as [c2_fec/HISS.md](../c2_fec/HISS.md) shows: C1's WordCodec in 8-byte packets, one per C2 hiss block (8 bytes every 4.1 s), C3's hiss and Mode H, C5 reading both, C6 rebuilding |
| `passthrough` | Nothing: tries the audio path and push to talk |

Phonemes come from one of:

- **Typed words**: type what you said in the box beside Encode (Encode asks for it if it's empty). The words are spread over the speech in the take by SottoTTS's expected word lengths, and C6's aligner lines them up on receive. No model needed.
- **C1's recognizer**: hears the words itself, so nothing is typed. Press `Get the recognizer` beside Encode once: it downloads the word model from [sotto's release](https://github.com/baitisj/sotto/releases/tag/nascosto-words-1) (132 MB, NVIDIA's, CC BY 4.0, checked against pinned SHA-256s) and, if this Python lacks it, `sherpa-onnx` (needs pip), then switches to it. If you got the earlier ZIPA model this way, the button says `Get the better recognizer`. Everything goes under `~/.local/share/nascosto-studio/`; delete that folder's `models/` and `python-3.x/` to undo it. A model you already have works too: point the Codec tab at its folder. Words it isn't sure of go out spelled as phones. The model stays loaded between takes.
- **Test pattern** (stand-in only): known bytes, so Decode can count how many blocks came back right.

## The neural voice

Press `Get the voice` beside step 4a once. It downloads the [neural voice](../c6_neural/README.md) from
[sotto's release](https://github.com/baitisj/sotto/releases/tag/nascosto-voice-1) (105 MB, checked against pinned
SHA-256s) and, if this Python lacks it, `onnxruntime` (needs pip), into `~/.local/share/nascosto-studio/`. From then on
Decode speaks with it: it makes the voice from the received audio and the hidden words together, so it sounds like the
talker. Untick "Decode with the neural voice" in the Codec tab to compare with C6's own synthesizer. If you have the
files already, set `NASCOSTO_VOICE` to their folder.

Decoding takes about 1.3 s of CPU a second of audio and runs in the background.

## Audio

| Backend | Devices |
|---|---|
| `pipewire` | Every PipeWire source and sink, plus each sink's monitor. Uses `pw-cat` and `pw-dump` from the pipewire package; streams ask for 16 kHz mono and PipeWire converts. |
| `loopback` | In the app: `Loopback transmitter` goes through C4's HF channel (Channel tab) to `Loopback receiver`. `Test speech: <clip>` inputs play a corpus clip as if it were a mic. Keep some noise in the channel: a nearly noiseless take can fail to decode (a receiver weakness the pipeline thread found). |
| `sounddevice` | PortAudio, for machines without PipeWire's tools (`pip install sounddevice`). |

For a loopback through real audio devices, make a PipeWire null sink, send to it and receive from
its monitor:

```sh
pw-cli create-node adapter '{ factory.name=support.null-audio-sink node.name=nascosto-null media.class=Audio/Sink audio.position=[FL FR] object.linger=true }'
```

## The IC-7100

1. Its USB port shows up as two things: a serial port for CI-V and a "USB Audio CODEC" sound card.
   Pick the codec as both "To transmitter" and "From receiver" in the Audio tab.
2. Let rigctld own the CI-V port, for example `rigctld -m 3070 -r /dev/ttyUSB0 -s 19200 -t 4532`
   (3070 is Hamlib's IC-7100). On hamlet a rigctld service already listens on 127.0.0.1:4532.
3. In the radio's Connectors set menu, make the USB audio the modulation source for the mode you use
   (for SSB voice, the DATA OFF MOD input set to USB), and set the USB MOD level. Start with the
   Transmit level at -6 dB and RF power low, and watch ALC.
4. Radio tab: "rigctld over the network", host and port, then `Test connection`. Tick
   `Transmit enabled` when you mean to transmit.

To try push to talk with no radio: `rigctld -m 1 -P RIG -t 4532` (Hamlib's dummy rig; `-P RIG`
lets it take PTT commands).

## Safety

- `Transmit enabled` starts off every time; it is never saved.
- With rigctld, Send reads the frequency first and refuses outside the US amateur bands (unless the
  Radio tab allows any frequency) and always in the aviation band, 108 to 137 MHz.
- A take longer than the transmit limit (default 120 s) is refused, and a watchdog unkeys at the
  limit whatever else happens. Unkeying is checked by reading PTT back, and retried.
- Closing the window stops a send and unkeys.
- Every transmission is logged to `~/.local/share/nascosto-studio/txlog.csv` (UTC time, frequency,
  mode, seconds). Identify as usual: the app adds no ID.

## Install

On Arch (hamlet): `pacman -S pyside6 python-numpy python-scipy python-soundfile pipewire hamlib`,
or a virtual environment with `pip install -r nascosto/studio/requirements.txt`. Settings live in
`~/.config/nascosto-studio/settings.json`.

## Layout

| File | What |
|---|---|
| `session.py` | The workflow with no window: record, encode, send (PTT, watchdog, log), receive, decode, simulate |
| `codec.py` | `PipelineCodec`, `StandInCodec`, `PassthroughCodec` |
| `audio/` | `pipewire.py`, `loopback.py`, `sounddev.py` behind one interface (`base.py`), all 16 kHz mono float32 |
| `recognizer.py` | Downloads C1's recognizer |
| `voice.py` | Downloads the neural voice |
| `ptt.py` | `NullPtt`, `RigctlNetPtt` and the band guard |
| `config.py`, `take.py` | Settings and takes |
| `gui/` | The PySide6 window, waveform view and the button that fills |
| `tests/` | Core, codecs (a stand-in round trip through the loopback channel) and the window offscreen |

Only `gui/` imports Qt. `python -m pytest -q nascosto/studio/tests` runs them all (the window
tests skip without PySide6, the live PipeWire test needs `NASCOSTO_PIPEWIRE_TEST=1`).
