"""Build the synthesized phrase set in nascosto/data/synth/. SPDX-License-Identifier: MIT

    make -C c/tts stts_cli          # SottoTTS command line (needs only cc)
    python -m nascosto.c7_eval.make_synth_set [--out nascosto/data/synth]

Needs flite (voices kal16, slt) and espeak-ng on the PATH. Each phrase is spoken by four
voices from three synthesizers, written as 8 kHz 16-bit FLAC, peak 0.5 (8 kHz keeps the set
small and holds everything an SSB channel passes; loaders resample to the contract's 16 kHz):

    stts_sweet     SottoTTS Sotto-Sweet (c/tts/voices/sweet.stts), rendered at 8 kHz by the sotto
                   decoder. Its exact phoneme events (the 64-symbol ids
                   with the model's own frame counts, 20 ms per frame) go in the manifest: the
                   oracle for C1. C6 speaks with SottoTTS, so score C6 on the other engines.
    flite_kal16    CMU Flite, kal16 diphone voice (male)
    flite_slt      CMU Flite, slt unit-selection voice (female)
    espeak_en_us   eSpeak NG, en-us (male formant synthesis)

The text says a callsign the way the project's speech always does, in NATO phonetics. The
Harvard sentences are IEEE (1969) list 1, public domain.
"""
from __future__ import annotations

import argparse
import json
import os
import subprocess
import tempfile

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
OUT = os.path.join(ROOT, "nascosto", "data", "synth")
STTS_CLI = os.path.join(ROOT, "c", "tts", "stts_cli")
STTS_VOICE = os.path.join(ROOT, "c", "tts", "voices", "sweet.stts")
SR = 16000          # working rate
STORE_SR = 8000     # file rate
FRAME_MS = 20

# (id, kind, text) one per line
PHRASES = (
    ("cq", "ham", "CQ CQ CQ, this is Alpha Golf Seven Echo Whiskey, calling CQ and standing by."),
    ("report", "ham", "Thanks for the call. Your signal is five by nine, strong and clear."),
    ("fading", "ham", "Copy your report, five seven, fading at times. Please say again."),
    ("frequency", "ham", "Roger, the frequency is fourteen point two three zero megahertz, upper sideband."),
    ("repeat", "ham", "Please repeat your call sign. I copied Kilo Seven, the rest was lost in the noise."),
    ("checkin", "ham", "Net control, this is Alpha Golf Seven Echo Whiskey, no traffic, checking in."),
    ("numbers", "ham", "Numbers follow: one two three four five six seven eight nine zero."),
    ("traffic", "ham", "Priority traffic: the bridge on Route Nine is closed. Send two water trucks to the school."),
    ("clear", "ham", "Seventy three and good luck. This is Alpha Golf Seven Echo Whiskey, clear."),
    ("harvard1", "harvard", "The birch canoe slid on the smooth planks."),
    ("harvard2", "harvard", "Glue the sheet to the dark blue background."),
    ("harvard3", "harvard", "It's easy to tell the depth of a well."),
    ("harvard4", "harvard", "These days a chicken leg is a rare dish."),
    ("harvard5", "harvard", "Rice is often served in round bowls."),
    ("harvard6", "harvard", "The juice of lemons makes fine punch."),
    ("harvard7", "harvard", "The box was thrown beside the parked truck."),
)

VOICES = (
    ("stts_sweet", "F", "SottoTTS Sotto-Sweet (MIT, trained on Kokoro af_heart)"),
    ("flite_kal16", "M", "CMU Flite 2.2 kal16"),
    ("flite_slt", "F", "CMU Flite 2.2 slt"),
    ("espeak_en_us", "M", "eSpeak NG 1.51 en-us"),
)


def _resample(x, sr_in):
    from math import gcd

    from scipy.signal import resample_poly
    if sr_in == SR:
        return np.asarray(x, np.float64)
    g = gcd(sr_in, SR)
    return resample_poly(np.asarray(x, np.float64), SR // g, sr_in // g)


def _trim(x, thr=0.01, pad_s=0.15):
    a = np.abs(x)
    idx = np.where(a > thr * a.max())[0]
    pad = int(pad_s * SR)
    lo = max(0, idx[0] - pad)
    hi = min(len(x), idx[-1] + pad)
    return x[lo:hi], lo


def render_stts(text):
    with tempfile.TemporaryDirectory() as d:
        head = os.path.join(d, "head.txt")
        pcm = os.path.join(d, "out.raw")
        r = subprocess.run([STTS_CLI, "-head", head, "-pcm", pcm, "-text", text, STTS_VOICE],
                           check=True, capture_output=True, text=True)
        with open(head) as f:
            frames = [int(v) for v in f.readline().split()]   # first line: frames per token
        ids = None
        for line in r.stdout.splitlines():                     # stdout: IPA line, then the ids
            tok = line.split()
            if len(tok) == len(frames) and all(t.lstrip("-").isdigit() for t in tok):
                ids = [int(t) for t in tok]
        if ids is None:
            raise RuntimeError("stts_cli printed no id line matching its frame counts")
        x = np.fromfile(pcm, "<i2").astype(np.float64) / 32768.0
    events = []
    t = 0
    for i, n in zip(ids, frames):
        if n > 0:
            events.append([i, t * FRAME_MS, n * FRAME_MS])
        t += n
    return _resample(x, 8000), events


def render_flite(text, voice):
    with tempfile.TemporaryDirectory() as d:
        wav = os.path.join(d, "o.wav")
        subprocess.run(["flite", "-voice", voice, "-t", text, "-o", wav], check=True)
        import soundfile as sf
        x, sr = sf.read(wav)
    return _resample(x, sr)


def render_espeak(text):
    with tempfile.TemporaryDirectory() as d:
        wav = os.path.join(d, "o.wav")
        subprocess.run(["espeak-ng", "-v", "en-us", "-s", "150", "-w", wav, text], check=True)
        import soundfile as sf
        x, sr = sf.read(wav)
    return _resample(x, sr)


def main(argv=None):
    import soundfile as sf

    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", default=OUT)
    a = ap.parse_args(argv)
    os.makedirs(a.out, exist_ok=True)
    clips = []
    for pid, kind, text in PHRASES:
        for voice, sex, _ in VOICES:
            events = None
            if voice == "stts_sweet":
                x, events = render_stts(text)
                x, lo = _trim(x)
                shift = int(round(lo / SR * 1000))
                end_ms = int(len(x) / SR * 1000)
                kept = []
                for i, s0, d in events:
                    s1 = max(0, s0 - shift)
                    e1 = min(end_ms, s0 - shift + d)
                    if e1 - s1 >= 1:
                        kept.append([i, s1, e1 - s1])
                events = kept
            elif voice.startswith("flite_"):
                x, _ = _trim(render_flite(text, voice.split("_", 1)[1]))
            else:
                x, _ = _trim(render_espeak(text))
            x = 0.5 * x / np.max(np.abs(x))
            name = f"{pid}__{voice}.flac"
            from scipy.signal import resample_poly
            y = resample_poly(x, STORE_SR, SR)
            y = 0.5 * y / np.max(np.abs(y))
            sf.write(os.path.join(a.out, name), y, STORE_SR, subtype="PCM_16")
            clip = {"id": f"synth_{pid}_{voice}", "phrase": pid, "kind": kind, "voice": voice,
                    "gender": sex, "path": name, "text": text}
            if events is not None:
                clip["events"] = events
            clips.append(clip)
    man = {
        "version": 1,
        "sample_rate_hz": STORE_SR,
        "set": "synth",
        "note": "Synthesized phrases, scored apart from the human corpus; the M1-M4 gates use "
                "only data/corpus_manifest.json. events: [ph_id, start_ms, dur_ms] in "
                "tts.stts_ref.SYMBOLS, exact for stts_sweet clips.",
        "voices": {v: desc for v, _, desc in VOICES},
        "clips": clips,
    }
    with open(os.path.join(a.out, "manifest.json"), "w") as f:
        json.dump(man, f, indent=1)
        f.write("\n")
    print(f"{len(clips)} clips -> {a.out}")


if __name__ == "__main__":
    main()
