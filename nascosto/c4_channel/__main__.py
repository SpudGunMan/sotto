"""Run the C4 channel over an audio file. SPDX-License-Identifier: MIT

    python -m nascosto.c4_channel IN OUT [--snr DB] [--cfo HZ] [--filter PRESET]
        [--fading PROFILE] [--agc-clip DB] [--seed N] [--rx-filter-only] [--snr-ref mean|active]

IN is any file soundfile reads (16 kHz expected; other rates are resampled to 16 kHz). OUT is
written as 16-bit audio at 16 kHz; the format follows OUT's extension (.wav, .flac).
"""
from __future__ import annotations

import argparse
import json
import sys

import numpy as np

from nascosto.contracts import SAMPLE_RATE_HZ, ChannelConfig

from . import FADING_PROFILES, FILTER_PRESETS, HfSsbChannel


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="python -m nascosto.c4_channel", description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("inp")
    ap.add_argument("out")
    ap.add_argument("--snr", type=float, default=100.0, help="dB in 2.4 kHz (100 = clean)")
    ap.add_argument("--cfo", type=float, default=0.0, help="SSB tuning error in Hz")
    ap.add_argument("--filter", default="ssb_crystal8", choices=FILTER_PRESETS)
    ap.add_argument("--fading", default="none", choices=FADING_PROFILES)
    ap.add_argument("--agc-clip", type=float, default=None, help="AGC soft-clip headroom, dB")
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--rx-filter-only", action="store_true")
    ap.add_argument("--snr-ref", default="mean", choices=("mean", "active"))
    a = ap.parse_args(argv)

    import soundfile as sf
    x, sr = sf.read(a.inp, dtype="float64", always_2d=True)
    x = x.mean(axis=1)
    if sr != SAMPLE_RATE_HZ:
        from math import gcd

        from scipy.signal import resample_poly
        g = gcd(sr, SAMPLE_RATE_HZ)
        x = resample_poly(x, SAMPLE_RATE_HZ // g, sr // g)
    cfg = ChannelConfig(snr_db=a.snr, cfo_hz=a.cfo, filter_preset=a.filter,
                        fading_profile=a.fading, agc_clip_db=a.agc_clip, seed=a.seed)
    ch = HfSsbChannel(filter_stages=("rx",) if a.rx_filter_only else ("tx", "rx"),
                      snr_ref=a.snr_ref)
    y = ch.apply(x, cfg, SAMPLE_RATE_HZ)
    peak = float(np.max(np.abs(y))) if len(y) else 0.0
    if peak > 1.0:
        y = y / peak
        print(f"note: output peaked at {peak:.2f}, scaled to full scale", file=sys.stderr)
    sf.write(a.out, y, SAMPLE_RATE_HZ, subtype="PCM_16")
    info = {k: v for k, v in ch.last_info.items() if k != "config"}
    print(json.dumps(info, default=float, indent=1, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
