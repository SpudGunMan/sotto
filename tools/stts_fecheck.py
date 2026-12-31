#!/usr/bin/env python3
"""Check that c/tts/sotto_tts.c sotto_tts_ids writes the same phoneme ids as tts/stts_frontend.py.

    make -C c/tts stts_cli && python3 tools/stts_fecheck.py
Sentences: tests/stts/ids_long.txt's texts and tools/tts_eval.py's test sentences.
SPDX-License-Identifier: MIT
"""
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
from tts import stts_frontend as S  # noqa: E402

CLI = os.path.join(ROOT, "c", "tts", "stts_cli")
VOICE = os.path.join(ROOT, "c", "tts", "voices", "micro.stts")


def texts():
    for line in open(os.path.join(ROOT, "tests", "stts", "ids_long.txt"), encoding="utf-8"):
        if not line.startswith("#") and "\t" in line:
            yield line.rstrip("\n").split("\t", 1)[1]
    yield "Call AG7EW on 440.850 MHz, then 146.52 at 1300 UTC; over."
    yield "It's 72 degrees in Lynden. The repeater's offset is minus 600 kHz, tone 103.5 Hz!"
    yield "Isn't the K6's battery low? Twisted wishes, better cities, and a dirty face."


def main():
    bad = 0
    n = 0
    for t in texts():
        ids, ipa = S.text_to_ids(t)
        r = subprocess.run([CLI, "-text", t, VOICE], capture_output=True, text=True, check=True)
        c_ipa, c_ids = r.stdout.split("\n")[:2]
        n += 1
        if [int(x) for x in c_ids.split()] != ids:
            bad += 1
            print(f"differ: {t}\n  py {ipa}\n  c  {c_ipa}")
    print(f"{n} sentences, {bad} differ: {'OK' if not bad else 'FAIL'}")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
