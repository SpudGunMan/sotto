#!/usr/bin/env python3
"""Check c/tts/stts_net.c (via c/tts/stts_cli) against the NumPy reference (tts/stts_ref.py).

    make -C c/tts stts_cli && python3 tools/stts_check.py [VOICE.stts ...]

For each sentence of tests/stts/ids_long.txt: the frames per token must be equal, and the 28
head outputs (Q8) are compared. The reference is float32, so it is itself a step off its own
float64 version now and then (the network amplifies a flipped rounding); the C port is required
to be as close to the reference as that: at least 97% of outputs identical. Exit status 1 if not.
SPDX-License-Identifier: MIT
"""
import os
import subprocess
import sys
import tempfile

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, ROOT)
from tts import stts_ref as R  # noqa: E402

CLI = os.path.join(ROOT, "c", "tts", "stts_cli")


def sentences(path):
    for line in open(path, encoding="utf-8"):
        if line.startswith("#") or not line.strip():
            continue
        ids, _, text = line.rstrip("\n").partition("\t")
        yield [int(x) for x in ids.split()], text


def check(voice, path):
    blob = open(voice, "rb").read()
    hist = np.zeros(4, np.int64)
    bad_dur = 0
    worst = 0
    with tempfile.TemporaryDirectory() as td:
        head = os.path.join(td, "head.txt")
        for ids, text in sentences(path):
            dr, out = R.infer_stts_np(blob, ids)
            ref = np.round(out * 256).astype(np.int64)
            subprocess.run([CLI, "-head", head, voice] + [str(i) for i in ids], check=True,
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            lines = open(head).read().split("\n")
            dc = np.array(lines[0].split(), np.int64)
            oc = np.array([ln.split() for ln in lines[1:] if ln], np.int64)
            if not np.array_equal(dc, dr):
                bad_dur += 1
                print(f"  durations differ: {text}")
                continue
            d = np.abs(oc - ref)
            hist += np.bincount(np.minimum(d.ravel(), 3), minlength=4)
            worst = max(worst, int(d.max()))
    same = hist[0] / max(1, hist.sum())
    ok = bad_dur == 0 and same >= 0.97
    print(f"{os.path.basename(voice)}: {hist.sum() // 28} frames, durations differ in {bad_dur}, "
          f"outputs identical {100 * same:.2f}%, one step {100 * hist[1] / max(1, hist.sum()):.2f}%, "
          f"largest {worst} steps: {'OK' if ok else 'FAIL'}")
    return ok


def main():
    voices = sys.argv[1:] or [os.path.join(ROOT, "c", "tts", "voices", v) for v in ("micro.stts", "sweet.stts")]
    ok = all([check(v, os.path.join(ROOT, "tests", "stts", "ids_long.txt")) for v in voices])
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
