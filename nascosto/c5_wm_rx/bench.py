"""C5 link bench: reference sender -> HF SSB channel -> C5, scored against what was sent.

    python -m nascosto.c5_wm_rx.bench --snr 0 3 --cfo -80 -50 50 80 [--clips libri_251_m ...]

Uses C4 (nascosto.c4_channel) when it is importable, else a small stand-in with the same
conventions (in-band SNR against whole-clip mean power, exact Hilbert shift, random carrier
phase, filter bulk delay removed). Scores: df error, pitch GPE (against C7's YIN track of
the clean clip, 20% tolerance), raw BER on bits both ends used, the share of sent
slots read, and the mutual information the int8 LLRs carry per sent bit.

SPDX-License-Identifier: MIT
"""
from __future__ import annotations

import argparse
import json
import os
import sys

import numpy as np
from scipy import signal

from nascosto.contracts import WM_SLOT_SAMPLES_16K as SLOT_SAMPLES, ChannelConfig

from . import reftx
from .demod import LLR_UNITS_PER_NAT
from .rx import WmReceiver

HERE = os.path.dirname(os.path.abspath(__file__))
NASC = os.path.dirname(HERE)


def load_clip(cid: str) -> np.ndarray:
    import soundfile as sf
    with open(os.path.join(NASC, "data", "corpus_manifest.json")) as f:
        man = json.load(f)
    c = next(c for c in man["clips"] if c["id"] == cid)
    x, fs = sf.read(os.path.join(NASC, "data", c["path"]))
    assert fs == 16000
    return np.asarray(x, float)


def clip_ids() -> list[str]:
    with open(os.path.join(NASC, "data", "corpus_manifest.json")) as f:
        return [c["id"] for c in json.load(f)["clips"]]


def standin_channel(x: np.ndarray, cfg: ChannelConfig, sr: int = 16000) -> np.ndarray:
    """Minimal SSB channel for when C4 isn't on the branch."""
    rng = np.random.default_rng(cfg.seed)
    x = np.asarray(x, float)
    if cfg.filter_preset == "none":
        y = x.copy()
        flt = None
    else:
        if cfg.filter_preset == "ssb_crystal8":
            flt = signal.cheby1(4, 1.0, [300, 2700], "bandpass", fs=sr, output="sos")
        else:
            flt = signal.butter(8, [300, 2700], "bandpass", fs=sr, output="sos")
        w, gd = signal.group_delay(signal.sos2tf(flt), w=np.linspace(500, 2600, 64), fs=sr)
        bulk = int(round(np.mean(gd)))
        y = signal.sosfilt(flt, np.concatenate([x, np.zeros(bulk)]))[bulk:]
    if cfg.cfo_hz:
        th = rng.uniform(0, 2 * np.pi)
        y = np.real(signal.hilbert(y) * np.exp(1j * (2 * np.pi * cfg.cfo_hz * np.arange(len(y)) / sr + th)))
    if cfg.snr_db < 100:
        bp = signal.butter(10, [300, 2700], "bandpass", fs=sr, output="sos")
        s = np.mean(signal.sosfiltfilt(bp, x) ** 2)
        n = signal.sosfiltfilt(bp, rng.standard_normal(len(y)))
        n *= np.sqrt(s / 10 ** (cfg.snr_db / 10) / np.mean(n ** 2))
        y = y + n
    return y


def channel(x: np.ndarray, cfg: ChannelConfig) -> tuple[np.ndarray, str]:
    try:
        from nascosto.c4_channel import HfSsbChannel
    except ImportError:
        return standin_channel(x, cfg), "standin"
    return np.asarray(HfSsbChannel().apply(np.asarray(x, np.float32), cfg), float), "c4"


def mark(x: np.ndarray, n_bits: int = 4, seed: int = 0):
    f0_s, markable, _ = reftx.tx_track(x)
    slots = reftx.random_slots(markable, n_bits, seed)
    y, used = reftx.embed(x, slots, f0_s, markable)
    sent = [s if (s.voiced and used[s.slot_idx]) else None for s in slots[:len(used)]]
    return y, sent


def score(sent, rx_slots, df_true=None, df_hat=None) -> dict:
    """BER on bits both ends used, coverage, LLR mutual information per sent bit."""
    nb = errs = 0
    mi_sum = 0.0
    n_sent_bits = 0
    read_slots = sent_slots = 0
    false_read = 0
    false_mag = []
    for s, r in zip(sent, rx_slots):
        if s is None:
            if r.n_bits:
                false_read += 1
                false_mag.append(np.mean(np.abs(r.llr)))
            continue
        sent_slots += 1
        n_sent_bits += s.n_bits
        if not r.n_bits:
            continue
        read_slots += 1
        for b, q in zip(s.bits, r.llr):
            if q == 0:
                continue
            L = q / LLR_UNITS_PER_NAT
            sgn = 1.0 if b == 1 else -1.0
            mi_sum += 1.0 - np.log2(1.0 + np.exp(-sgn * L))
            nb += 1
            errs += int((q > 0) != (b == 1))
    out = {
        "ber": errs / max(nb, 1),
        "bits_read": nb,
        "coverage": read_slots / max(sent_slots, 1),
        "mi_per_sent_bit": mi_sum / max(n_sent_bits, 1),
        "mi_per_read_bit": mi_sum / max(nb, 1),
        "false_read_slots": false_read,
        "false_read_mean_abs_llr": float(np.mean(false_mag)) if false_mag else 0.0,
    }
    if df_true is not None:
        out["df_err"] = float(df_hat - df_true)
    return out


def ref_pitch(x: np.ndarray) -> np.ndarray:
    """Reference pitch of the clean clip: C7's YIN track (0 = unvoiced), as the M-gates use."""
    from nascosto.c7_eval import metrics as M
    f0, _ = M.yin_f0(np.asarray(x, float), 16000)
    return f0


def gpe(ref_f0: np.ndarray, rx_T) -> float:
    """Gross pitch error (C7's definition: frames voiced in both, off by more than 20%)."""
    from nascosto.c7_eval import metrics as M
    est = np.where(rx_T.vprob > 0.5, rx_T.f0, 0.0)
    g = M.gross_pitch_error(ref_f0, est)
    return 1.0 if g is None else float(g)


def mark_v2(x: np.ndarray, seed: int = 0, hiss=()):
    """Layout version 2 with C3's own sender: treble lift, then C3's embedder (with hiss slots, if
    given: contract version 3). Returns the marked audio and per slot the (place, bit) pairs
    actually sent (empty where C3 left it alone)."""
    from nascosto.c3_wm_tx.embedder import PitchPhaseEmbedder
    from nascosto.c3_wm_tx.lift import TrebleLift
    from nascosto.c3_wm_tx.measure import bits_for, places, sender_path
    from nascosto.c3_wm_tx.layout import BITS_V2
    xl = TrebleLift().push(np.asarray(x, float))
    n = len(x) // 512
    slots = bits_for(n, BITS_V2, seed)
    emb = PitchPhaseEmbedder()
    y = np.asarray(emb.embed(xl, slots, hiss=hiss), float)
    marked = emb.marked()
    path = sender_path(xl)
    sent = []
    for j in range(n):
        if j < len(marked) and marked[j]:
            sent.append([(i, slots[j].bits[i]) for i in places(path, j, BITS_V2)])
        else:
            sent.append([])
    return y, sent


def score_v2(sent, rx_slots, df_true=None, df_hat=None) -> dict:
    """As score(), over the places each slot actually sent."""
    nb = errs = 0
    mi_sum = 0.0
    n_sent_bits = 0
    read_slots = sent_slots = 0
    false_read = 0
    false_mag = []
    for s, r in zip(sent, rx_slots):
        if not s:
            if r.n_bits:
                false_read += 1
                nz = [abs(q) for q in r.llr if q]
                false_mag.append(np.mean(nz) if nz else 0.0)
            continue
        sent_slots += 1
        n_sent_bits += len(s)
        if not r.n_bits:
            continue
        read_slots += 1
        for i, b in s:
            q = r.llr[i]
            if q == 0:
                continue
            L = q / LLR_UNITS_PER_NAT
            sgn = 1.0 if b == 1 else -1.0
            mi_sum += 1.0 - np.log2(1.0 + np.exp(-sgn * L))
            nb += 1
            errs += int((q > 0) != (b == 1))
    out = {
        "ber": errs / max(nb, 1),
        "bits_read": nb,
        "bits_sent": n_sent_bits,
        "coverage": read_slots / max(sent_slots, 1),
        "mi_per_sent_bit": mi_sum / max(n_sent_bits, 1),
        "mi_per_read_bit": mi_sum / max(nb, 1),
        "mi_bits": mi_sum,
        "false_read_slots": false_read,
        "false_read_mean_abs_llr": float(np.mean(false_mag)) if false_mag else 0.0,
    }
    if df_true is not None:
        out["df_err"] = float(df_hat - df_true)
    return out


def evaluate_v2(cid: str, snrs, cfos, filt="ssb_crystal8", seed=11, fading="none", params2=None):
    from .demod2 import Params2
    x = load_clip(cid)
    y, sent = mark_v2(x, seed)
    ref_T = ref_pitch(x)
    dur = len(x) / 16000
    rows = []
    for snr in snrs:
        for cfo in cfos:
            cfg = ChannelConfig(snr_db=snr, cfo_hz=cfo, filter_preset=filt,
                                fading_profile=fading, seed=seed)
            ych, which = channel(y, cfg)
            rx = WmReceiver(params2=Params2(**(params2 or {})))
            slots, _ = rx.demodulate(ych, 16000, 48)
            sc = score_v2(sent, slots, cfo, rx.last["df"])
            sc["gpe"] = gpe(ref_T, rx.last["track"])
            sc["mi_bit_per_s"] = sc["mi_bits"] / dur
            sc.update(clip=cid, snr=snr, cfo=cfo, filt=filt, channel=which,
                      offset=rx.last["info"]["offset"], ref_agreement=rx.last["info"]["ref_agreement"])
            rows.append(sc)
    return rows


def score_hiss(bits: np.ndarray, rx_slots, start_in_clip: int) -> dict:
    """bits: [sender slot, 120] sent. rx_slots: HissSlotRx read from the clip cut start_in_clip
    samples in; the reader's slot 0 began start_in_clip + last_hiss["start"] samples into the clip.
    What a perfect code could carry (binned, C3's information()) and what a code that takes the
    LLRs at their word gets (at_its_word()), in bits."""
    from nascosto.c3_wm_tx import hiss_reader as HR
    q = np.array([s.llr for s in rx_slots], float).reshape(-1, bits.shape[1])
    J = int(round(start_in_clip / SLOT_SAMPLES))
    lo = max(-J, 0)
    m = min(len(q), len(bits) - J)
    q, d = q[lo:m], bits[J + lo:J + m]
    return {"bits_info": HR.information(q.ravel(), d.ravel()), "bits_at_word": HR.at_its_word(q.ravel(), d.ravel()),
            "ber": float(np.mean(((q > 0) != (d == 1))[q != 0])), "erased": float(np.mean(q == 0))}


def evaluate_hiss(cid: str, snrs, cfos, crop: int = 0, filt="ssb_crystal8", seed=11, fading="none",
                  hiss_params=None, mode_h=False):
    """Mode H plus the hiss, both sent; the hiss read blind from the channel output cut crop samples
    in (and, with mode_h, Mode H read too)."""
    from nascosto.c3_wm_tx import hiss_reader as HR
    from .hissrx import HissParams
    x = load_clip(cid)
    tx = HR.random_slots(len(x) // SLOT_SAMPLES, seed)
    bits = np.array([s.bits for s in tx])
    y, sent = mark_v2(x, seed, hiss=tx)
    rows = []
    for snr in snrs:
        for cfo in cfos:
            cfg = ChannelConfig(snr_db=snr, cfo_hz=cfo, filter_preset=filt, fading_profile=fading, seed=seed)
            ych, which = channel(y, cfg)
            r = ych[crop:]
            rx = WmReceiver(hiss_params=HissParams(**(hiss_params or {})))
            hs = rx.demodulate_hiss(r)
            h = rx.last_hiss
            at = crop + h["start"]
            sc = score_hiss(bits, hs, at)
            sec = len(r) / 16000
            sc.update(clip=cid, snr=snr, cfo=cfo, crop=crop, filt=filt, channel=which, df=h["df"],
                      info_bit_per_s=sc["bits_info"] / sec, at_word_bit_per_s=sc["bits_at_word"] / sec,
                      timing_err=int((at + SLOT_SAMPLES // 2) % SLOT_SAMPLES - SLOT_SAMPLES // 2),
                      row_ok=h["pattern_row"] == int(round(at / SLOT_SAMPLES)) % 64)
            if mode_h:
                slots, _ = rx.demodulate(r, 16000, 48)
                J = int(round((crop + rx.last["info"]["offset"]) / SLOT_SAMPLES))
                m = score_v2(sent[max(J, 0):], slots)
                sc.update(mode_h_mi_bit_per_s=m["mi_bits"] / sec, mode_h_ber=m["ber"])
            rows.append(sc)
    return rows


def evaluate(cid: str, snrs, cfos, filt="ssb_crystal8", n_bits=4, seed=11, fading="none"):
    x = load_clip(cid)
    y, sent = mark(x, n_bits, seed)
    ref_T = ref_pitch(x)
    rows = []
    for snr in snrs:
        for cfo in cfos:
            cfg = ChannelConfig(snr_db=snr, cfo_hz=cfo, filter_preset=filt,
                                fading_profile=fading, seed=seed)
            ych, which = channel(y, cfg)
            rx = WmReceiver()
            slots, _ = rx.demodulate(ych, 16000, n_bits)
            sc = score(sent, slots, cfo, rx.last["df"])
            sc["gpe"] = gpe(ref_T, rx.last["track"])
            sc.update(clip=cid, snr=snr, cfo=cfo, filt=filt, channel=which,
                      offset=rx.last["info"]["offset"])
            rows.append(sc)
    return rows


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--clips", nargs="*", default=None)
    ap.add_argument("--snr", nargs="*", type=float, default=[0.0, 3.0])
    ap.add_argument("--cfo", nargs="*", type=float, default=[-80, -50, 50, 80])
    ap.add_argument("--filter", default="ssb_crystal8")
    ap.add_argument("--fading", default="none")
    ap.add_argument("--bits", type=int, default=4)
    ap.add_argument("--jobs", type=int, default=os.cpu_count() or 1)
    ap.add_argument("--json", default=None)
    ap.add_argument("--p2", default="{}", help="Params2 overrides for Mode H, as a Python dict")
    a = ap.parse_args(argv)
    clips = a.clips or clip_ids()
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(a.jobs) as ex:
        if a.bits == 48:
            import ast
            p2 = ast.literal_eval(a.p2)
            futs = [ex.submit(evaluate_v2, c, a.snr, a.cfo, a.filter, 11, a.fading, p2) for c in clips]
        else:
            futs = [ex.submit(evaluate, c, a.snr, a.cfo, a.filter, a.bits, 11, a.fading) for c in clips]
        rows = [r for f in futs for r in f.result()]
    for r in rows:
        print(f"{r['clip']:16s} snr {r['snr']:5.1f} cfo {r['cfo']:6.1f}  df_err {r['df_err']:+6.2f}"
              f"  gpe {r['gpe']:.3f}  ber {r['ber']:.3f}  cov {r['coverage']:.2f}"
              f"  mi {r['mi_per_sent_bit']:.3f}/{r['mi_per_read_bit']:.3f}  off {r['offset']}"
              + (f"  {r['mi_bit_per_s']:.1f} bit/s" if "mi_bit_per_s" in r else ""))
    for snr in a.snr:
        sel = [r for r in rows if r["snr"] == snr]
        nread = max(sum(r["bits_read"] for r in sel), 1)
        ber = sum(r["ber"] * r["bits_read"] for r in sel) / nread
        line = (f"SNR {snr:+.1f} dB: max |df_err| {max(abs(r['df_err']) for r in sel):.2f} Hz,"
                f" mean GPE {np.mean([r['gpe'] for r in sel]):.3f},"
                f" pooled BER {ber:.3f},"
                f" mean coverage {np.mean([r['coverage'] for r in sel]):.2f},"
                f" mean MI/sent bit {np.mean([r['mi_per_sent_bit'] for r in sel]):.3f}")
        if sel and "mi_bit_per_s" in sel[0]:
            line += f", mean {np.mean([r['mi_bit_per_s'] for r in sel]):.1f} bit/s"
        print(line)
    if a.json:
        with open(a.json, "w") as f:
            json.dump(rows, f, indent=1)


if __name__ == "__main__":
    sys.exit(main())
