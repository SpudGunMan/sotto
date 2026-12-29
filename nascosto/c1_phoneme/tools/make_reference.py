"""Write data/reference_events.json: the oracle events of the eight manifest clips.

    python nascosto/c1_phoneme/tools/make_reference.py        (needs pocketsphinx, soundfile)
SPDX-License-Identifier: MIT
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.abspath(os.path.join(HERE, "..", "..", "..")))
from nascosto.c1_phoneme import corpus, oracle  # noqa: E402


def main():
    text, aligner, out = oracle.corpus_text(), oracle.OracleAligner(), {}
    for cid, pcm in corpus.clips():
        ev = aligner.align(pcm, text["clips"][cid]["text"], text["say"])
        out[cid] = [[e.ph_id, e.start_ms, e.dur_ms] for e in ev]
        print(f"{cid}: {len(ev)} events")
    lines = ",\n".join(f'  "{c}": {json.dumps(e, separators=(",", ":"))}' for c, e in out.items())
    with open(os.path.join(HERE, "..", "data", "reference_events.json"), "w") as f:
        f.write('{"events": "[ph_id, start_ms, dur_ms]", "clips": {\n' + lines + "\n}}\n")


if __name__ == "__main__":
    main()
