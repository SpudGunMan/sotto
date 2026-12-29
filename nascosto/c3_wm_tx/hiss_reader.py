"""Reads the hiss back (HISS.md): whole clips, for tests and measurements, and a guide for C5.

It gets the audio, where the slots start and how loud the static is. Tuning, carrier phase and the filters'
phase bend it finds by itself, from the known cells. It needs no pitch and no voicing.

    python -m nascosto.c3_wm_tx.hiss_reader [CFO [FADING]]     bits left over C4's channel, on top of Mode H
SPDX-License-Identifier: MIT
"""
from __future__ import annotations

import numpy as np

from nascosto.contracts import HISS_LLR_PER_NAT, HissSlotRx, HissSlotTx

from . import hiss
from .hiss import KNOWN, N_TONES, PERIOD, SLOT, SR, START, SYMBOL, TONES, TURNS, WINDOW

F = TONES * SR / SLOT
X = (F - 1500) / 1200
ENERGY = float(np.sum(WINDOW ** 2))


def analytic(x: np.ndarray) -> np.ndarray:
    n = len(x)
    s = np.fft.fft(x)
    s[1:n // 2] *= 2
    s[n // 2 + 1:] = 0
    return np.fft.ifft(s)


def cells(a: np.ndarray, df: float, n: int) -> np.ndarray:
    """[slot, tone] correlations of the analytic audio with every symbol, df Hz of tuning error taken off."""
    a = a * np.exp(-2j * np.pi * df * np.arange(len(a)) / SR) if df else a
    a = np.concatenate([a, np.zeros(max(0, (n + 1) * SLOT + SYMBOL - len(a)), complex)])
    v = np.lib.stride_tricks.sliding_window_view(a, SYMBOL)
    out = np.empty((n, N_TONES), complex)
    for i, (b, s) in enumerate(zip(TONES, START)):
        ref = WINDOW * np.exp(-2j * np.pi * (b * (s + np.arange(SYMBOL)) % SLOT) / SLOT)
        out[:, i] = v[s:s + n * SLOT:SLOT] @ ref
    return out


def expected_gain(y: np.ndarray, sigma: float, n: int) -> np.ndarray:
    """[slot, tone] how strong the hiss probably is: the sender's rule on the level of what came in, less the
    static. A guess only; it weighs the soft values."""
    band = hiss.Loudness.BAND
    p = np.convolve(np.convolve(y, band, "same") ** 2, np.ones(1024) / 1024, "same")[SLOT // 2::SLOT][:n]
    static = 0.3 * sigma ** 2
    p = p - static
    mean = max(float(p.mean()), 0.02 * sigma ** 2) + 1e-20
    db = 10 * np.log10(np.maximum(p / mean, 1e-3))
    top = np.max([np.concatenate([np.full(max(k, 0), -30.0), db, np.full(max(-k, 0), -30.0)])[max(-k, 0):][:n]
                  for k in range(-2, 3)], 0)
    floor = max(hiss.PAUSE_AT, 10 * np.log10(0.25 * static / mean + 1e-9))      # pauses this deep are out of sight
    quiet = np.clip((floor + 4 - top) / 6, 0, 1) * 10 ** (-hiss.PAUSE_DB / 20)
    return np.sqrt(mean) * (hiss.speech_gain(db)[:, None] * hiss.UNDER_SPEECH + quiet[:, None])


def bend(tau: float, delay: float) -> np.ndarray:
    """What undoes a delay, and a filter whose delay grows as the square of the distance from 1500 Hz."""
    return np.exp(2j * np.pi * (tau * 1200 * X ** 3 / 3 + delay * (F - 1500)))


def read(pcm: np.ndarray, sigma: float, first: int = 0, fading: bool = False) -> tuple[np.ndarray, float]:
    """(log-likelihood ratios in nats [slot, 120], tuning error in Hz). Positive favours 1. pcm starts with slot number `first`.
    sigma is the static's rms over the whole 8 kHz, as white noise. fading: let the phase differ along the band."""
    y = np.asarray(pcm, float)
    n = len(y) // SLOT - 1
    p = (first + np.arange(n)) % PERIOD
    pn, known = (1j ** TURNS)[p], KNOWN[p]
    a = analytic(y)
    s2 = 4 * sigma ** 2 * ENERGY + 1e-20
    g = expected_gain(y, sigma, n)

    def look(df: float) -> tuple[np.ndarray, np.ndarray]:
        c = cells(a, df, n)
        e = np.abs(c) ** 2
        c = c * np.conj(pn) * g / (s2 + e ** 2 / (e + 3 * s2))      # loud cells are voice, not hiss
        return c, np.where(known, c, 0)

    # tuning: the known cells of the whole band, in step over 2.6 s, for a few usual filters
    usual = np.stack([bend(t, d) for t in (0, 1.5e-3, 3e-3, 4.5e-3) for d in (-0.6e-3, 0, 0.6e-3)], 1)
    span = min(81, n)
    fr = np.fft.fftfreq(1024, SLOT / SR)
    near = np.abs(fr) <= 2.6
    best = (-1.0, 0.0)
    for d in np.arange(-100, 101, 5.0):
        u = look(d)[1] @ usual
        q = sum(np.abs(np.fft.fft(u[t:t + span], 1024, axis=0)[near]) ** 2 for t in range(0, n - span + 1, 20))
        k = np.unravel_index(q.argmax(), q.shape)
        best = max(best, (float(q[k]), float(d + fr[near][k[0]])))
    df = best[1]
    c, x = look(df)
    raw = np.abs(cells(a, df, n)) ** 2

    # the filters: one delay and one bend for the clip; then the carrier phase as it moves
    win = 41 if fading else 61
    k = np.hanning(win + 2)[1:-1]
    h = max((bend(t, d) for t in np.arange(-1, 6.1, 0.5) * 1e-3 for d in np.arange(-1.5, 1.51, 0.25) * 1e-3),
            key=lambda h: np.sum(np.abs(np.convolve(x @ h, k, "same")[::win // 4]) ** 2))
    x = x * h
    if fading:
        w = np.hanning(27)[1:-1]
        u = np.stack([np.convolve(v, k, "same") for v in x.T], 1)
        u = np.stack([np.convolve(v, w, "same") for v in u])
    else:
        u = np.convolve(x.sum(1), k, "same")[:, None]
    c = c * h * np.conj(u / (np.abs(u) + 1e-20))
    # to nats, as if the expected loudness were right; then by how far the known cells bear that out
    amp = g * ENERGY * np.sqrt(2 / N_TONES)
    noise = s2 + raw ** 2 / (raw + 3 * s2)
    trust = np.sum(c.real[known]) / (np.sum((amp * g / noise)[known]) + 1e-20)
    c = c * 2 ** 1.5 * ENERGY * np.sqrt(2 / N_TONES) * np.clip(trust, 0.02, 1.5)
    c = c[~known].reshape(n, -1)
    return np.stack([c.real, c.imag], -1).reshape(n, hiss.BITS), df


def slots(llr: np.ndarray, df: float, pcm: np.ndarray, sigma: float, first: int = 0) -> list[HissSlotRx]:
    """What read() gave, as the contract has it."""
    q = np.clip(np.round(llr * HISS_LLR_PER_NAT), -127, 127).astype(int)
    p = np.convolve(np.asarray(pcm, float), hiss.Loudness.BAND, "same")[:len(q) * SLOT].reshape(-1, SLOT)
    static = 0.3 * sigma ** 2 + 1e-20
    snr = 10 * np.log10(np.maximum(np.mean(p ** 2, 1) / static - 1, 1e-3))
    return [HissSlotRx(first + j, tuple(v), float(df), float(s)) for j, (v, s) in enumerate(zip(q.tolist(), snr))]


def random_slots(n: int, seed: int = 1) -> list[HissSlotTx]:
    b = np.random.default_rng(seed).integers(0, 2, (n, hiss.BITS))
    return [HissSlotTx(j, tuple(v)) for j, v in enumerate(b.tolist())]


def information(s: np.ndarray, d: np.ndarray, bins: int = 64) -> float:
    """Bits a perfect code could carry over these soft values, judged by how often each strength is right."""
    total = 0.0
    for q in np.array_split(np.argsort(np.abs(s)), bins):
        p = np.clip(np.mean((s[q] > 0) != (d[q] > 0)), 1e-4, 1 - 1e-4)
        total += len(q) * (1 + p * np.log2(p) + (1 - p) * np.log2(1 - p)) - 1 / (2 * np.log(2))
    return max(total, 0.0)


def at_its_word(q: np.ndarray, d: np.ndarray) -> float:
    """The same for a code that believes the contract's LLRs. Close to information() when they are honest."""
    return float(np.sum(1 - np.logaddexp(0, -q / HISS_LLR_PER_NAT * (2 * d - 1)) / np.log(2)))


SNRS = (-6, -3, 0, 3)


def _job(a: tuple) -> tuple[dict, float]:
    from nascosto.c4_channel import HfSsbChannel
    from nascosto.contracts import ChannelConfig

    from .embedder import PitchPhaseEmbedder
    from .layout import BITS_V2
    from .lift import TrebleLift
    from .measure import bits_for, load
    path, i, cfo, fading = a
    x = TrebleLift().push(load(path))
    n = len(x) // SLOT
    tx = random_slots(n)
    bits = np.array([s.bits for s in tx])
    y = PitchPhaseEmbedder().embed(x, bits_for(n, BITS_V2, 1), hiss=tx)
    out = {}
    for snr in SNRS:
        ch = HfSsbChannel()
        r = ch.apply(y, ChannelConfig(snr_db=float(snr), cfo_hz=cfo, filter_preset="ssb_crystal8",
                                      fading_profile=fading, seed=7 + i))
        sigma = np.sqrt(ch.last_info["noise_band_power"] * 8000 / 2400)
        rx = slots(*read(r, sigma, fading=fading != "none"), r, sigma)
        out[snr] = np.array([s.llr for s in rx]).ravel(), bits[:len(rx)].ravel(), abs(rx[0].df_hz - cfo)
    return out, len(x) / SR


def main() -> None:
    from concurrent.futures import ProcessPoolExecutor
    import json
    import os
    import sys

    from .measure import DATA
    cfo, fading = float((sys.argv[1:] or ["20"])[0]), (sys.argv[2:] or ["none"])[0]
    with open(os.path.join(DATA, "corpus_manifest.json")) as f:
        paths = [os.path.join(DATA, c["path"]) for c in json.load(f)["clips"]]
    with ProcessPoolExecutor() as pool:
        r = list(pool.map(_job, [(p, i, cfo, fading) for i, p in enumerate(paths)]))
    sec = sum(t for _, t in r)
    print(f"The hiss on top of Mode H, {cfo:g} Hz off tune, crystal filters, fading {fading}\n")
    print("| SNR in 2.4 kHz | Most a perfect code could carry | Taking the LLRs at their word | Worst tuning miss |\n|---|---|---|---|")
    for snr in SNRS:
        s, d = (np.concatenate([q[snr][k] for q, _ in r]) for k in (0, 1))
        print(f"| {snr} dB | {information(s, d) / sec:.0f} bit/s | "
              f"{at_its_word(s, d) / sec:.0f} bit/s | {max(q[snr][2] for q, _ in r):.1f} Hz |")


if __name__ == "__main__":
    main()
