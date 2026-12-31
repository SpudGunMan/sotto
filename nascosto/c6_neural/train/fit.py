"""Train one of the two networks for some minutes, on the CPU.

    python -m nascosto.c6_neural.train.fit place OUT.pt MINUTES HELD_OUT.pkl TRAIN.pkl... [--start OTHER.pt] [--rate 1e-3]
    python -m nascosto.c6_neural.train.fit where PLACE.pt  X.pkl...         (adds "placed": what PLACE.pt makes of every example)
    python -m nascosto.c6_neural.train.fit mel OUT.pt MINUTES HELD_OUT.pkl TRAIN.pkl...

SPDX-License-Identifier: MIT
"""
from __future__ import annotations

import argparse
from concurrent.futures import ProcessPoolExecutor
import multiprocessing
import os
import pickle
import queue
import threading
import time

import numpy as np
import torch
import torch.nn.functional as F

from nascosto.c6_neural.features import features
from nascosto.c6_neural.place import phones, place
from nascosto.contracts import PhonemeEvent

from .data import Speech
from .nets import Features, MelNet, PlaceNet


def half():
    return torch.autocast("cpu", dtype=torch.bfloat16)


class PlaceLoss:
    names = "odds, lengths, frames right"

    def __init__(self, net):
        self.net, self.feat = net, Features()

    def __call__(self, batch):
        audio, ids, marks, mask, target, log_frames = batch
        with half():
            odds, guess = self.net(self.feat(audio), ids, marks, mask)
        a = F.cross_entropy(odds.transpose(1, 2), target, ignore_index=-100)
        b = ((guess - log_frames) ** 2 * mask).sum() / mask.sum()
        known = target >= 0
        return a + 0.3 * b, (a, b, (odds.argmax(-1) == target)[known].float().mean())


class MelLoss:
    names = "mel error, phonemes by ear"

    def __init__(self, net):
        self.net, self.feat = net, Features()

    def __call__(self, batch):
        audio, mel, ids, flags, true, mask = batch
        with half():
            made, ear = self.net(self.feat(audio), ids, flags)
        a = ((made.float().transpose(1, 2) - mel).abs() * mask[:, None]).sum() / mask.sum() / 100
        b = (F.cross_entropy(ear.float().transpose(1, 2), true, reduction="none") * mask).sum() / mask.sum()
        return a + 0.3 * b, (a, b)


def fit(net, loss, make, held_out, out: str, minutes: float, rate: float) -> None:
    """AdamW with a warm start and a cosine end; what is kept is the running mean of the weights."""
    opt = torch.optim.AdamW(net.parameters(), rate, betas=(0.9, 0.98), weight_decay=0.02)
    mean = {k: v.clone() for k, v in net.state_dict().items()}
    ready: queue.Queue = queue.Queue(6)

    def feed():
        rng = np.random.default_rng()
        while True:
            ready.put(make(rng))
    threading.Thread(target=feed, daemon=True).start()
    t0 = said = time.time()
    step, seen = 0, []
    while (done := (time.time() - t0) / 60 / minutes) < 1:
        for g in opt.param_groups:
            g["lr"] = rate * min(1, (step + 1) / 200) * (0.49 * (1 + np.cos(np.pi * done)) + 0.02)
        total, parts = loss(ready.get())
        total.backward()
        torch.nn.utils.clip_grad_norm_(net.parameters(), 1.0)
        opt.step()
        opt.zero_grad()
        step += 1
        seen.append([p.item() for p in parts])
        with torch.no_grad():
            for k, v in net.state_dict().items():
                mean[k].lerp_(v, 1 - min(0.998, (step + 1) / (step + 20)))
        if time.time() - said > 120:
            said, now = time.time(), {k: v.clone() for k, v in net.state_dict().items()}
            net.load_state_dict(mean)
            with torch.no_grad():
                check = np.mean([[p.item() for p in loss(b)[1]] for b in held_out], 0)
            net.load_state_dict(now)
            torch.save(mean, out)
            print(f"{(said - t0) / 60:.0f} min, step {step} ({loss.names}): {np.round(np.mean(seen[-200:], 0), 3)}, "
                  f"held out {np.round(check, 3)}", flush=True)
    torch.save(mean, out)


def _where(job) -> str:
    net_path, path = job
    torch.set_num_threads(1)
    net = PlaceNet()
    net.load_state_dict(torch.load(net_path))
    with open(path, "rb") as f:
        items = pickle.load(f)
    off = []
    with torch.no_grad():
        for u in items:
            said = phones(PhonemeEvent(*map(int, e), 255) for e in u["events"])
            ids, marks = torch.tensor([[p.ph_id for p in said]]), torch.tensor([[p[1:5] for p in said]], dtype=torch.float32)
            u["placed"] = []
            for x in u["received"]:
                odds, log_frames = net(torch.from_numpy(features(x / 32000))[None], ids, marks, torch.ones(1, len(said)))
                at = place(torch.log_softmax(odds[0], -1).numpy(), log_frames[0].numpy(), said, None)
                u["placed"].append(at.astype(np.int32))
                off.append(np.abs(at[:, 0] * 256 / 24 - [p.start_ms for p in said]))
    with open(path + ".new", "wb") as f:
        pickle.dump(items, f)
    os.replace(path + ".new", path)
    off = np.concatenate(off)
    return f"{path}: {np.mean(off < 60):.1%} within 60 ms, {np.mean(off < 120):.1%} within 120"


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("what", choices=("place", "where", "mel"))
    p.add_argument("net")
    p.add_argument("rest", nargs="+")
    p.add_argument("--start")
    p.add_argument("--rate", type=float, default=1e-3)
    a = p.parse_args()
    if a.what == "where":
        with ProcessPoolExecutor(os.cpu_count(), multiprocessing.get_context("spawn")) as pool:
            for line in pool.map(_where, [(a.net, x) for x in a.rest]):
                print(line, flush=True)
        return
    minutes, held, *paths = a.rest
    speech, other = Speech(paths), Speech([held], train=False)
    print(f"{len(speech.items)} utterances, {speech.hours():.1f} h", flush=True)
    net = PlaceNet() if a.what == "place" else MelNet()
    if a.start:
        net.load_state_dict(torch.load(a.start))
    loss = PlaceLoss(net) if a.what == "place" else MelLoss(net)
    make, check = (s.place_batch if a.what == "place" else s.mel_batch for s in (speech, other))
    fit(net, loss, make, [check(np.random.default_rng(k)) for k in range(4)], a.net, float(minutes), a.rate)


if __name__ == "__main__":
    main()
