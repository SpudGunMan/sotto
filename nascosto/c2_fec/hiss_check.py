"""C2 on the hiss over real speech: C3 marks it, C4 filters it and adds noise, C3's reader reads the hiss and C5 Mode H.

  python -m nascosto.c2_fec.hiss_check          (needs scipy and soundfile; about 70 minutes on 4 cores)
  python -m nascosto.c2_fec.hiss_check false    (false alarms only, 15 minutes)
  python -m nascosto.c2_fec.hiss_check c5       (end to end, with C5 reading the hiss, 15 minutes)

First random slots go through once, and every block layout is tried on what was heard, at many places in
the clips: a coded bit only turns the sign of a slot's soft value, so one recording serves them all. Then
real payloads go through from end to end. The hiss reader finds the tuning, carrier phase and filters by
itself, but is told where the slots start and how loud the static is. C5 finds everything for Mode H itself,
and for the hiss too in the "c5" run. Everything is 20 Hz off tune, with crystal filters.
SPDX-License-Identifier: MIT
"""
from __future__ import annotations

import json
import os
import sys

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import numpy as np                                          # noqa: E402

from ..c3_wm_tx import PitchPhaseEmbedder, hiss_reader      # noqa: E402
from ..c3_wm_tx.layout import BITS_V2                       # noqa: E402
from ..c3_wm_tx.lift import TrebleLift                      # noqa: E402
from ..c3_wm_tx.measure import DATA, bits_for, load         # noqa: E402
from ..c4_channel import HfSsbChannel                       # noqa: E402
from ..c5_wm_rx import WmReceiver                           # noqa: E402
from ..contracts import ChannelConfig                       # noqa: E402
from . import HissConfig, HissDecoder, HissFec, conv        # noqa: E402
from .bench import SLOT_S, workers                          # noqa: E402
from .hiss_fec import COLS, HISS_SLOT_BITS                  # noqa: E402

SNRS = (-6, -3, 0, 3)
FADING = ("none", "watterson_good", "watterson_mod")
LAYOUTS = ((4, 64), (4, 96), (4, 128), (8, 96), (8, 128), (8, 192), (8, 256), (16, 256))
USE = {"both": slice(0, COLS), "hiss": slice(0, HISS_SLOT_BITS), "Mode H": slice(HISS_SLOT_BITS, COLS)}


def hear(pcm, snr, fading="none", seed=7):
    """-> (hiss slots, Mode H slots) as received."""
    ch = HfSsbChannel()
    y = ch.apply(pcm, ChannelConfig(snr_db=float(snr), cfo_hz=20.0, filter_preset="ssb_crystal8", fading_profile=fading, seed=seed))
    sigma = np.sqrt(ch.last_info["noise_band_power"] * 8000 / 2400)
    # the hiss reader loses the tuning when told of 50 dB SNR or more, and reads best told of 20 at most
    sigma = max(sigma, 0.18 * np.sqrt(np.mean(np.square(y))))
    return (hiss_reader.slots(*hiss_reader.read(y, sigma, fading=fading != "none"), y, sigma),
            WmReceiver().demodulate(y, bits_per_slot=BITS_V2)[0])


def talk(path):
    return TrebleLift().push(np.tile(load(path), 3))


def rows(h, m):
    """The soft values a receiver would add up, [slots, COLS]."""
    d = HissDecoder(HissConfig(span=32 * (len(h) // 32 + 2)))   # too long to look for a block
    d.push(h, m)
    return d.llr[:len(h)]


def record(args):
    """[slots, COLS] soft values of random marks, turned so that above 0 is right."""
    i, path, snr, fading = args
    x = talk(path)
    n = len(x) // 512
    h, m = hiss_reader.random_slots(n, i), bits_for(n, BITS_V2, i)
    y = PitchPhaseEmbedder().embed(x, m, hiss=h)
    sent = np.array([a.bits + (b.bits if b.n_bits else (0,) * BITS_V2) for a, b in zip(h, m)])
    got = rows(*hear(y, snr, fading, 7 + i))
    return got * (2.0 * sent[:len(got)] - 1)


def _tries(heard, cfg, use, seed=0):
    """What the receiver would find of random blocks, one starting at every 4th slot."""
    fec, d, rng = HissFec(cfg), HissDecoder(cfg), np.random.default_rng(seed)
    at = np.arange(0, len(heard) - cfg.span + 1, 4)
    data, soft = [rng.bytes(cfg.block_bytes) for _ in at], []
    for a, p in zip(at, data):
        d.llr = np.zeros((cfg.span, COLS), np.float32)
        d.llr[:, use] = (heard[a:a + cfg.span] * (2.0 * fec._grid(p, cfg.span) - 1))[:, use]
        soft.append(d._gather(np.array([0]))[0])
    r = [(p == data[j], margin) for j, p, margin, _ in d._decode(np.arange(len(at)), np.array(soft))]
    return len(at), sum(ok and x >= cfg.next_margin for ok, x in r), sum(not ok and x >= cfg.next_margin for ok, x in r)


def layouts(args):
    clips, cfg, use = args
    r = [_tries(x, cfg, USE[use], i) for i, x in enumerate(clips)]
    return float(np.mean([a[1] / a[0] for a in r])), sum(a[2] for a in r)       # clips count alike


def old_code(args):
    """The same with the convolutional code of conv.py, and no CRC to choose with."""
    clips, cfg = args
    k, rng, share = cfg.n_info, np.random.default_rng(0), []
    index = np.arange(cfg.span * COLS) * 199 % (4 * k)
    for x in clips:
        at = np.arange(0, len(x) - cfg.span + 1, 4)
        u = rng.integers(0, 2, (len(at), k)).astype(np.uint8)
        soft = np.stack([np.bincount(index, x[a:a + cfg.span].ravel(), 4 * k) for a in at])
        soft = soft * (2.0 * conv.encode(u).reshape(len(at), -1) - 1)
        share.append((conv.viterbi(soft.reshape(len(at), k, 4)) == u).all(1).mean())
    return float(np.mean(share))


def end_to_end(args):
    i, path, snr, fading = args
    x, fec, c3 = talk(path), HissFec(), PitchPhaseEmbedder()
    n = len(x) // 512
    msg = np.random.default_rng(100 + i).bytes(fec.hiss_capacity_bytes(n))
    y = c3.embed(x, fec.encode_slots(msg, c3.voiced_mask(x)), hiss=fec.encode_hiss(msg, n))
    size, h = fec.cfg.block_bytes, hear(y, snr, fading, 50 + i)
    out = {"slots": n, "sent": len(msg) // size}
    for name, blocks in (("both", fec.decode_hiss(*h, 0)), ("hiss", fec.decode_hiss(h[0], (), 0)), ("Mode H", fec.decode_slots(h[1]))):
        ok = [b for b in blocks if b.crc_ok]
        out[name] = sum(b.payload == msg[size * b.block_idx:size * (b.block_idx + 1)] for b in ok)
        out[name + " wrong"] = len(ok) - out[name]
    h = hear(x, snr, fading, 50 + i)
    out["false"] = sum(b.crc_ok for b in fec.decode_hiss(*h, 0) + fec.decode_slots(h[1]))
    return out


def unmarked(args):
    """Slots of plain speech, or of static, as a receiver would hear them; and how often C2 takes them for a block.
    Turning the soft values at random, as another whitening would, makes each stretch many trials."""
    i, path, snr, tries = args
    x, d, rng = talk(path), HissDecoder(), np.random.default_rng(i)
    got = rows(*hear(x if snr is not None else 1e-4 * x, 0 if snr is None else snr, "none", 7 + i))
    span, n = d.cfg.span, [0, 0, 0]
    for _ in range(tries // 200):
        soft = []
        for a in rng.integers(0, len(got) - span + 1, 200):
            d.llr = got[a:a + span] * rng.choice([-1, 1], (span, COLS)).astype(np.float32)
            soft.append(d._gather(np.array([0]))[0])
        m = np.array([r[2] for r in d._decode(np.arange(200), np.array(soft))])
        n = [n[0] + len(m), n[1] + int(np.sum(m >= d.cfg.margin)), n[2] + int(np.sum(m >= d.cfg.next_margin))]
    return n


def false_alarms(pool, paths, tries=12000):
    print("| Input | Tries | CRC passes | Believed | Believed where a block is due |\n" + "|---" * 5 + "|", flush=True)
    for name, snr in (("Speech, no noise", 100), ("Speech at 3 dB", 3), ("Speech at -3 dB", -3), ("Static", None)):
        r = np.sum(pool.map(unmarked, [(i, p, snr, tries) for i, p in enumerate(paths)], chunksize=1), 0)
        print(f"| {name} | {tries * len(paths):,} | {r[0]} | {r[1]} | {r[2]} |", flush=True)


def through_c5(args):
    """End to end with C5 for everything, told nothing: the recording starts up to 0.3 s into the message."""
    i, path, snr = args
    x, fec, c3 = talk(path), HissFec(), PitchPhaseEmbedder()
    n, size = len(x) // 512, fec.cfg.block_bytes
    msg = np.random.default_rng(200 + i).bytes(fec.hiss_capacity_bytes(n))
    y = c3.embed(x, fec.encode_slots(msg, c3.voiced_mask(x)), hiss=fec.encode_hiss(msg, n))
    cut = int(np.random.default_rng(300 + i).integers(0, 4800))
    y, rx = HfSsbChannel().apply(y, ChannelConfig(snr_db=float(snr), cfo_hz=20.0, filter_preset="ssb_crystal8", seed=70 + i))[cut:], WmReceiver()
    h, m = rx.demodulate_hiss(y), rx.demodulate(y, bits_per_slot=BITS_V2)[0]
    row = rx.last_hiss["pattern_row"]
    out = {"sent": len(msg) // size - (cut > 256)}          # the first is cut short, by half a slot or more
    for name, blocks in (("both", fec.decode_hiss(h, m, row)), ("hiss", fec.decode_hiss(h, (), row)),
                         ("no row", fec.decode_hiss(h, m))):
        ok = [b for b in blocks if b.crc_ok]
        out[name] = sum(b.payload == msg[size * b.block_idx:size * (b.block_idx + 1)] for b in ok)
        out[name + " wrong"] = len(ok) - out[name]
    return out


def c5_table(pool, paths):
    print("| SNR | Blocks sent | Both | Hiss alone | Both, pattern row not told | Wrong |\n" + "|---" * 6 + "|", flush=True)
    for snr in SNRS:
        r = pool.map(through_c5, [(i, p, snr) for i, p in enumerate(paths)], chunksize=1)
        t = {k: sum(x[k] for x in r) for k in r[0]}
        print(f"| {snr} dB | {t['sent']} | {t['both']} | {t['hiss']} | {t['no row']} | "
              f"{t['both wrong']}/{t['hiss wrong']}/{t['no row wrong']} |", flush=True)
        print("   ", r, file=sys.stderr)


def main():
    with open(os.path.join(DATA, "corpus_manifest.json")) as f:
        paths = [c["path"] if os.path.isabs(c["path"]) else os.path.join(DATA, c["path"]) for c in json.load(f)["clips"]]
    with workers() as pool:
        if "false" in sys.argv[1:]:
            return false_alarms(pool, paths)
        if "c5" in sys.argv[1:]:
            return c5_table(pool, paths)
        heard = {}
        for fading in FADING:
            for snr in SNRS:
                heard[fading, snr] = pool.map(record, [(i, p, snr, fading) for i, p in enumerate(paths)], chunksize=1)
        for fading in FADING:
            cfgs = [HissConfig(block_bytes=b, span=s) for b, s in LAYOUTS]
            print(f"\nBlocks received, fading {fading}\n\n| Payload | Block takes | bit/s sent | Read | "
                  + " | ".join(f"{s} dB" for s in SNRS) + " |\n" + "|---" * (4 + len(SNRS)) + "|", flush=True)
            jobs = [(c, use) for c in cfgs for use in USE if use != "Mode H" or fading == "none"]
            r = pool.map(layouts, [(heard[fading, s], c, use) for c, use in jobs for s in SNRS], chunksize=1)
            for j, (c, use) in enumerate(jobs):
                sent = 8 * c.block_bytes / c.span / SLOT_S
                print(f"| {c.block_bytes} bytes | {c.span * SLOT_S:.1f} s | {sent:.1f} | {use} | "
                      + " | ".join(f"{a:.0%}" + (f" ({w} wrong)" if w else "") for a, w in r[4 * j:4 * j + 4]) + " |", flush=True)
        c = HissConfig()
        r = pool.map(old_code, [(heard["none", s], c) for s in SNRS])
        print("\nconv.py's code at the default layout, both:", " | ".join(f"{a:.0%}" for a in r))
        print("\nEnd to end, default layout\n\n| Fading | SNR | Blocks sent | Both | Hiss alone | Mode H alone | Wrong | Payload bit/s, both "
              "| False blocks, unmarked |\n" + "|---" * 9 + "|", flush=True)
        for fading in FADING:
            for snr in SNRS + ((10, 100) if fading == "none" else ()):
                r = pool.map(end_to_end, [(i, p, snr, fading) for i, p in enumerate(paths)], chunksize=1)
                t = {k: sum(x[k] for x in r) for k in r[0]}
                wrong = "/".join(str(t[k + " wrong"]) for k in ("both", "hiss", "Mode H"))
                print(f"| {fading} | {snr} dB | {t['sent']} | {t['both']} | {t['hiss']} | {t['Mode H']} | {wrong} "
                      f"| {8 * c.block_bytes * t['both'] / (t['slots'] * SLOT_S):.1f} | {t['false']} |", flush=True)


if __name__ == "__main__":
    main()
