"""The synthesized set: phrases spoken by SottoTTS, with the phonemes and times it really used.

    python nascosto/c1_phoneme/tools/synth.py OUT_DIR       writes 16 kHz WAVs and events.json

Builds c/tts first if needed (make -C c/tts). The voice's own duration output gives each symbol's
length in 20 ms frames, so nothing here depends on an aligner. The network gives stress marks and
word spaces a frame or more too; timeline.py gives them none, so a stress mark's frames go to the
phone after it and a word space's to the phone before it.

The sound runs ahead of those lengths by 50 ms: docs/sotto-tts.md found that for Kokoro, which
taught the voice its timing. The events here are moved to where the sound is.
SPDX-License-Identifier: MIT
"""
import json
import os
import subprocess
import sys
import tempfile

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, ROOT)
from nascosto.c1_phoneme import symbols as S, timeline  # noqa: E402
from tts.stts_frontend import text_to_ids  # noqa: E402

FRAME_MS, AHEAD_MS = 20, 50
VOICES = ("sweet", "micro")


def phrases():
    with open(os.path.join(HERE, "..", "data", "synth_phrases.json"), encoding="utf-8") as f:
        d = json.load(f)
    return [(f"{kind}{k}", kind, text) for kind in ("everyday", "ham") for k, text in enumerate(d[kind])]


def events(ids, frames):
    """Timed events from the voice's frames per symbol."""
    ms = [FRAME_MS * f for f in frames]
    elems = timeline.parse(ids)
    first = [e.a for e in elems]
    own = [0] * len(elems)
    for k, t in enumerate(ms):
        j = int(np.searchsorted(first, k, side="right")) - 1     # the element that holds k or precedes it
        if j < 0 or ids[k] in S.STRESS:
            j += 1
        e = elems[min(j, len(elems) - 1)]
        if e.is_break and ids[k] == S.SPACE and k == e.a and j:
            j -= 1
        own[min(j, len(elems) - 1)] += t
    own[0], own[-1] = own[0] - AHEAD_MS, own[-1] + AHEAD_MS         # "^" and the closing pause
    return timeline.build(ids, elems, np.cumsum(own).tolist())


def speak(text, voice):
    """(16 kHz float32, events)"""
    cli = os.path.join(ROOT, "c", "tts", "stts_cli")
    if not os.path.exists(cli):
        subprocess.run(["make", "-C", os.path.dirname(cli)], check=True, stdout=subprocess.DEVNULL)
    ids = text_to_ids(text)[0]
    with tempfile.TemporaryDirectory() as t:
        head, raw = os.path.join(t, "head"), os.path.join(t, "raw")
        subprocess.run([cli, "-head", head, "-pcm", raw, os.path.join(ROOT, "c", "tts", "voices", voice + ".stts"),
                        *map(str, ids)], check=True, stdout=subprocess.DEVNULL)
        with open(head) as f:
            frames = [int(v) for v in f.readline().split()]
        x8 = np.fromfile(raw, "<i2").astype(np.float32) / 32768
    if len(frames) != len(ids):
        raise RuntimeError(f"{len(frames)} lengths for {len(ids)} symbols")
    spec = np.fft.rfft(x8)                      # 8 -> 16 kHz
    x = np.fft.irfft(np.concatenate([spec, np.zeros(len(x8) + 1 - len(spec))]), 2 * len(x8)) * 2
    return (x / max(1e-9, np.abs(x).max()) / 2).astype(np.float32), events(ids, frames)


def main():
    import soundfile
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    table = {}
    for name, _, text in phrases():
        for v in VOICES:
            x, ev = speak(text, v)
            soundfile.write(os.path.join(out, f"{name}_{v}.wav"), x, 16000)
            table[f"{name}_{v}"] = {"text": text, "events": [[e.ph_id, e.start_ms, e.dur_ms] for e in ev]}
    with open(os.path.join(out, "events.json"), "w", encoding="utf-8") as f:
        json.dump(table, f, ensure_ascii=False)


if __name__ == "__main__":
    main()
