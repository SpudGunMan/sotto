"""Write data/duration_clips.json: aligned events of six LibriSpeech clips outside the test corpus.

    python nascosto/c1_phoneme/tools/make_duration_clips.py WAV_DIR

They train the packer's phone lengths (train_tables.py), so none of the eight manifest clips may
be here. Two are in docs/samples/v38. The other four are the English test_wavs of the sherpa-onnx
releases: 0.wav, 1.wav, 8k.wav (nemo-streaming-fast-conformer-ctc-en-80ms) and, renamed
portrait.wav, 0.wav of nemo-parakeet-tdt-0.6b-v2-int8. LibriSpeech is CC BY 4.0.
SPDX-License-Identifier: MIT
"""
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, ROOT)
from nascosto.c1_phoneme import oracle  # noqa: E402

V38 = os.path.join(ROOT, "docs", "samples", "v38")
CLIPS = [
    ("0.wav", "After early nightfall, the yellow lamps would light up here and there the squalid quarter of the brothels."),
    ("1.wav", "God, as a direct consequence of the sin which man thus punished, had given her a lovely child, whose place was on that same dishonoured bosom, to connect her parent for ever with the race and descent of mortals, and to be finally a blessed soul in heaven."),
    ("8k.wav", "Yet these thoughts affected Hester Prynne less with hope than apprehension."),
    ("portrait.wav", "Well, I don't wish to see it any more, observed Phebe, turning away her eyes. It is certainly very like the old portrait."),
    (os.path.join(V38, "librispeech_8842_f__original16.flac"), "He translated at an early age, chiefly between eighteen forty five and eighteen forty nine, a great number of poems by the Italians contemporary with Dante, or preceding him, and, among other things, he made a version of"),
    (os.path.join(V38, "male_libri3436_15s__original16.flac"), "The adventure of the cart. It befell in the month of May, Queen Guenever called to her knights of the Table Round, and gave them warning that early upon the morrow she would ride a maying into the woods and fields"),
]
SAY = {"phebe": "F IY1 B IY0", "prynne": "P R IH1 N", "guenever": "G W EH1 N AH0 V ER0",
       "dishonoured": "D IH0 S AA1 N ER0 D", "dante": "D AA1 N T EY0", "maying": "M EY1 IH0 NG"}


def main():
    import soundfile
    aligner, out = oracle.OracleAligner(), []
    for name, text in CLIPS:
        x, sr = soundfile.read(os.path.join(sys.argv[1], name), dtype="float32")
        if sr == 8000:
            t = np.arange(2 * len(x)) / 2
            x = np.interp(t, np.arange(len(x)), x).astype(np.float32)
        ev = aligner.align(x, text, SAY)
        out.append(f'  "{os.path.basename(name)}": '
                   + json.dumps([[e.ph_id, e.start_ms, e.dur_ms] for e in ev], separators=(",", ":")))
    with open(os.path.join(HERE, "..", "data", "duration_clips.json"), "w") as f:
        f.write('{"events": "[ph_id, start_ms, dur_ms]", "clips": {\n' + ",\n".join(out) + "\n}}\n")


if __name__ == "__main__":
    main()
