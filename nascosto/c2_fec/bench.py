"""Synthetic benches for C2. `python -m nascosto.c2_fec.bench WHAT` from the repo root (--help).

Channel model
  voicing     runs of voiced and unvoiced slots with geometric lengths, mean RUN slots for a 50%
              share (C3's mask of the corpus clips: 3 to 5 voiced, 5 to 12 unvoiced)
  mismatch    at a voicing edge the receiver's edge lands one slot early or late, often enough
              that `mismatch` of all slots differ. A marked slot it misses is an erasure. An
              unmarked slot it reads gives cos(theta) of a random phase, leaning to bit 0, where
              a marked one gives +-1 (`wild`: +-1 too, stronger than real speech, see README.md)
  lost        share of the *marked* slots the receiver also erases, in bursts (a fade)
  noise       y = (+-1) + white Gaussian noise, int8 LLR = 32 y. Raw bit error rate
              p = Q(sqrt(2 Es/N0)), Es the energy of one coded bit in a slot

Eb/N0
  Eb = energy of every coded bit sent / payload bits sent, so CRC, code and the voiced slots that
  fill up a block's last step are all paid for. A slot the receiver misses still cost its energy.
  An unvoiced slot carries no mark, so it costs nothing.

SPDX-License-Identifier: MIT
"""
from __future__ import annotations

import argparse
import json
import os
import time
from math import erfc, sqrt
from multiprocessing import get_context

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS"):      # the pool is the parallelism
    os.environ.setdefault(_v, "1")
import numpy as np                                          # noqa: E402

from ..contracts import WM_SLOT_MS, WmSlotRx                # noqa: E402
from . import FecConfig, SlotFec, StreamDecoder, conv, framing     # noqa: E402

RUN = 5.0
LEAN = 0.62             # share of unmarked soft values that favour bit 0 (0.69 to 0.84 in unmarked_speech.npz)
SLOT_S = WM_SLOT_MS / 1000.0
HERE = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(HERE, "speech_masks.json")) as _f:
    SPEECH = json.load(_f)["masks"]


def workers(n=None):
    """A process pool. Spawned: a fork inherits numpy's threads, and can hang."""
    return get_context("spawn").Pool(n)


def raw_ber(esn0):
    return 0.5 * erfc(sqrt(esn0))


def esn0_for_ber(p):
    lo, hi = 1e-6, 50.0
    for _ in range(80):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if raw_ber(mid) > p else (lo, mid)
    return lo


def runs(rng, n, share, run=RUN):
    """n slots, on for `share` of them in geometric bursts; the shorter kind averages `run`. With
    share "speech", the corpus clips' own voicing."""
    if share == "speech":
        clips = [np.array(list(m)) == "1" for m in SPEECH.values()]
        return np.concatenate([clips[i] for i in rng.integers(0, len(clips), n // 370 + 1)])[:n]
    if share <= 0 or share >= 1:
        return np.full(n, share >= 1)
    on, off = run * max(1, share / (1 - share)), run * max(1, (1 - share) / share)
    out, v = np.zeros(0, bool), rng.random() < share
    parts, total = [], 0
    while total < n:
        k = rng.geometric(1 / (on if v else off))
        parts.append(np.full(k, v))
        total, v = total + k, not v
    out = np.concatenate(parts)
    return out[:n]


def misread(rng, mask, mismatch):
    """The receiver's voicing: the sender's, with edges moved by one slot."""
    edges = np.flatnonzero(mask[1:] != mask[:-1]) + 1
    rx = mask.copy()
    if len(edges):
        for e in edges[rng.random(len(edges)) < mismatch * len(mask) / len(edges)]:
            t = e - rng.integers(0, 2)              # the slot before the edge, or after it
            rx[t] = ~mask[t]
    return rx


def natural(rng, shape, wild=False):
    """Soft values of unmarked speech, before noise."""
    size = 1.0 if wild else np.abs(np.cos(2 * np.pi * rng.random(shape)))
    return size * np.where(rng.random(shape) < LEAN, -1.0, 1.0)


def receive(rng, tx, rx_voiced, esn0, bps, lost=None, wild=False, scale=32.0):
    """WmSlotTx -> WmSlotRx through the channel model."""
    n = len(tx)
    x = natural(rng, (n, bps), wild)
    for t, s in enumerate(tx):
        if s.n_bits:
            x[t] = 2.0 * np.array(s.bits) - 1.0
    y = x + rng.normal(size=x.shape) / sqrt(2 * esn0)
    q = np.clip(np.round(scale * y), -127, 127).astype(int)
    q[q == 0] = 1                                           # 0 would mean erased
    hear = rx_voiced if lost is None else rx_voiced & ~lost
    return as_slots(q, hear, bps)


def as_slots(q, hear, bps):
    return [WmSlotRx(t, 200 if h else 20, bps if h else 0, tuple(q[t].tolist()) if h else (), 140.0, 0.0, 0.0)
            for t, h in enumerate(hear)]


def run_link(args):
    """One message through the link: counts to add up."""
    cfg, bps, level, n_blocks, share, mismatch, lost, wild, seed = args
    rng, fec = np.random.default_rng(seed), SlotFec(cfg)
    slots = int(1.4 * n_blocks * (cfg.voiced_slots(bps) + cfg.step / 3) / (0.33 if share == "speech" else share)) + 100
    mask = runs(rng, slots, share)
    n_blocks = min(n_blocks, fec.capacity_bytes(mask, bps) // cfg.block_bytes)
    msg = rng.bytes(n_blocks * cfg.block_bytes)
    tx = fec.encode_slots(msg, mask, bps)
    used = max((t.slot_idx for t in tx if t.n_bits), default=0) + 1
    # level: ("esn0", ratio) or ("ebn0", dB)
    esn0 = level[1] if level[0] == "esn0" else 10 ** (level[1] / 10) * 8 * len(msg) / sum(t.n_bits for t in tx)
    rx = receive(rng, tx, misread(rng, mask, mismatch), esn0, bps, runs(rng, slots, lost) if lost else None, wild)
    got = {b.block_idx: b for b in fec.decode_slots(rx[:used + 8]) if b.crc_ok}
    sent = {i: msg[i * cfg.block_bytes:(i + 1) * cfg.block_bytes] for i in range(n_blocks)}
    right = [i for i in sent if i in got and got[i].payload == sent[i]]
    extra = [got[i].payload in sent.values() for i in got if i not in right]
    spans = [got[i].end_slot - got[i].start_slot + 1 for i in right]
    return dict(esn0=esn0, sent=n_blocks, right=len(right), wrong=extra.count(False),
                misplaced=extra.count(True), slots=used, spans=spans)


def link(pool, cfg, bps, level, share=0.5, mismatch=0.05, lost=0.0, wild=False, blocks=1200, per=40, seed=1):
    """wrong: accepted blocks that were never sent. misplaced: sent, but given another block's index."""
    jobs = [(cfg, bps, level, per, share, mismatch, lost, wild, [seed, i]) for i in range(-(-blocks // per))]
    r = pool.map(run_link, jobs, chunksize=1)
    tot = {k: sum(x[k] for x in r) for k in ("sent", "right", "wrong", "misplaced", "slots")}
    spans = np.concatenate([x["spans"] for x in r]) if tot["right"] else np.zeros(1)
    bler = 1 - tot["right"] / tot["sent"]
    return dict(raw_ber=round(raw_ber(np.mean([x["esn0"] for x in r])), 3), bler=round(bler, 4), se=round(sqrt(max(bler * (1 - bler), 1 / tot["sent"]) / tot["sent"]), 4),
                wrong=tot["wrong"], misplaced=tot["misplaced"], blocks=tot["sent"],
                net_bps=round(8 * cfg.block_bytes * tot["right"] / (tot["slots"] * SLOT_S), 1),
                block_s=round(float(np.mean(spans)) * SLOT_S, 2),
                block_s_p95=round(float(np.percentile(spans, 95)) * SLOT_S, 2))


# ---------------------------------------------------------------------------------- false alarms

UNMARKED = {
    "speech": "the eight corpus clips unmarked, as C4's 300-2700 Hz filter and C3's loopback reader give them",
    "noise": "white noise, no lean",
    "lean80": "random phases leaning 80% to 0, no noise",
    "zeros": "every voiced slot reads four strong 0s",
}


def run_unmarked(args):
    """Slots of unmarked input -> (blocks' worth of voiced slots, blocks accepted, CRC passes).
    There are only 98 s of speech, so each pass over it draws another whitening sequence, which
    makes it a new trial of the receiver on the same soft values."""
    cfg, kind, seed = args
    rng = np.random.default_rng(seed)
    if kind == "speech":
        framing.PN = rng.integers(0, 2, 4096).astype(np.uint8)
        with np.load(os.path.join(HERE, "unmarked_speech.npz")) as f:
            clips = np.split(f["llr"].astype(int), np.cumsum(f["lengths"])[:-1])
        q = clips[seed[1] % len(clips)]
        hear = q.any(1)
    else:
        hear = runs(rng, 4000, 0.5)
        x = {"noise": lambda n: rng.normal(size=n), "zeros": lambda n: np.full(n, -3.0),
             "lean80": lambda n: np.abs(np.cos(2 * np.pi * rng.random(n))) * np.where(rng.random(n) < 0.8, -1, 1)
             }[kind]((len(hear), 4))
        q = np.clip(np.round(32 * x), -127, 127).astype(int)
        q[q == 0] = 1
    d, passes = StreamDecoder(cfg), []
    judge = d._judge
    d._judge = lambda c: (passes.append(c.margin), judge(c))[1]
    out = d.push(as_slots(q, hear, 4)) + d.flush()
    return hear.sum() / cfg.voiced_slots(4), sum(b.crc_ok for b in out), passes


def unmarked(pool, cfg, kind, blocks, seed=9):
    each = (375 * 0.45 if kind == "speech" else 2000) / cfg.voiced_slots(4)
    r = pool.map(run_unmarked, [(cfg, kind, [seed, i]) for i in range(int(np.ceil(blocks / each)))], chunksize=4)
    tot, false = sum(x[0] for x in r), sum(x[1] for x in r)
    return dict(kind=kind, block_times=int(tot), false_blocks=int(false), rate=float(false / tot),
                upper95=float(poisson_upper(false) / tot), crc_passes=sum(len(x[2]) for x in r),
                clearest=round(float(max(max(x[2], default=0) for x in r)), 3))


def poisson_upper(k):
    """95% upper confidence limit on a Poisson mean after seeing k events."""
    lo, hi = float(k), k + 10 + 5 * sqrt(k + 1)
    for _ in range(60):
        m, term, cdf = (lo + hi) / 2, 1.0, 1.0
        for i in range(1, k + 1):
            term *= m / i
            cdf += term
        lo, hi = (m, hi) if cdf * np.exp(-m) > 0.05 else (lo, m)
    return hi


# --------------------------------------------------------------------------------------- the runs

def capacity(esn0, n=200_000):
    """Bits per coded bit that any code could carry with +-1 signalling and soft values."""
    y = 1 + np.random.default_rng(0).normal(size=n) / sqrt(2 * esn0)
    return float(1 - np.mean(np.logaddexp(0, -4 * esn0 * y)) / np.log(2))


RATES = {"1/2": 0.5, "2/5": 0.4, "1/3": 1 / 3, "1/4": 0.25}
BERS = (0.02, 0.05, 0.08, 0.12, 0.15, 0.20)
MISMATCH = {"none": dict(mismatch=0.0), "5% of edges": dict(mismatch=0.05 * 2 / (2 * RUN)),
            "5% of slots": dict(mismatch=0.05), "5% of slots, wild": dict(mismatch=0.05, wild=True)}


def bench_gate(pool):
    """The C2 gate: 50% bursty erasures, edge mismatch, BLER against Eb/N0."""
    for bps in (4, 2):
        for name, rate in RATES.items():
            cfg = FecConfig(rate=rate)
            for mm, kw in MISMATCH.items():
                for db in ((4.5,) if bps == 2 else (3.0, 4.5, 6.0, 8.0)):
                    if bps == 2 and mm != "5% of slots":
                        continue
                    r = link(pool, cfg, bps, ("ebn0", db), blocks=2000, **kw)
                    yield dict(mode="A" if bps == 4 else "B", rate=name, mismatch=mm, ebn0=db, **r)
    # the other reading: half of the slots the sender marked never arrive
    for name, rate in RATES.items():
        cfg = FecConfig(rate=rate)
        r = link(pool, cfg, 4, ("ebn0", 4.5), mismatch=0.0, lost=0.5, blocks=800)
        yield dict(mode="A", rate=name, mismatch="none, 50% of marked slots lost", ebn0=4.5, **r)


def bench_table(pool):
    """Net bits per second and BLER against raw bit errors, voiced share and code rate."""
    for share in (0.6, 0.5, 0.4, "speech"):
        for ber in BERS:
            es = esn0_for_ber(ber)
            on = np.mean(runs(np.random.default_rng(0), 10**6, share))
            ceiling = round(capacity(es) * on * 4 / SLOT_S, 1)
            for name, rate in RATES.items():
                r = link(pool, FecConfig(rate=rate), 4, ("esn0", es), share=share, blocks=800)
                yield dict(voiced=share, rate=name, ceiling_bps=ceiling, **r)


def bench_lookahead(pool):
    """Block length, which is the wait before a block can be decoded, against what it buys."""
    for nbytes, crc_bits in ((1, 8), (2, 8), (2, 12), (4, 8), (4, 12), (8, 12), (8, 16), (12, 16)):
        for name in ("1/2", "1/3"):
            cfg = FecConfig(block_bytes=nbytes, crc_bits=crc_bits, rate=RATES[name])
            for ber in (0.05, 0.12):
                r = link(pool, cfg, 4, ("esn0", esn0_for_ber(ber)), blocks=1200)
                yield dict(payload_bits=8 * nbytes, crc=crc_bits, rate=name, **r)


def bench_false(pool, blocks=32_000):
    """False blocks on input that carries nothing."""
    for name, kind, n in (("1/2", "speech", blocks * 3 // 2), ("1/2", "lean80", blocks), ("1/2", "noise", blocks),
                          ("1/2", "zeros", blocks // 4), ("1/3", "speech", blocks), ("1/4", "speech", blocks)):
        yield dict(code=name, **unmarked(pool, FecConfig(rate=RATES[name]), kind, n))


def run_code(args):
    """Block error rate of the code alone, its place known: n coded bits a block, the mother code's
    bits sent over and over when n is more than there are."""
    n_info, n, esn0, blocks, seed = args
    rng = np.random.default_rng(seed)
    info = rng.integers(0, 2, (blocks, n_info)).astype(np.uint8)
    sent = np.stack([framing.block_bits(u, n) for u in info])
    y = 2.0 * sent - 1 + rng.normal(size=sent.shape) / sqrt(2 * esn0)
    return float((conv.viterbi(framing.gather(y, n_info)) != info).any(1).mean())


def bench_low(pool, blocks=4000):
    """Very low code rates, for a channel that offers many weak bits (SPEC.md section 7, layout
    version 2): the share of a perfect code's payload this one delivers, by payload size."""
    for info_per_bit in (0.05, 0.10, 0.30):
        lo, hi = 1e-3, 10.0
        for _ in range(40):
            es = sqrt(lo * hi)
            lo, hi = (es, hi) if capacity(es) < info_per_bit else (lo, es)
        for payload, crc_bits in ((8, 8), (16, 8), (16, 12), (24, 12), (32, 12), (64, 12), (64, 16)):
            shares = (0.25, 0.3, 0.35, 0.4, 0.45, 0.5, 0.55, 0.6, 0.65, 0.7)       # payload + CRC over capacity
            n_info = payload + crc_bits
            ns = [round(n_info / (q * info_per_bit)) for q in shares]
            err = pool.map(run_code, [(n_info, n, es, blocks, [7, i]) for i, n in enumerate(ns)], chunksize=1)
            net = [payload * (1 - e) / (n * info_per_bit) for e, n in zip(err, ns)]
            best = int(np.argmax(net))
            safe = max((i for i, e in enumerate(err) if e <= 0.05), default=0)
            yield dict(info_per_bit=info_per_bit, raw_ber=round(raw_ber(es), 3), payload_bits=payload, crc=crc_bits,
                       share_at_5pct_loss=round(net[safe], 3), bler=round(err[safe], 3), coded_bits=ns[safe],
                       best_share=round(net[best], 3), best_bler=round(err[best], 3))


WHAT = {"gate": bench_gate, "table": bench_table,
        "lookahead": bench_lookahead, "low": bench_low, "false": bench_false}


def main():
    ap = argparse.ArgumentParser(description="C2 benches; results are merged into measured.json")
    ap.add_argument("what", nargs="*", default=list(WHAT), help=f"any of {', '.join(WHAT)} (default all)")
    ap.add_argument("--procs", type=int, default=os.cpu_count())
    ap.add_argument("--out", default=os.path.join(HERE, "measured.json"))
    a = ap.parse_args()
    with workers(a.procs) as pool:
        for w in a.what:
            t0 = time.time()
            rows = []
            for r in WHAT[w](pool):
                rows.append(r)
                print(w, " ".join(f"{k}={v}" for k, v in r.items()), flush=True)
            print(f"{w}: {time.time() - t0:.0f} s", flush=True)
            res = json.load(open(a.out)) if os.path.exists(a.out) else {}
            res[w] = rows
            with open(a.out, "w") as f:
                f.write("{\n" + ",\n".join(f'"{k}": [\n' + ",\n".join(json.dumps(r) for r in v) + "\n]"
                                          for k, v in res.items()) + "\n}\n")


if __name__ == "__main__":
    main()
