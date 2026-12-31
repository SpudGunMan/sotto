# sotto

Open 2400 bps digital voice for FM radios: a vocoder, channel coding and a
constant-envelope modem path, built to run on small fixed-point DSPs (first
target: the TI C5517 in the Yaesu FTM-300D).

## Why sotto

The radios people already own can't run neural voice codecs: a Yaesu FTM-300D has a 200 MHz TI C5517 DSP with 320 KB of RAM, and OpenRTX/M17 handhelds such as the TYT MD-UV380 have a 168 MHz Cortex-M4. sotto v3.8 fits both (in simulation). Decoding the same 2400 bit/s bits, stock FARGAN, Opus's neural vocoder, scores level with sotto's decoder (wideband PESQ 1.77 against 1.78) at about 305 million multiply-adds per second and 811 KB of weights, too much for either radio; without sotto's 4-8 kHz hiss index it drops to 1.63. See `docs/fargan-study.md`.

## Listen

Compare sotto with Codec 2 and with Fusion-style protection over a simulated weak mobile signal, for male and female voices: **https://baitisj.github.io/sotto/** (the page is `docs/index.html`; the FLAC files are in `docs/samples/`). The page decodes its sotto v3.8 clips in your browser from the received bits, with the C decoder compiled to WebAssembly (`c/wasm/`).

## Build libsotto

You need a C compiler and `make` (and `cmake` for `make check`, which builds Codec 2 for the
Python model's tests). libsotto needs nothing but libm. Python is not needed: the C tables generated from
`sim/data/` (codebook, hiss band, fixed-point tables) are committed. From the top of the
repository:

```sh
make                      # libsotto and the tools in c/
make check                # C API test, table check, a v3.7 copy in build/c37, Codec 2 for c2sim, then the Python tests (needs the Python packages below)
sudo make install         # PREFIX=/usr/local by default; then run sudo ldconfig on Linux
```

`make` produces `c/libsotto.so` (soname `libsotto.so.0`), `c/libsotto.a`, and two command-line
tools that read and write raw files:

```sh
sox talk.wav -r 8000 -c 1 -b 16 -e signed -t raw talk.raw   # 8 kHz, 16-bit mono
c/sotto_enc talk.raw talk.bit                     # 6 bytes per 20 ms frame (2400 bit/s)
c/sotto_dec talk.bit out.raw
```

After `make install`, build a program against it with
`cc app.c $(pkg-config --cflags --libs sotto)` and `#include <sotto.h>`. The header documents
the API and the input level the codec expects (speech near −26 dBFS).

- libsotto is MIT all the way through. Its sinusoidal analysis and synthesis are sotto's own
  (`c/sotto_model.c`, `c/sotto_nlp.c`, written from `docs/sinusoidal-core.md`) and its FFT is
  kiss_fft (`c/kissfft/`, BSD-3, Mark Borgerding: keep `c/kissfft/COPYING` with binaries). Until
  2026-11-29 it linked libcodec2; the frames and decoded samples are the same as then.
- The committed `c/sotto_codebook.c`, `c/sotto_hiss_tables.c` and `c/fixed/fx_tables.c` are
  written by `tools/export_codebook_c.py`, `tools/export_hiss_c.py` and `tools/gen_fx_tables.py`.
  After changing a generator or its `.npz` data, run `make tables` (needs numpy and scipy) and
  commit the result; `make check-tables` (also part of `make check` and CI) fails when they
  disagree. Integers must match exactly; floating-point values may differ in their last digits,
  because ARM and x86-64 round some of them differently.
- The library speaks one bitstream, v3.8 by default (`sotto_format()` says which): v3.6's
  8 kHz frames plus the 4-8 kHz hiss band. Its encoder is v3.10, which only picks frames
  better, so any v3.8 decoder plays them. `make clean all VARIANT=v3.7` builds the 8 kHz
  codec without the hiss band, `VARIANT=v3.6` v3.6's encoder, `VARIANT=v3.5` the older
  bitstream (its codebook is generated at build time, so it needs Python with numpy). The
  versions and what each changed are in [CHANGELOG.md](CHANGELOG.md).
- `make check` also builds `build/c37` (`make c37`), a `VARIANT=v3.7` copy of `c/`: the plain
  sotto 1200 / 600 / 400 codecs the K6 plays run on the v3.7 core, while `c/` is v3.8.
- **Golden outputs** (`tools/golden.py`, `tests/golden/`): for two voices, every
  release-candidate mode's encoder frames, its fixed-point decoders' sample hashes and its float
  decoder's PESQ are stored, and `make check` (and CI) fails when any of them moves. A cleanup
  should move nothing. When a change is meant to change the sound, run
  `python tools/golden.py --update`, commit `tests/golden/`, and say in the PR what PESQ did.
- `make distclean` also removes the Codec 2 build (`make codec2`, for the research tools). More detail is in `c/README.md`.

### Python

`make check` and `make tables` need the packages in `requirements.txt` (some research tools
import more, scikit-learn for example). On Ubuntu, x86-64 or ARM (`pesq` is compiled during the install, so it needs the Python headers):

```sh
sudo apt install build-essential cmake python3-dev python3-venv
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
make check PYTHON=.venv/bin/python
```

- `PYTHON=` picks the Python for `make check`, `make tables` and `make check-tables`.
- An old system setuptools can't build `pesq` (it fails with `install_layout`); a venv avoids it.
- If numpy dies with `Illegal instruction` on an ARM machine, its OpenBLAS picked code for a CPU
  feature the machine lacks. The Makefiles set `OPENBLAS_CORETYPE=ARMV8` on 64-bit ARM Linux to
  avoid that. When you run a Python tool or `pytest` yourself, `export OPENBLAS_CORETYPE=ARMV8` first.
- Nascosto's desktop window also needs `PySide6`.

## Contents

- `modem/`: the **softmodem**. It sends and receives YSF frames carrying sotto voice through a radio's 9600 data port and a sound card, or through an SDR (IQ). `python -m modem tx voice.bit tx.flac`, then `python -m modem rx rx.flac voice.bit`. See `docs/softmodem.md`.
- `sim/sotto_lr.py`, `c/sotto_lr.c`, `c/fixed/sotto_fx_lr.c`: **sotto 1200**, 48 bits per 40 ms on the v3.7 core, for the K6 pager at FFSK 1800 baud (`sotto_enc -1200`, `sotto_dec -1200`). PESQ 2.58 against Codec 2 1200's 2.16 on 16 held-out voices. See `docs/sotto-1200.md`.
- `c/fixed/sotto_fx_slim.c`: a **slim sotto 1200 encoder** for the K6's Cortex-M0: the same superframes from 30 MHz and 3.3 KB of state where the full fixed-point encoder needs 708 MHz and 34 KB, for 0.06 PESQ (2.71 against 2.78 over 35 voices). Switches for headset input (`SLIM_SUBH`) and a cheaper envelope FFT (`SLIM_RFFT`). See `docs/sotto-slim.md`.
- **sotto squish**: the full fixed-point encoder's analysis made about a fifth cheaper (`-DSOTTO_SQUISH`), with the slim encoder's coder, for mid-sized cores. It runs on the UV-5R Mini at 75 % of real time at 120 MHz, within 0.04 PESQ of the full encoder, and keeps low voices' pitch through a Bluetooth headset. See `docs/sotto-squish.md`.
- `sim/sotto_vlr.py`, `c/fixed/sotto_fx_vlr.c`: **sotto 600 and sotto 400**, 48 bits per 80 or 120 ms on the same v3.7 core (Python reference and fixed-point decoder, 56 MHz on the K6's Cortex-M0; tables trained by `tools/train_vlr.py`). sotto 600 scores PESQ 2.09 / ESTOI 0.69 against Codec 2 700C's 1.91 / 0.61; sotto 400 is level with 700C. See `docs/sotto-vlr.md`.
- `sim/sotto_prog.py`, `tools/prog_race.py`: **streamed and progressive delivery** of the same frames. A stored clip can go out in scans (pitch, energy and the first shape stage of every other frame first), so a receiver has an intelligible rough copy of the whole clip after 24% of a sotto 2400 clip's air time and the exact streamed clip at the end; under packet loss it degrades more gently than the streamed order. Design and K6 packet signalling: `docs/sotto-progressive.md`.
- **The Baofeng UV-K6 firmware** (the K6 voice pager, its C library and modules, the Aura patch, the K6 softmodem `modem.k6` and the bench tools) moved to [baitisj/blowfang](https://github.com/baitisj/blowfang) on 2026-11-09, with its history. Paths such as `c/k6/`, `firmware/k6-aura/`, `tools/k6_*` and `docs/k6-*.md` that comments and docs here still mention are in blowfang. Blowfang uses this repository as a git submodule for the codec.
- `tts/`: **sotto-tts**, a text-to-speech prototype whose output is sotto 1200 superframes: English letter-to-sound rules, timing and intonation rules (or duration and pitch trees trained on Kokoro reading sentences, 3.6 KB), and a 493-byte robotic phoneme table or a 37 KB diphone table cut from Kokoro af_sarah speech, plus 5 KB of whole-word callsign units (machine word error on Harvard sentences 46% and 15%). `python -m tts.synth "This is AG7EW." --wav out.wav`. See `docs/sotto-tts.md`. The same synthesiser in C is `c/tts/` (text to superframes on the K6's fixed-point coder), and `docs/tts.html` runs it in the browser as WebAssembly.
- `tests/`: `python -m pytest tests`.
- `c/`: the **C port** of the sotto v3.7 encoder and v3.6 decoder (float, needs only libm), built as `libsotto` by `make` (see Build libsotto above). See `c/README.md` and `docs/c-port.md` for the plan to run it on the radio's DSP.
- `tools/listening/` and `docs/listening-tests.md`: the blind A/B listening-test pages used to check each codec change by ear.
- `tools/build_codec2.sh`: builds libcodec2, c2enc, c2dec and c2sim into `build/codec2/src` for the research tools and the Python model's tests (`make codec2`; `make check` runs it).
- `sim/`: a C4FM (4-level FSK over FM) link simulator with Rayleigh and two-path
  fading; an FEC race (`fec_race.py`); a waveform race (`waveform_race.py`, `vw_race.py`); and an
  end-to-end speech test through the softmodem (`audio_race.py`, needs the Codec 2 build).
- `tools/env_vq_lab.py` and `docs/envelope-vq.md`: how much the 34-bit envelope quantizer loses in sotto's own decoder, and the v3.8 encoder's peak-weighted shape pick (+0.044 NB PESQ, decoder unchanged).
- `tools/fargan_study.py` and `docs/fargan-study.md`: sotto's decoder against Opus's FARGAN neural vocoder on the same bits (needs a separately built Opus `fargan_demo`).
- `tools/score_samples.py`: PESQ (narrowband) and ESTOI scoring of coded clips
  against the originals.
- `codec/codec2/`: our working fork of Codec 2 (LGPL-2.1), where the oracle experiments and the 2400 bps improvements happen.
- `docs/course/`: **How sotto works**, an illustrated beginner course (about 10th-grade level) with a glossary. Figures and demos are rebuilt by `tools/course_figures.py`. Online at https://baitisj.github.io/sotto/course/.
- `docs/`: design memos (TWELP survey, Codec 2 improvement plan, FEC race, waveform race,
  softmodem, audio results). The handheld survey (which radio to run sotto on first) moved to blowfang's
  `docs/ht-survey.md`.
- `c/fixed/cm4/` and `tools/cm4_build.sh`: a Cortex-M4 cycle bench for the fixed-point code
  (STM32F405, as in the MD-UV380/390); results in `docs/c-port.md`.

## Rules

- No third-party code with incompatible licenses (for example the STANAG 4591
  reference code). No Yaesu firmware or images.
- Python dependencies are in `requirements.txt`; see [Python](#python) under Build libsotto.
- Audio is stored as 16-bit FLAC. `sim/` writes it with [HamFLAC](https://github.com/baitisj/hamflac) when the `hamflac` binary is on PATH or in `$HAMFLAC`, and with soundfile otherwise.

## License

- Everything outside `codec/` is MIT (see `LICENSE`), except kiss_fft in `c/kissfft/`, which is
  BSD-3 (Mark Borgerding, see `c/kissfft/COPYING`). libsotto, its tools and the WebAssembly
  builds contain only these two.
- `codec/codec2/` is a fork of Codec 2 and stays **LGPL-2.1** (see `codec/README.md` and `codec/codec2/COPYING`). It is used only by the research tools and tests, not by libsotto.
