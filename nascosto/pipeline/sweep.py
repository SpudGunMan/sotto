"""M1 to M4 through the whole pipeline, and which part loses how many words.

    python -m nascosto.pipeline.sweep OUT --asr parakeet:DIR --c1 DIR     (70 minutes on 4 cores, 9 GB)
    python -m nascosto.pipeline.sweep OUT --report                          (score again from OUT/points.jsonl)

Every point is heard once and turned into speech several times, each time with one more real part in place of a perfect
one. The word errors that a step adds are that part's:

    raw           plain SSB, nothing hidden: what has to be beaten
    legacy        the marked signal on an ordinary receiver
    none          C6 without any phonemes
    exact         C1's reference phonemes and times, straight to C6                    M3
    oracle_ideal  the same through C1's WordCodec: words, sparse times
    ctc_ideal     C1's real recognizer instead of the reference
    oracle_link   the reference, through C2, C3, C4 and C5                             M2
    ctc_link      the real recognizer through the real link: nothing told              M4
    other_ideal, other_link    the same with another recognizer (--other DIR)

raw and the rest get the same noise in 2.4 kHz, set from each signal's own mean power, so at equal power on the air.
Points are appended to OUT/points.jsonl as they finish, and a run that was stopped goes on from there.
SPDX-License-Identifier: MIT
"""
from __future__ import annotations

import argparse
from concurrent.futures import ProcessPoolExecutor, as_completed
from dataclasses import asdict
from functools import lru_cache
import json
import multiprocessing
import os

import numpy as np

from nascosto.c1_phoneme import reference_events
from nascosto.c4_channel import HfSsbChannel
from nascosto.c6_neural import NeuralVoice
from nascosto.c7_eval import metrics as M
from nascosto.c7_eval import runner as C7
from nascosto.c7_eval.asr import get_asr
from nascosto.c7_eval.evaluator import SpeechQualityEvaluator
from nascosto.contracts import HISS_LLR_PER_NAT, ChannelConfig

from .link import PipelineConfig, Receiver, Run, Sent, Transmitter

FILTER = "ssb_crystal8"
CFO = 50.0
SNRS = (
    -9.0,
    -6.0,
    -3.0,
    0.0,
    3.0,
    6.0,
    9.0,
    12.0,
    15.0,
)
FADINGS = (
    "none",
    "watterson_good",
)
SOURCES = (
    "oracle",
    "ctc",
)
VARIANTS = (
    "raw",
    "legacy",
    "none",
    "exact",
    "oracle_ideal",
    "ctc_ideal",
    "oracle_link",
    "ctc_link",
    "other_ideal",
    "other_link",
)
MODEH_NATS = 16         # C5's Mode H soft values, per nat


# ---------------------------------------------------------------- one worker

_W: dict = {}


def _start(asr: str, c1: str | None, other: str | None = None, voice: str | None = None) -> None:
    _W.update(asr=get_asr(asr), folders={"ctc": c1, "other": other}, corpus=dict(C7.load_corpus()), texts=C7.load_texts(),
              refs=reference_events(), ears={})
    _W["voice"] = NeuralVoice(voice, threads=1) if voice else None
    _W["eval"] = SpeechQualityEvaluator(_W["asr"], wide_band_pesq=False)


@lru_cache(maxsize=None)
def _events(clip: str, source: str):
    if source == "oracle":
        return _W["refs"][clip]
    from nascosto.c1_phoneme import SpeechFrontend, open_recognizer
    if source not in _W["ears"]:
        _W["ears"][source] = SpeechFrontend(open_recognizer(_W["folders"][source], threads=1))
    return _W["ears"][source].extract(_W["corpus"][clip])


@lru_cache(maxsize=4)
def _sent(clip: str, source: str, carriers: str = "both") -> Sent:
    return Transmitter(cfg=PipelineConfig(carriers=carriers)).send(_W["corpus"][clip], events=_events(clip, source))


def _score(clip, cfg, raw, boosted):
    m = _W["eval"].evaluate(clip, _W["corpus"][clip], raw, None, boosted, cfg, ref_text=_W["texts"].get(clip)).to_dict()
    m.pop("channel")
    tag, pcm = ("raw", raw) if boosted is None else ("boosted", boosted)
    m["extra"].update(_again(pcm, m["extra"]["ref_text"], m["extra"][f"asr_{tag}"], m[f"wer_{tag}"]))
    return m


GAVE_UP = 0.25


def _again(pcm, text, heard, wer) -> dict:
    """Where the voice changes in the middle of a clip, the recognizer may write nothing at all for 12 s that a
    listener could mostly copy. When it writes under a quarter of the words, it gets the two halves one by one,
    whichever signal it was."""
    gave_up = len(M.normalize_text(heard)) < GAVE_UP * len(M.normalize_text(text))
    if gave_up:
        mid = len(pcm) // 2
        wer = min(wer, M.wer(text, " ".join(_W["asr"].transcribe(np.array(p, np.float32)) for p in (pcm[:mid], pcm[mid:]))))
    return {"gave_up": gave_up, "wer_again": wer}


def soft_bits(sent, heard, per_nat: float) -> float:
    """Bits of information in the soft values of the slots that were sent, to a code that takes them at their word."""
    by = {s.slot_idx: s for s in heard}
    total = 0.0
    for t in sent:
        r = by.get(t.slot_idx)
        if r is None or not len(t.bits) or len(r.llr) != len(t.bits):
            continue
        q = np.array(r.llr) / per_nat
        total += float(np.sum(1 - np.logaddexp(0, -q * (2 * np.array(t.bits) - 1))[q != 0] / np.log(2)))
    return total


def link_stats(sent: Sent, heard) -> dict:
    """Which blocks made it, by where they started: C2's own numbers slip after a loss."""
    starts = dict(zip(np.cumsum([0] + sent.spans[:-1]).tolist(), sent.packets)) if sent.spans else {}
    ok = [b for b in heard.blocks if b.crc_ok]
    # C5 may call the sender's slot 0 slot -1 or 1
    good = {s for b in ok for s in (b.start_slot - 1, b.start_slot, b.start_slot + 1)
            if starts.get(s) == b.payload.ljust(len(starts.get(s, b"")), b"\0")}
    return {
        "packets": len(sent.packets),
        "sent": sent.n_sent,
        "good": len(good),
        "wrong": len(ok) - len(good),
        "asked_bps": sent.payload_bps,
        "sent_bps": 8 * sum(map(len, sent.packets[:sent.n_sent])) / sent.seconds,
        "good_bps": 8 * sum(len(starts[s]) for s in good) / sent.seconds,
        "soft_hiss_bps": soft_bits(sent.hiss, heard.hiss, HISS_LLR_PER_NAT) / sent.seconds,
        "soft_modeh_bps": soft_bits(sent.modeh, heard.modeh, MODEH_NATS) / sent.seconds,
        "locked": heard.locked,
        "whole": heard.whole,
        "df_err_hz": abs(heard.df_hz - CFO),
        "median_span": float(np.median(sent.spans)) if sent.spans else None,
    }


def _point(job) -> list[dict]:
    kind = job[0]
    return _m1(*job[1:]) if kind == "m1" else _m2(*job[1:]) if kind == "m2" else _heard(*job[1:])


def _channel(clip, snr, fading, cfo, seed) -> ChannelConfig:
    cond = C7.condition_key(FILTER, fading, cfo)
    return ChannelConfig(snr_db=snr, cfo_hz=cfo, filter_preset=FILTER, fading_profile=fading,
                         seed=C7.point_seed(clip, cond, snr, seed))


def _row(kind, variant, clip, cfg, metrics, link=None, seed=0) -> dict:
    return {
        "kind": kind,
        "variant": variant,
        "clip_id": clip,
        "set": "human",
        "condition": C7.condition_key(cfg.filter_preset, cfg.fading_profile, cfg.cfo_hz),
        "channel": asdict(cfg),
        "metrics": metrics,
        "link": link,
        "seed_index": seed,
        "errors": [],
    }


def _heard(clip, snr, fading, seed) -> list[dict]:
    cfg, ch, rx = _channel(clip, snr, fading, CFO, seed), HfSsbChannel(), Receiver(voice=_W["voice"])
    raw = np.asarray(ch.apply(_W["corpus"][clip], cfg), np.float32)
    rows = [_row("sweep", "raw", clip, cfg, _score(clip, cfg, raw, None), seed=seed)]
    for source in SOURCES + (("other",) if _W["folders"]["other"] else ()):
        sent = _sent(clip, source)
        z = np.asarray(ch.apply(sent.pcm, cfg), np.float32)
        h = rx.listen(z)
        link = link_stats(sent, h)
        outs = [
            (f"{source}_ideal", rx.speak(h, runs=[Run(0, sent.packets)]).pcm),
            (f"{source}_link", rx.speak(h).pcm),
        ]
        if source == "oracle":
            outs += [
                ("legacy", z),
                ("none", rx.speak(h, events=[]).pcm),
                ("exact", rx.speak(h, events=sent.events).pcm),
            ]
        for name, y in outs:
            m = _score(clip, cfg, raw, y)
            if name.endswith("_link"):
                m["cfo_err_hz"] = link["df_err_hz"]
                m["post_fec_bler"] = 1 - link["good"] / max(1, link["sent"])
            rows.append(_row("sweep", name, clip, cfg, m, link, seed))
    return rows


def _m1(clip, carriers) -> list[dict]:
    """Clean and unfiltered. The marks are held against the voice as C3 gets it, treble lifted, as C3's gate does."""
    sent = _sent(clip, "oracle", carriers)
    cfg = ChannelConfig()
    m = _W["eval"].evaluate(clip, sent.lifted, sent.lifted, sent.pcm, None, cfg, ref_text=_W["texts"].get(clip)).to_dict()
    m.pop("channel")
    return [_row("m1", carriers, clip, cfg, m)]


def _m2(clip, cfo) -> list[dict]:
    """The link alone, at 0 dB and either side of the right tuning; and plain speech, where nothing may be found."""
    cfg, ch, rx = _channel(clip, 0.0, "none", cfo, 0), HfSsbChannel(), Receiver()
    sent = _sent(clip, "oracle")
    h = rx.listen(np.asarray(ch.apply(sent.pcm, cfg), np.float32))
    link = link_stats(sent, h)
    link["df_err_hz"] = abs(h.df_hz - cfo)
    plain = rx.listen(np.asarray(ch.apply(_W["corpus"][clip], cfg), np.float32))
    link["false"] = sum(b.crc_ok for b in plain.blocks)
    link["plain_locked"] = plain.locked
    return [_row("m2", "oracle_link", clip, cfg, {
        "cfo_err_hz": link["df_err_hz"],
        "post_fec_bler": 1 - link["good"] / max(1, link["sent"]),
        "extra": {},
    }, link)]


# ---------------------------------------------------------------- all of them

def jobs(clips, snrs=SNRS, fadings=FADINGS, seeds=(0,)) -> list[tuple]:
    out = [("m1", c, k) for c in clips for k in ("both", "modeh")]
    out += [("m2", c, f) for c in clips for f in (-CFO, CFO)]
    out += [("sweep", c, s, f, k) for k in seeds for f in fadings for s in snrs for c in clips]
    return out


def run(todo, path: str, asr: str, c1: str | None, workers: int = 4, other: str | None = None,
        voice: str | None = None) -> None:
    done = {tuple(json.loads(line)["job"]) for line in open(path)} if os.path.isfile(path) else set()
    todo = [j for j in todo if j not in done]
    # One thread each, or the workers fight over the cores and take five times as long. numpy reads this when it
    # loads, so the workers have to start afresh.
    for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
        os.environ.setdefault(v, "1")
    fresh = multiprocessing.get_context("spawn")
    with ProcessPoolExecutor(workers, fresh, initializer=_start, initargs=(asr, c1, other, voice)) as pool, open(path, "a") as f:
        left = {pool.submit(_point, j): j for j in todo}
        for k, r in enumerate(as_completed(left), 1):
            f.write(json.dumps({"job": left[r], "rows": C7.clean_json(r.result())}) + "\n")
            f.flush()
            print(f"{k}/{len(todo)} {left[r]}", flush=True)


def _spec(name, points) -> C7.SweepSpec:
    return C7.SweepSpec(name=name, snrs=tuple(sorted({p["channel"]["snr_db"] for p in points})), cfos=(CFO,), fadings=FADINGS)


def _report(name, points, false=0, trials=0) -> dict:
    conds = {p["condition"]: {k: p["channel"][k] for k in ("filter_preset", "fading_profile", "cfo_hz")} for p in points}
    clips = sorted({p["clip_id"] for p in points})
    return C7.build_report(_spec(name, points), points, conds, clips, {"nascosto.pipeline": name}, None, false, trials)


def _mean(v):
    v = [x for x in v if x is not None]
    return float(np.mean(v)) if v else None


def summarize(rows: list[dict]) -> dict:
    """Gates by C7's rules, word errors and STOI by step, and the link's own numbers."""
    sweep = [r for r in rows if r["kind"] == "sweep"]
    out: dict = {"gates": {}, "wer": {}, "wer_again": {}, "gave_up": {}, "stoi": {}, "gain_db": {}, "link": {}}
    for k in ("both", "modeh"):
        pts = [r for r in rows if r["kind"] == "m1" and r["variant"] == k]
        if pts:
            out["gates"][f"M1 {k}"] = _report("m1", pts)["gates"]["M1"]
    m2 = [r for r in rows if r["kind"] == "m2"]
    if m2:
        rep = _report("m2", m2, sum(r["link"]["false"] for r in m2), sum(r["link"]["sent"] for r in m2))
        out["gates"]["M2"] = rep["gates"]["M2"]
    for v in VARIANTS:
        pts = [r for r in sweep if r["variant"] == v]
        if not pts:
            continue
        key = "raw" if v == "raw" else "boosted"
        rep = _report(v, pts)
        for c, cur in rep["curves"].items():
            fading = c.split("|")[1]
            for q in ("wer", "stoi"):
                out[q].setdefault(fading, {"snr_db": cur["snr_db"]})[v] = cur.get(f"{q}_{key}")
            for q in ("wer_again", "gave_up"):
                out[q].setdefault(fading, {"snr_db": cur["snr_db"]})[v] = [
                    _mean(p["metrics"]["extra"][q] for p in pts if p["condition"] == c and p["channel"]["snr_db"] == x)
                    for x in cur["snr_db"]]
            if v != "raw":
                out["gain_db"].setdefault(fading, {})[v] = rep["snr_gain"][c].get("wer15")
        if v == "exact":
            out["gates"]["M3"] = rep["gates"]["M3"]
        if v == "ctc_link":
            out["gates"]["M4"] = rep["gates"]["M4"]
        if v.endswith("_link"):
            for c, cur in rep["curves"].items():
                sel = [[p["link"] for p in pts if p["condition"] == c and p["channel"]["snr_db"] == s] for s in cur["snr_db"]]
                t = {"snr_db": cur["snr_db"]}
                for f in ("asked_bps", "sent_bps", "good_bps", "soft_hiss_bps", "soft_modeh_bps", "df_err_hz", "locked", "whole"):
                    t[f] = [_mean(x[f] for x in g) for g in sel]
                t["good_of_asked"] = [sum(x["good"] for x in g) / sum(x["packets"] for x in g) for g in sel]
                t["wrong"] = [sum(x["wrong"] for x in g) for g in sel]
                out["link"].setdefault(c.split("|")[1], {})[v] = t
    out["clips"] = sorted({r["clip_id"] for r in rows})
    return C7.clean_json(out)


def table(s: dict) -> str:
    out = []
    for m, name, scale in (("wer", "Word errors, %", 100), ("wer_again", "Word errors, %, given-up clips heard in halves", 100),
                           ("gave_up", "Clips it gave up on, %", 100), ("stoi", "STOI", 1)):
        for fading, cur in s[m].items():
            out.append(f"\n{name}, fading {fading}\n\n| | " + " | ".join(f"{x:g} dB" for x in cur["snr_db"]) + " |\n"
                       + "|---" * (1 + len(cur["snr_db"])) + "|")
            for v in VARIANTS:
                if cur.get(v):
                    out.append(f"| {v} | " + " | ".join("" if x is None else f"{scale * x:.0f}" if scale > 1 else f"{x:.2f}"
                                                        for x in cur[v]) + " |")
    for fading, by in s["link"].items():
        for v, cur in by.items():
            out.append(f"\nLink, {v}, fading {fading}\n\n| | " + " | ".join(f"{x:g} dB" for x in cur["snr_db"]) + " |\n"
                       + "|---" * (1 + len(cur["snr_db"])) + "|")
            out += [f"| {k} | " + " | ".join(f"{x:.2f}" if x < 2 else f"{x:.0f}" for x in cur[k]) + " |"
                    for k in cur if k != "snr_db"]
    out.append("\nGates\n")
    out += [f"- {k}: {g['status']} {json.dumps(g['values'])}" for k, g in s["gates"].items()]
    out += [f"- SNR gain at 15% word errors, {f}: " + json.dumps({v: g and g.get("gain_db") for v, g in by.items()})
            for f, by in s["gain_db"].items()]
    return "\n".join(out)


def load_rows(path: str) -> list[dict]:
    with open(path) as f:
        return [r for line in f for r in json.loads(line)["rows"]]


def main(argv=None) -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("out")
    ap.add_argument("--asr", default=os.environ.get("NASCOSTO_ASR", ""))
    ap.add_argument("--c1", default=os.environ.get("NASCOSTO_C1"), help="folder of C1's model (c1_phoneme/README.md)")
    ap.add_argument("--other", help="folder of another model for C1, to try it as well")
    ap.add_argument("--voice", help="folder of the neural voice (c6_neural); without it C6's own synthesizer speaks")
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--seeds", type=int, default=1)
    ap.add_argument("--report", action="store_true")
    a = ap.parse_args(argv)
    os.makedirs(a.out, exist_ok=True)
    path = os.path.join(a.out, "points.jsonl")
    if not a.report:
        if not a.asr or not a.c1:
            ap.error("--asr and --c1 are needed (or NASCOSTO_ASR and NASCOSTO_C1)")
        clips = [c for c, _ in C7.load_corpus()]
        run(jobs(clips, seeds=tuple(range(a.seeds))), path, a.asr, a.c1, a.workers, a.other, a.voice)
    s = summarize(load_rows(path))
    with open(os.path.join(a.out, "summary.json"), "w") as f:
        f.write(json.dumps(s, indent=1, sort_keys=True) + "\n")
    print(table(s))


if __name__ == "__main__":
    main()
