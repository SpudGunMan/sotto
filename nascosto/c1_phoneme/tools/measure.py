"""Measure C1 on the eight human clips and, separately, on the synthesized phrases.

    python nascosto/c1_phoneme/tools/measure.py SYNTH_DIR [--zipa DIR] [--words DIR] [--tiny DIR]
                                                [--timit DIR] [--json OUT]

SYNTH_DIR comes from synth.py. The other folders are the models of README.md and NLTK's TIMIT
sample; what isn't given isn't measured. Prints Markdown tables.

Phone errors: Levenshtein distance over the 39-phone folding of symbols.py (flaps count as T).
The human reference is the aligner's phonemes, which come from the text, not from any recognizer.
SPDX-License-Identifier: MIT
"""
import argparse
import json
import os
import re
import sys
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.abspath(os.path.join(HERE, "..", "..", "..")))
from nascosto.c1_phoneme import corpus, oracle, recognizer, symbols as S  # noqa: E402
from nascosto.c1_phoneme.codec import TokenCodec  # noqa: E402
from nascosto.contracts import PhonemeEvent  # noqa: E402

SETS = ("human", "everyday", "ham")
TITLE = {"human": "human (8 clips)", "everyday": "synthesized, everyday", "ham": "synthesized, ham"}


def load(synth):
    import soundfile
    ref = oracle.reference_events()
    sets = {"human": [(c, x, ref[c], None) for c, x in corpus.clips()], "everyday": [], "ham": []}
    with open(os.path.join(synth, "events.json"), encoding="utf-8") as f:
        for name, d in json.load(f).items():
            x, _ = soundfile.read(os.path.join(synth, name + ".wav"), dtype="float32")
            sets[re.match(r"[a-z]+", name)[0]].append((name, x, [PhonemeEvent(*e) for e in d["events"]], d["text"]))
    return sets


def seconds(items):
    return sum(len(x) for _, x, *_ in items) / 16000


def rates(items, **kw):
    c, bits, worst, symbols = TokenCodec(**kw), 0, 0, 0
    peak = 0.0
    for _, x, ev, _ in items:
        p = c.pack(ev)
        back = c.unpack(p)
        symbols += sum(a.ph_id != b.ph_id for a, b in zip(ev, back)) + abs(len(ev) - len(back))
        worst = max([worst] + [max(abs(a.start_ms - b.start_ms), abs(a.start_ms + a.dur_ms - b.start_ms - b.dur_ms))
                               for a, b in zip(ev, back)])
        bits += 8 * len(p)
        peak = max(peak, 8 * len(p) / (len(x) / 16000))
    return {"bps": round(bits / seconds(items), 1), "worst_clip_bps": round(peak, 1), "lost_symbols": symbols, "max_error_ms": worst}


def folded(names):
    return ["T" if p == "DX" else p for p in S.fold(names)]


def phones(ev):
    return [p for p in S.to_phones([e.ph_id for e in ev], [(e.start_ms, e.start_ms + e.dur_ms) for e in ev]) if p[0] != "Q"]


def compare(pairs):
    """Phone error rate and start-time error over [(reference phones, heard phones)]."""
    n, wrong, late, per = 0, dict.fromkeys("SDI", 0), [], []
    for a, b in pairs:
        ops = S.align_ops(folded(p[0] for p in a), folded(p[0] for p in b))
        for op, i, j in ops:
            if op == "=":
                late.append(b[j][1] - a[i][1])
            else:
                wrong[op] += 1
        n += len(a)
        per.append((sum(o[0] != "=" for o in ops), len(a)))
    late = np.array(late)
    rng = np.random.default_rng(0)              # 95% interval over clips
    e = np.array(per)
    boot = [np.divide(*e[rng.integers(0, len(e), len(e))].sum(0)) for _ in range(2000)]
    return {"per": round(100 * sum(wrong.values()) / n, 1), "per_95": [round(100 * float(v), 1) for v in np.percentile(boot, (2.5, 97.5))],
            "phones": n, **wrong, "start_median_ms": round(float(np.median(late))),
            "start_abs_median_ms": round(float(np.median(np.abs(late)))), "start_within_20ms": round(float((np.abs(late) <= 20).mean()), 2)}


TIMIT = {"ax-h": "AH", "ax": "AH", "ix": "IH", "axr": "ER", "hv": "HH", "ux": "UW", "nx": "N", "em": "M",
         "en": "N", "eng": "NG", "el": "L", "ao": "AA", "zh": "SH"}


def timit(folder):
    """[(samples, text, hand-labelled phones)]; a closure belongs to the stop it opens."""
    import glob

    import soundfile
    out = []
    for f in sorted(glob.glob(os.path.join(folder, "dr*", "*.phn"))):
        ph, held = [], None
        for line in open(f):
            a, b, p = line.split()
            a, b = int(a) / 16, int(b) / 16
            if held and not (p in "b d g p t k jh ch".split()):
                ph.append((held[0], held[1], held[2]))
                held = None
            if p in ("h#", "pau", "epi", "q"):
                continue
            if p.endswith("cl"):
                held = (p[0].upper(), a, b)
                continue
            ph.append((TIMIT.get(p, p.upper()), held[1] if held else a, b))
            held = None
        x, _ = soundfile.read(f[:-4] + ".wav", dtype="float32")
        out.append((x / np.abs(x).max() / 2, open(f[:-4] + ".txt").read().split(None, 2)[2], ph))
    return out


def table(head, rows):
    print("\n| " + " | ".join(head) + " |\n|" + "---|" * len(head))
    for r in rows:
        print("| " + " | ".join(str(v) for v in r) + " |")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("synth")
    for m in ("zipa", "words", "tiny", "timit", "json"):
        ap.add_argument("--" + m)
    a = ap.parse_args()
    sets, res = load(a.synth), {}

    speed = {k: (len([p for *_, ev, _ in v for p in phones(ev)]) / seconds(v)) for k, v in sets.items()}
    print("phones per second:", {k: round(v, 1) for k, v in speed.items()}, "seconds:", {k: round(seconds(v)) for k, v in sets.items()})
    rows = []
    for kw in ([dict(timing=t) for t in ("15ms", "60ms", "120ms", "none")] + [dict(order=n) for n in (2, 3, 4)]
               + [dict(timing=t, packet_bytes=n) for t in ("15ms", "120ms", "none") for n in (8, 12, 16, 24)]):
        r = {k: rates(v, **kw) for k, v in sets.items()}
        name = f"{kw.get('timing', '15ms')}, {kw.get('order', 5)}-gram, " + (f"{kw['packet_bytes']}-byte packets" if "packet_bytes" in kw else "one stream")
        res["pack " + name] = r
        rows.append([name] + [r[k]["bps"] for k in SETS] + [r["human"]["worst_clip_bps"], sum(r[k]["lost_symbols"] for k in SETS), r["human"]["max_error_ms"]])
    table(["packer", *(TITLE[k] + ", bps" for k in SETS), "worst human clip, bps", "symbols lost", "largest timing error, ms"], rows)

    rows, al = [], oracle.OracleAligner()
    for k in ("everyday", "ham"):
        r = compare([(phones(ev), phones(al.align(x, t))) for _, x, ev, t in sets[k]])
        res["aligner " + k] = r
        rows.append([TITLE[k] + " (exact times)", r["phones"], r["start_median_ms"], r["start_abs_median_ms"], r["start_within_20ms"]])
    if a.timit:
        spoken = timit(a.timit)
        got = [phones(al.align(x, t)) for x, t, _ in spoken]
        r = compare(list(zip([p for *_, p in spoken], got)))
        res["aligner timit"] = r
        rows.append(["TIMIT sample (hand labels)", r["phones"], r["start_median_ms"], r["start_abs_median_ms"], r["start_within_20ms"]])
        res["dictionary against hand labels"] = r["per"]
    table(["aligner checked on", "phones", "median start error, ms", "median size of error, ms", "within 20 ms"], rows)

    made = {"zipa": recognizer.CtcPhones, "words": recognizer.CtcWords, "tiny": recognizer.TinyPhones}
    rows = []
    for m, cls in made.items():
        if not getattr(a, m):
            continue
        rec = cls(getattr(a, m))
        todo = {k: [(x, phones(ev)) for _, x, ev, _ in v] for k, v in sets.items()}
        if a.timit:
            todo["timit"] = [(x, p) for x, _, p in spoken[::2]]
        for k, v in todo.items():
            t0 = time.time()
            heard = [recognizer.recognize(rec, x) for x, _ in v]
            secs = sum(len(x) / 16000 for x, _ in v)
            r = compare([(p, phones(ev)) for (_, p), ev in zip(v, heard)])
            r["work_per_second"] = round((time.time() - t0) / secs, 2)
            r["bps_15ms"], r["bps_none"] = (round(sum(8 * len(TokenCodec(timing=t).pack(ev)) for ev in heard) / secs, 1)
                                            for t in ("15ms", "none"))
            res[f"{m} {k}"] = r
            rows.append([cls.__name__, TITLE.get(k, "TIMIT sample (hand labels)"), r["per"], "{} to {}".format(*r["per_95"]),
                         r["phones"], f"{r['S']}/{r['D']}/{r['I']}", r["start_median_ms"], r["start_abs_median_ms"], r["work_per_second"], r["bps_15ms"], r["bps_none"]])
    if rows:
        table(["recognizer", "speech", "phone errors, %", "95% range", "phones", "wrong/missed/added", "median start error, ms",
               "median size of error, ms", "s of work per s", "bps at 15 ms", "bps, no timing"], rows)
    if a.json:
        with open(a.json, "w") as f:
            json.dump(res, f, indent=1)


if __name__ == "__main__":
    main()
