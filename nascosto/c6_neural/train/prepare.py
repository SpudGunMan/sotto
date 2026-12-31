"""LibriTTS-R speech, sent through our own radio channel, as training examples.

    python -m nascosto.c6_neural.train.prepare VOCOS OUT PER_FILE COPIES SPEECH.parquet...

VOCOS: the folder with charactr/vocos-mel-24khz (mel_filters.npy is made by export.py --filters). PER_FILE utterances of each
parquet file of mythicinfinity/libritts_r go to one pickle in OUT, each with its clean mel spectrum, its phonemes as a receiver
would spell them, with the times PocketSphinx gives, and COPIES received versions: random noise, fading, filters, levelling,
hiss. The talkers of the test clips are left out. Needs pyarrow, soundfile and pocketsphinx. SPDX-License-Identifier: MIT
"""
from __future__ import annotations

from concurrent.futures import ProcessPoolExecutor
import io
import multiprocessing
import os
import pickle
import sys

import numpy as np
from scipy.signal import lfilter, resample_poly

from nascosto.c1_phoneme import oracle
from nascosto.c3_wm_tx.hiss import Hiss
from nascosto.c3_wm_tx.lift import TrebleLift
from nascosto.c4_channel import HfSsbChannel
from nascosto.contracts import HISS_SLOT_BITS, ChannelConfig, HissSlotTx
from nascosto.pipeline.link import PipelineConfig

TEST_TALKERS = {
    "198",
    "251",
    "652",
    "777",
    "2428",
    "3081",
    "3536",
    "6313",
}
FADINGS = {
    "none": 0.45,
    "watterson_good": 0.40,
    "watterson_mod": 0.15,
}
FILTERS = (
    "ssb_dsp",
    "ssb_crystal8",
)
WINDOW = 0.5 - 0.5 * np.cos(2 * np.pi * np.arange(1024) / 1024)


def clean_mel(x: np.ndarray, filters: np.ndarray) -> np.ndarray:
    """What Vocos wants to hear: [100, 1 + N // 256] at 24 kHz."""
    f = np.lib.stride_tricks.sliding_window_view(np.pad(x, 512, mode="reflect"), 1024)[::256] * WINDOW
    return np.log(np.maximum(filters @ np.abs(np.fft.rfft(f, axis=1)).T, 1e-7))


def levelled(x: np.ndarray, rng) -> np.ndarray:
    """A compressor and a clipper with settings from anywhere: the sender may level the voice before marking it."""
    hold = np.exp(-1 / (16 * rng.uniform(40, 300)))
    p = np.maximum(lfilter([1 - np.exp(-1 / 80)], [1, -np.exp(-1 / 80)], x * x), 0)
    p = np.sqrt((lfilter([1 - hold], [1, -hold], p) + p) / 2) + 1e-6
    mean = np.sqrt((x * x).mean())
    y = x * np.minimum((p / (mean * 10 ** (rng.uniform(-20, 0) / 20))) ** (1 / rng.uniform(1.5, 6) - 1), 1)
    y *= mean / np.sqrt((y * y).mean() + 1e-12)
    top = np.abs(y).max() * rng.uniform(0.4, 1.0)
    return np.clip(y, -top, top)


def received(x: np.ndarray, rng) -> np.ndarray:
    v = TrebleLift().push(x)
    if rng.random() < 0.6:
        v = levelled(v, rng)
    if rng.random() < 0.85:
        h = Hiss(lambda s: HissSlotTx(s, tuple(rng.integers(0, 2, HISS_SLOT_BITS).tolist())))
        h.push(np.concatenate([v, np.zeros(Hiss.LEAD + 16)]))
        v = v + h.add(np.zeros(len(v)))
    y = HfSsbChannel().apply(v, ChannelConfig(
        snr_db=float(rng.uniform(-6, 9)),
        cfo_hz=float(rng.normal(0, 1)),             # what C5 leaves of the tuning error
        filter_preset=str(rng.choice(FILTERS)),
        fading_profile=str(rng.choice(list(FADINGS), p=list(FADINGS.values()))),
        seed=int(rng.integers(1 << 31)),
    ))
    y = resample_poly(y, 3, 4)
    return (y / (np.abs(y).max() + 1e-9) * 32000).astype(np.int16)


def _file(job) -> str:
    seed, path, out, per_file, copies, filters = job
    import pyarrow.parquet as pq
    import soundfile as sf
    codec, aligner, rng = PipelineConfig().codec(), oracle.OracleAligner(), np.random.default_rng(seed)
    f, made, refused = pq.ParquetFile(path), [], 0
    for g in range(f.num_row_groups):
        rows, got = f.read_row_group(g), 0
        for i in rng.permutation(rows.num_rows):
            if got >= max(1, per_file // f.num_row_groups):
                break
            r = rows.slice(int(i), 1).to_pylist()[0]
            x, sr = sf.read(io.BytesIO(r["audio"]["bytes"]))
            if r["speaker_id"] in TEST_TALKERS or sr != 24000 or not 2 < len(x) / sr < 13:
                continue
            x16 = resample_poly(x, 2, 3)
            try:
                ids = [e.ph_id for e in codec.unpack(codec.pack_text(r["text_normalized"]))]
                events = aligner.align_tokens(x16, ids)
            except (RuntimeError, ValueError):          # text and speech don't fit
                refused += 1
                continue
            made.append({
                "talker": r["speaker_id"],
                "mel": clean_mel(x, filters).astype(np.float16),
                "events": np.array([(e.ph_id, e.start_ms, e.dur_ms) for e in events], np.int32),
                "received": [received(x16, rng) for _ in range(copies)],
            })
            got += 1
    name = os.path.join(out, os.path.basename(path).replace(".parquet", ".pkl"))
    with open(name, "wb") as h:
        pickle.dump(made, h)
    hours = sum(u["mel"].shape[1] for u in made) * 256 / 24000 / 3600
    return f"{name}: {len(made)} utterances, {hours:.2f} h, {refused} refused"


def main(argv: list[str]) -> None:
    vocos, out, per_file, copies, *paths = argv
    os.makedirs(out, exist_ok=True)
    filters = np.load(os.path.join(vocos, "mel_filters.npy"))
    jobs = [(k, p, out, int(per_file), int(copies), filters) for k, p in enumerate(paths)]
    with ProcessPoolExecutor(os.cpu_count(), multiprocessing.get_context("spawn")) as pool:
        for line in pool.map(_file, jobs):
            print(line, flush=True)


if __name__ == "__main__":
    main(sys.argv[1:])
