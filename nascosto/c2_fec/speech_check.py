"""C2 over real speech: C3 marks it, C4 filters it and adds noise, and C3's loopback reader reads it.

  python -m nascosto.c2_fec.speech_check          (needs scipy and soundfile)

Each corpus clip is repeated three times and carries random bytes. The reader finds the pitch by
itself but is told where the slots start and that tuning is exact, so it stands in for C5 at its
best. The filter is C4's flat 300-2700 Hz one, and SNR is C4's (2.4 kHz, over the whole clip).
SPDX-License-Identifier: MIT
"""
from __future__ import annotations

import json
import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import numpy as np                                          # noqa: E402
import soundfile as sf                                      # noqa: E402

from ..c3_wm_tx import PitchPhaseEmbedder                   # noqa: E402
from ..c3_wm_tx.loopback import read                        # noqa: E402
from ..c4_channel import HfSsbChannel                       # noqa: E402
from ..contracts import ChannelConfig, WmSlotRx             # noqa: E402
from . import FecConfig, SlotFec                            # noqa: E402
from .bench import RATES, SLOT_S, workers                   # noqa: E402

DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data")
SNRS = (100.0, 20.0, 10.0, 6.0)         # dB, 100 = no noise


def hear(pcm, snr):
    y = HfSsbChannel().apply(pcm, ChannelConfig(snr_db=snr, filter_preset="ssb_dsp", seed=1))
    soft = read(y, 4, raw=True)                             # weighted by how strong the harmonics are
    level = np.median(np.abs(np.concatenate(soft)))
    out = []
    for j, s in enumerate(soft):
        q = np.clip(np.round(40 * s / level), -127, 127).astype(int)
        q[(q == 0) & (s != 0)] = 1
        out.append(WmSlotRx(j, 200, 4, tuple(q.tolist()), 140.0, 0.0, 0.0) if len(q) else
                   WmSlotRx(j, 0, 0, (), 0.0, 0.0, 0.0))
    return out


def check(args):
    path, rate, snr = args
    x, fs = sf.read(os.path.join(DATA, path))
    x, fec, c3 = np.tile(x, 3), SlotFec(FecConfig(rate=rate)), PitchPhaseEmbedder()
    mask = c3.voiced_mask(x)
    msg = np.random.default_rng(3).bytes(fec.capacity_bytes(mask))
    tx = fec.encode_slots(msg, mask)
    rx = hear(c3.embed(x, tx), snr)
    size, n = fec.cfg.block_bytes, dict.fromkeys(("bits", "bad", "marked", "missed", "extra", "slots"), 0)
    for t, r in zip(tx, rx):
        n["slots"] += 1
        n["marked"] += t.n_bits > 0
        n["missed"] += t.n_bits > 0 and r.n_bits == 0
        n["extra"] += t.n_bits == 0 and r.n_bits > 0
        if t.n_bits and r.n_bits:
            n["bits"] += sum(v != 0 for v in r.llr)
            n["bad"] += sum(v != 0 and (v > 0) != b for v, b in zip(r.llr, t.bits))
    ok = [b for b in fec.decode_slots(rx) if b.crc_ok]
    n["sent"] = len(msg) // size
    n["right"] = sum(b.payload == msg[size * b.block_idx:size * (b.block_idx + 1)] for b in ok)
    # accepted but not right: sent, though given another block's index, or never sent at all
    n["misplaced"] = sum(b.payload in {msg[i:i + size] for i in range(0, len(msg), size)} for b in ok) - n["right"]
    n["wrong"] = len(ok) - n["right"] - n["misplaced"]
    n["false"] = sum(b.crc_ok for b in fec.decode_slots(hear(x, snr)))
    return n


def main():
    with open(os.path.join(DATA, "corpus_manifest.json")) as f:
        paths = [c["path"] for c in json.load(f)["clips"]]
    print("| Rate | SNR | Raw bit errors | Marked slots missed | Slots heard but not marked | Blocks received | Misplaced "
          "| Wrong | Payload bit/s | False blocks, unmarked |\n" + 10 * "|---" + "|", flush=True)
    with workers() as pool:
        for name in ("1/2", "1/3", "1/4"):
            for snr in SNRS:
                r = pool.map(check, [(p, RATES[name], snr) for p in paths], chunksize=1)
                t = {k: sum(x[k] for x in r) for k in r[0]}
                print(f"| {name} | {'none' if snr == 100 else f'{snr:.0f} dB'} | {t['bad'] / t['bits']:.1%} "
                      f"| {t['missed'] / t['marked']:.0%} | {t['extra'] / t['slots']:.0%} of all | {t['right']} of {t['sent']} "
                      f"| {t['misplaced']} | {t['wrong']} | {32 * t['right'] / (t['slots'] * SLOT_S):.1f} | {t['false']} |", flush=True)


if __name__ == "__main__":
    main()
