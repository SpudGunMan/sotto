"""Measures C3 against its SPEC.md gate, clip by clip.

    python -m nascosto.c3_wm_tx.measure                 modes A, B and H, corpus clips, markdown tables
    python -m nascosto.c3_wm_tx.measure --noise         also what is left of the bits in noise
    python -m nascosto.c3_wm_tx.measure --listen DIR    WAVs: original, 0.5 s pause, marked

Word error rate is not here: it needs Whisper, which C7 owns. SPDX-License-Identifier: MIT
"""
from __future__ import annotations

import argparse
from concurrent.futures import ProcessPoolExecutor
import json
import os
import subprocess
import wave

import numpy as np

from nascosto.contracts import WmSlotTx

from . import dsp
from .embedder import SLOT, PitchPath, PitchPhaseEmbedder
from .layout import BITS_V2, bits_v2, harmonics_v2
from .lift import TrebleLift
from .loopback import read

DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data")
SEEDS = (1, 2, 3)
SNRS = (100, 20, 10, 6, 3, 0)


def load(path: str) -> np.ndarray:
    """A 16 kHz mono clip as float."""
    if not os.path.isfile(path):
        raise FileNotFoundError(path)
    try:
        import soundfile
        return np.asarray(soundfile.read(path)[0], float)
    except ImportError:
        raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-f", "f32le", "-ac", "1",
                              "-ar", "16000", "-"], capture_output=True, check=True).stdout
        return np.frombuffer(raw, "<f4").astype(float)


def bits_for(n: int, n_bits: int, seed: int) -> list[WmSlotTx]:
    b = np.random.default_rng(seed).integers(0, 2, (n, max(n_bits, 4)))
    return [WmSlotTx(j, True, n_bits, tuple(int(v) for v in b[j, :n_bits])) for j in range(n)]


def before(x: np.ndarray, n_bits: int) -> np.ndarray:
    """What the embedder is given: Mode H lifts the treble first, and is scored against that."""
    return TrebleLift().push(x) if n_bits == BITS_V2 else x


def sender_path(x: np.ndarray) -> PitchPath:
    path = PitchPath(gate=True)
    path.push(dsp.Fir(dsp.DECIMATE, 2).push(np.concatenate([x, np.zeros(16000)])), True)
    return path


def places(path: PitchPath, j: int, n_bits: int) -> list[int]:
    """Which of slot j's bits have a harmonic to carry them (Modes A and B count them all)."""
    if n_bits != BITS_V2:
        return list(range(n_bits))
    return sorted({i for k in harmonics_v2(path.slot(j))[1] for i in bits_v2(k)})


def papr_db(x: np.ndarray) -> float:
    return float(10 * np.log10(np.max(x ** 2) / np.mean(x ** 2)))


def clip(cid: str, x: np.ndarray, n_bits: int, seeds: tuple[int, ...] = SEEDS) -> dict:
    """Every gate number C3 can measure, averaged over a few random bit patterns."""
    x = before(x, n_bits)
    path = sender_path(x)
    n = len(x) // SLOT
    rows = []
    for seed in seeds:
        e = PitchPhaseEmbedder()
        slots = bits_for(n, n_bits, seed)
        y32 = e.embed(x, slots)
        y, marked = y32.astype(float), e.marked()
        r = dict(sent=sum(len(places(path, j, n_bits)) for j in range(n) if marked[j]), read=0, wrong=0, unmarked_read=0, slots_read=0)
        for s, rx, m in zip(slots, read(y, n_bits), marked):
            r["slots_read"] += rx.n_bits > 0
            r["unmarked_read"] += rx.n_bits > 0 and not m
            if m and rx.n_bits:
                for v, b in ((rx.llr[i], s.bits[i]) for i in places(path, s.slot_idx, n_bits)):
                    r["read"] += v != 0
                    r["wrong"] += v != 0 and (v > 0) != b
        r["bps"] = r["sent"] / (len(x) / 16000)
        r["marked_share"] = float(np.mean(marked))
        r["papr_delta_db"] = papr_db(y) - papr_db(x)
        r["rms_delta_db"] = float(20 * np.log10(np.std(y) / np.std(x)))
        try:
            from pesq import pesq
            a, b = x.astype(np.float32), y32
            for mode in ("nb", "wb"):
                r[f"pesq_{mode}_drop"] = float(pesq(16000, a, a, mode) - pesq(16000, a, b, mode))
        except ImportError:
            pass
        try:
            from pystoi import stoi
            r["stoi_drop"] = float(1 - stoi(x, y, 16000))
        except ImportError:
            pass
        rows.append(r)
    count = ("sent", "read", "wrong", "unmarked_read", "slots_read")
    out = {k: (sum if k in count else np.mean)([r[k] for r in rows]) for k in rows[0]}
    out = {k: int(v) if k in count else float(v) for k, v in out.items()}
    return {"id": cid, "n_bits": n_bits, **out}


def in_noise(x: np.ndarray, n_bits: int, seed: int = 1) -> list[tuple[float, float, int]]:
    """(SNR dB in 2.4 kHz, soft value over noise level, bit sent) for every bit read from the marked
    clip in white noise after a 300-2700 Hz filter. The reader is given the sender's own pitch, the
    slot grid and exact tuning, so pitch and timing errors play no part."""
    x = before(x, n_bits)
    path = sender_path(x)
    n = len(x) // SLOT
    e = PitchPhaseEmbedder()
    slots = bits_for(n, n_bits, seed)
    y = e.embed(x, slots).astype(float)
    marked = e.marked()
    band = dsp.lowpass(2700.0, 16000, 160) - dsp.lowpass(300.0, 16000, 160)
    y = np.convolve(y, band, "same")
    noise = np.convolve(np.random.default_rng(99).standard_normal(len(y)), band, "same")
    out = []
    for snr in SNRS:
        g = np.sqrt(np.mean(y ** 2) / 10 ** (snr / 10) * 8000 / 2400)
        for s, rx, m in zip(slots, read(y + g * noise, n_bits, path, raw=True), marked):
            if m and len(rx):
                out += [(snr, rx[i] / g, s.bits[i]) for i in places(path, s.slot_idx, n_bits)]
    return out


def capacity(v: np.ndarray, bit: np.ndarray, bins: int = 12) -> float:
    """Information per bit read (0..1) that a perfect code could use from these soft values."""
    q = np.argsort(np.abs(v))
    total = 0.0
    for h in np.array_split(q, bins):
        p = np.clip(np.mean((v[h] > 0) != (bit[h] > 0)), 1e-3, 1 - 1e-3)
        total += len(h) * (1 + p * np.log2(p) + (1 - p) * np.log2(1 - p))
    return total / len(v)


def _job(a: tuple) -> object:
    kind, cid, path, n_bits = a
    x = load(path)
    return clip(cid, x, n_bits) if kind == "gate" else (in_noise(x, n_bits), len(x) / 16000)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--noise", action="store_true")
    ap.add_argument("--listen", metavar="DIR")
    ap.add_argument("--mode", default="all", choices=("all", "A", "B", "H"))
    ap.add_argument("--json", metavar="FILE")
    a = ap.parse_args()
    with open(os.path.join(DATA, "corpus_manifest.json")) as f:
        clips = [(c["id"], os.path.join(DATA, c["path"])) for c in json.load(f)["clips"]]
    result = {}
    with ProcessPoolExecutor() as pool:
        for n_bits, name in ((4, "Mode A"), (2, "Mode B"), (BITS_V2, "Mode H")):
            if a.mode not in ("all", name[-1]):
                continue
            rows = list(pool.map(_job, [("gate", c, p, n_bits) for c, p in clips]))
            result[name] = rows
            print(f"\n**{name}**\n\n| Clip | PESQ drop (nb) | PESQ drop (wb) | STOI drop | PAPR change, dB "
                  "| Bit errors | Marked bits read | Bits/s sent |\n|" + "---|" * 8)
            tot = {k: sum(r[k] for r in rows) for k in ("sent", "read", "wrong")}
            mean = {k: np.mean([r.get(k, np.nan) for r in rows]) for k in
                    ("pesq_nb_drop", "pesq_wb_drop", "stoi_drop", "papr_delta_db", "bps")}
            for r in rows + [{"id": "**All**", **mean, **tot}]:
                print(f"| {r['id']} | {r.get('pesq_nb_drop', np.nan):.2f} | "
                      f"{r.get('pesq_wb_drop', np.nan):.2f} | {r.get('stoi_drop', np.nan):.3f} | "
                      f"{r['papr_delta_db']:+.2f} | {100 * r['wrong'] / r['read']:.1f}% | "
                      f"{100 * r['read'] / r['sent']:.0f}% | {r['bps']:.0f} |")
            ex = sum(r["unmarked_read"] for r in rows) / sum(r["slots_read"] for r in rows)
            print(f"\nOf the slots the reader took as voiced, {100 * ex:.0f}% carried nothing.", flush=True)
            if a.noise:
                got = list(pool.map(_job, [("noise", c, p, n_bits) for c, p in clips]))
                q = np.array([v for g, _ in got for v in g])
                secs = sum(s for _, s in got)
                print("\n| SNR in 2.4 kHz | Bit errors | Most a perfect code could carry |\n|---|---|---|")
                for snr in SNRS:
                    w = q[q[:, 0] == snr]
                    err = np.mean((w[:, 1] > 0) != (w[:, 2] > 0))
                    print(f"| {'none' if snr == 100 else f'{snr} dB'} | {100 * err:.0f}% | "
                          f"{capacity(w[:, 1], w[:, 2]) * len(w) / secs:.0f} bit/s |", flush=True)
    if a.json:
        with open(a.json, "w") as f:
            json.dump(result, f, indent=1)
    if a.listen:
        os.makedirs(a.listen, exist_ok=True)
        for cid, p in clips:
            x = load(p)
            y = PitchPhaseEmbedder().embed(x, bits_for(len(x) // SLOT, 4, 1))
            z = np.concatenate([x, np.zeros(8000), y])
            with wave.open(os.path.join(a.listen, f"{cid}_original_then_marked.wav"), "wb") as w:
                w.setparams((1, 2, 16000, 0, "NONE", ""))
                w.writeframes((np.clip(z, -1, 1) * 32767).round().astype("<i2").tobytes())


if __name__ == "__main__":
    main()
