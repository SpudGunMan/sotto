"""C7 command line. SPDX-License-Identifier: MIT

    python -m nascosto.c7_eval --sweep smoke --out nascosto/c7_eval/reports/smoke
    python -m nascosto.c7_eval --sweep m4 --asr whisper:base.en --assert M1,M4
    python -m nascosto.c7_eval --sweep synth --asr whisper:base.en   # synthesized phrases

WER is scored against the LibriSpeech text (data/transcripts.json) and the synthesized phrases'
own text; a clip with no known text falls back to the ASR transcript of its clean audio.

With no components plugged in this measures raw SSB alone (the baseline curves). Wave 2's
pipeline builds a Pipeline with the real C1-C6 and calls nascosto.c7_eval.run() directly.
--assert exits 1 unless every named gate passes (add --allow-skipped to let missing data pass).
"""
from __future__ import annotations

import argparse
import dataclasses
import sys

from .asr import get_asr
from .evaluator import SpeechQualityEvaluator
from .gates import assert_gates
from .runner import SWEEPS, run


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="python -m nascosto.c7_eval", description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--sweep", default="smoke", choices=sorted(SWEEPS))
    ap.add_argument("--out", default=None, help="output directory (report.json, index.html)")
    ap.add_argument("--asr", default="none", help="none | whisper:<model> | faster-whisper:<model>")
    ap.add_argument("--corpus", default=None, choices=("human", "synth", "all"),
                    help="clips to run (default: the sweep's own; gates use human clips only)")
    ap.add_argument("--max-clips", type=int, default=None)
    ap.add_argument("--max-seconds", type=float, default=None)
    ap.add_argument("--no-audio", action="store_true", help="skip the listening WAVs")
    ap.add_argument("--assert", dest="assert_gates", default="",
                    help="comma-separated gates that must pass, e.g. M1,M3")
    ap.add_argument("--allow-skipped", action="store_true")
    ap.add_argument("-q", "--quiet", action="store_true")
    a = ap.parse_args(argv)

    spec = SWEEPS[a.sweep]
    if a.max_clips is not None or a.max_seconds is not None:
        spec = dataclasses.replace(spec,
                                   max_clips=a.max_clips if a.max_clips is not None else spec.max_clips,
                                   max_seconds=a.max_seconds if a.max_seconds is not None
                                   else spec.max_seconds)
    if a.corpus is not None:
        spec = dataclasses.replace(spec, corpus=a.corpus)
    out = a.out or f"nascosto/c7_eval/reports/{spec.name}"
    ev = SpeechQualityEvaluator(asr=get_asr(a.asr))
    prog = None if a.quiet else (lambda s: print(s, file=sys.stderr))
    rep = run(spec, evaluator=ev, out_dir=out, write_audio=not a.no_audio, progress=prog)
    for name, g in rep["gates"].items():
        print(f"{name}: {g['status']}" + (f" ({'; '.join(g['notes'])})" if g["notes"] else ""))
    for cond, g in rep["snr_gain"].items():
        for key, ent in g.items():
            print(f"{cond} {key}: raw {ent['raw']}, boosted {ent.get('boosted')}, "
                  f"gain {ent.get('gain_db')}")
    print(f"report: {out}/report.json, page: {out}/index.html, errors: {rep['n_errors']}")
    if a.assert_gates:
        try:
            assert_gates(rep, [g.strip() for g in a.assert_gates.split(",") if g.strip()],
                         allow_skipped=a.allow_skipped)
        except AssertionError as e:
            print(e, file=sys.stderr)
            return 1
    return 1 if rep["n_errors"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
