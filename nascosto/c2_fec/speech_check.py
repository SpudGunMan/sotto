"""C2 over real speech, with watermark/harmonic.py standing in for C3 and C5.

  python -m nascosto.c2_fec.speech_check          (needs scipy, soundfile, and the C pitch tracker:
                                                   make lib && make -C watermark/c full)

Each corpus clip is repeated three times, marked with C2's coded bits by the FM watermark's sender
at 8 kHz, given white noise (SNR in 2.4 kHz) and a 300-2700 Hz filter, and read by the watermark's
receiver, which is told the slot timing. No tuning error or fading. The watermark modem was made
for FM, so its error rates say nothing about what C3 and C5 will reach. What this does test is C2
against real voicing, including slots the receiver reads that the sender never marked.
SPDX-License-Identifier: MIT
"""
from __future__ import annotations

import json
import os
import sys

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import numpy as np                                          # noqa: E402
import soundfile as sf                                      # noqa: E402
from scipy import signal                                    # noqa: E402

from ..contracts import WmSlotRx                            # noqa: E402
from . import FecConfig, SlotFec                            # noqa: E402
from .bench import workers                                  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "data")
sys.path.insert(0, os.path.join(HERE, "..", "..", "watermark"))
import harmonic as hm                                       # noqa: E402
import ota                                                  # noqa: E402

BAND = signal.butter(6, [300, 2700], "bandpass", fs=hm.FS, output="sos")
SNRS = (None, 20, 10)       # dB, None = no noise


def noisy(x, snr, seed=1):
    if snr is not None:
        sigma = np.sqrt(np.mean(x ** 2) / 10 ** (snr / 10) * (hm.FS / 2) / 2400)
        x = x + sigma * np.random.default_rng(seed).normal(size=len(x))
    return signal.sosfilt(BAND, x)


def as_slots(soft):
    """The watermark's soft values (+ = 0) as contract slots (+ = 1)."""
    level = np.median(np.abs(soft[soft != 0]))
    q = np.clip(np.round(-40 * soft / level), -127, 127).astype(int)
    return [WmSlotRx(j, 200, 4, tuple(r.tolist()), 140.0, 0.0, 0.0) if r.any() else
            WmSlotRx(j, 0, 0, (), 0.0, 0.0, 0.0) for j, r in enumerate(q)]


def check(args):
    clip, rate = args
    track, p, fec = ota.c_tracker(), hm.Params(), SlotFec(FecConfig(rate=rate))
    x, fs = sf.read(os.path.join(DATA, clip["path"]))
    x = np.tile(signal.resample_poly(x, hm.FS, fs), 3)
    f, v = track(x)
    fb, vb = track(signal.sosfilt(BAND, x))
    tr = fb, v & vb & (np.abs(np.log(fb / f)) < 0.05)       # hm.tx_track's rule
    mask = np.array([lay[3] for lay in hm._slot_layout(len(x), *tr, p)])
    msg = np.random.default_rng(3).bytes(fec.capacity_bytes(mask))
    tx = fec.encode_slots(msg, mask)
    # slots C2 left empty (after the message) are marked with zeros here
    y, _ = hm.embed(x, lambda j: list(tx[j].bits) or [0] * 4, p, tr)

    def hear(audio):
        rx = hm.Receiver(audio, p, track(audio))
        return hm.derotate(rx.soft(0, rx.equalizer(0)))[0]

    rows, size = [], fec.cfg.block_bytes
    for snr in SNRS:
        soft = hear(noisy(y, snr))
        n = min(len(soft), len(tx))
        sent = np.array([t.bits or (0,) * 4 for t in tx[:n]])
        marked, got = np.array([t.n_bits > 0 for t in tx[:n]]), (soft[:n] != 0).any(1)
        read = (soft[:n] != 0) & marked[:, None]
        ok = [b for b in fec.decode_slots(as_slots(soft)) if b.crc_ok]
        right = sum(b.payload == msg[size * b.block_idx:size * (b.block_idx + 1)] for b in ok)
        rows.append(dict(snr=snr, raw_ber=float(((soft[:n] < 0) != sent)[read].mean()),
                         missed=float((marked & ~got).mean()), extra=float((got & ~marked).mean()),
                         sent=len(msg) // size, right=right, wrong=len(ok) - right))
    false = sum(b.crc_ok for b in fec.decode_slots(as_slots(hear(noisy(x, None)))))
    return dict(clip=clip["id"], rate=rate, seconds=len(x) / hm.FS, voiced=float(mask.mean()),
                sent_bps=8 * len(msg) / (len(x) / hm.FS), unmarked_false=false, rows=rows)


def main():
    with open(os.path.join(DATA, "corpus_manifest.json")) as f:
        clips = json.load(f)["clips"]
    with workers() as pool:
        for name, rate in (("1/2", 0.5), ("1/3", 1 / 3), ("1/4", 0.25)):
            res = pool.map(check, [(c, rate) for c in clips], chunksize=1)
            secs = sum(r["seconds"] for r in res)
            print(f"rate {name}: {np.mean([r['sent_bps'] for r in res]):.1f} payload bit/s sent, slots marked "
                  f"{np.mean([r['voiced'] for r in res]):.0%}, false blocks on unmarked speech "
                  f"{sum(r['unmarked_false'] for r in res)} in {secs:.0f} s")
            for i, snr in enumerate(SNRS):
                rows = [r["rows"][i] for r in res]
                t = {k: sum(r[k] for r in rows) for k in ("sent", "right", "wrong")}
                m = {k: np.mean([r[k] for r in rows]) for k in ("raw_ber", "missed", "extra")}
                print(f"  {'no noise' if snr is None else f'{snr} dB':>8}: raw bit errors {m['raw_ber']:.1%}, slots missed "
                      f"{m['missed']:.1%}, extra {m['extra']:.1%}; blocks {t['right']}/{t['sent']}, wrong {t['wrong']}, "
                      f"{8 * 4 * t['right'] / secs:.1f} bit/s delivered", flush=True)


if __name__ == "__main__":
    main()
