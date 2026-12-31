"""How much of the message gets through the hidden link: a score in about a minute, with nothing to download.

    python -m nascosto.pipeline.linkbench                      quick: 4 clips at 0, 3 and 6 dB
    python -m nascosto.pipeline.linkbench --full               8 clips, -3 to 9 dB, with and without fading
    python -m nascosto.pipeline.linkbench --full --seed 7      other noise
    python -m nascosto.pipeline.linkbench --json OUT.json      every point, to compare two versions

C1's real recognizer's phonemes come from ctc_events.json, so its model isn't needed. A packet counts when C2 hands
over exactly the bytes that were sent, and `whole` is the share of messages with nothing missing: only those are spoken. The score is the share of all packets C1 asked for, not of those that were sent.
`wrong` counts
blocks that passed C2's check with other bytes in them. sweep.py measures the word errors.
SPDX-License-Identifier: MIT
"""
from __future__ import annotations

import argparse
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
import json
import multiprocessing
import os

import numpy as np

from nascosto.c4_channel import HfSsbChannel
from nascosto.c7_eval import runner as C7
from nascosto.contracts import ChannelConfig, PhonemeEvent

from .link import Receiver, Transmitter

EVENTS = os.path.join(os.path.dirname(__file__), "ctc_events.json")
FILTER = "ssb_crystal8"
CFO = 50.0
QUICK = (
    "libri_251_m",
    "libri_3536_f",
    "libri_6313_f",
    "female_libri198",
)


def events(clip: str) -> list[PhonemeEvent]:
    with open(EVENTS) as f:
        return [PhonemeEvent(*e) for e in json.load(f)[clip]]


def point(job) -> dict:
    clip, snr, fading, seed = job
    pcm = dict(C7.load_corpus())[clip]
    sent = Transmitter().send(pcm, events=events(clip))
    cond = C7.condition_key(FILTER, fading, CFO)
    cfg = ChannelConfig(snr_db=snr, cfo_hz=CFO, filter_preset=FILTER, fading_profile=fading,
                        seed=C7.point_seed(clip, cond, snr, seed))
    heard = Receiver().listen(np.asarray(HfSsbChannel().apply(sent.pcm, cfg), np.float32))
    size = max(map(len, sent.packets))
    asked = Counter(p.ljust(size, b"\0") for p in sent.packets)
    got = Counter(bytes(b.payload).ljust(size, b"\0") for b in heard.blocks if b.crc_ok)
    good = sum((asked & got).values())
    return {
        "clip": clip,
        "snr_db": snr,
        "fading": fading,
        "asked": len(sent.packets),
        "good": good,
        "wrong": sum(got.values()) - good,
        "asked_bps": sent.payload_bps,
        "good_bps": 8 * size * good / sent.seconds,
        "locked": heard.locked,
        "whole": heard.whole,
    }


def run(clips, snrs, fadings, seed: int, workers: int) -> list[dict]:
    for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
        os.environ.setdefault(v, "1")
    todo = [(c, s, f, seed) for f in fadings for s in snrs for c in clips]
    with ProcessPoolExecutor(workers, multiprocessing.get_context("spawn")) as pool:
        return list(pool.map(point, todo))


def table(rows: list[dict]) -> str:
    out = ["fading           dB  packets      share  bit/s of asked  wrong  locked  whole"]
    for key in dict.fromkeys((r["fading"], r["snr_db"]) for r in rows):
        g = [r for r in rows if (r["fading"], r["snr_db"]) == key]
        good, asked = sum(r["good"] for r in g), sum(r["asked"] for r in g)
        out.append(f"{key[0]:14s} {key[1]:4g}  {good:3d} of {asked:3d}  {good / asked:6.0%}  "
                   f"{np.mean([r['good_bps'] for r in g]):5.1f} of {np.mean([r['asked_bps'] for r in g]):4.1f}   "
                   f"{sum(r['wrong'] for r in g):5d}  {np.mean([r['locked'] for r in g]):5.0%}  {np.mean([r['whole'] for r in g]):5.0%}")
    out.append(f"score: {sum(r['good'] for r in rows) / sum(r['asked'] for r in rows):.3f}")
    return "\n".join(out)


def main(argv=None) -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--full", action="store_true")
    ap.add_argument("--seed", type=int, default=100)
    ap.add_argument("--workers", type=int, default=min(8, os.cpu_count() or 1))
    ap.add_argument("--json")
    a = ap.parse_args(argv)
    clips = [c for c, _ in C7.load_corpus()] if a.full else QUICK
    rows = run(clips, (-3.0, 0.0, 3.0, 6.0, 9.0) if a.full else (0.0, 3.0, 6.0),
               ("none", "watterson_good") if a.full else ("none",), a.seed, a.workers)
    if a.json:
        with open(a.json, "w") as f:
            json.dump(rows, f, indent=1)
    print(table(rows))


if __name__ == "__main__":
    main()
