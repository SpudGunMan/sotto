"""Render side-by-side original vs. marked SSB speech examples for listening tests.

Compares:
  1. original             - clean 300-2700 Hz SSB-filtered voice
  2. layout1              - merged C3 Layout v1 (odd harmonics 500-2600 Hz, 4 bits/slot)
  3. idea3b_all           - RACE Idea 3b (every harmonic 300-2700 Hz, 2 bits/harmonic)
  4. dqpsk_split          - 300-750 Hz unmodulated pilots + 750-2700 Hz pi/4-DQPSK (time-differential)
  5. original_preemph     - +6 dB/oct DX pre-emphasis (500-2500 Hz), unmarked reference
  6. preemph_dqpsk_split  - +6 dB/oct DX pre-emphasis + dqpsk_split

Usage:
    python3 -m nascosto.c3_wm_tx.race.render_examples --out-dir DIR [--html PAGE.html]
SPDX-License-Identifier: MIT
"""
from __future__ import annotations

import argparse
import base64
import io
import os
import wave

import numpy as np
from scipy import signal

from ..embedder import KMAX, SLOT
from ..measure import DATA, load, papr_db
from .race import Clip, coherent, ssb, triplets

CLIPS = (
    ("male_251", "../../docs/samples/v38/librispeech_251_m__original16.flac"),
    ("female_3536", "../../docs/samples/v38/librispeech_3536_f__original16.flac"),
)


def dx_preemph(x: np.ndarray, sr: int = 16000) -> np.ndarray:
    """Gentle +6 dB/oct HF DX speech pre-emphasis shelf (500..2500 Hz), RMS-matched."""
    # 1st-order high-shelf / pre-emphasis zero at ~550 Hz, pole at ~2600 Hz
    b, a = signal.bilinear([1.0 / (2 * np.pi * 550.0), 1.0], [1.0 / (2 * np.pi * 2600.0), 1.0], fs=sr)
    y = signal.lfilter(b, a, x)
    # Match RMS inside 300-2700 Hz to original
    y *= np.sqrt(np.mean(ssb(x) ** 2) / (np.mean(ssb(y) ** 2) + 1e-12))
    return y.astype(np.float64)


def dqpsk_split(c: Clip, rng: np.random.Generator, split_hz: float = 750.0, hi_hz: float = 2700.0):
    """Unmodulated pilots below split_hz; pi/4-DQPSK (time-differential, max +/-135 deg/slot) above."""
    target = np.full((KMAX + 1, c.n), np.nan)
    now = np.angle(c.mid(c.z))
    steps = np.array([-3 * np.pi / 4, -np.pi / 4, np.pi / 4, 3 * np.pi / 4])
    prev = np.full(KMAX + 1, np.nan)
    for j in range(c.n):
        if not c.f0[j]:
            prev[:] = np.nan
            continue
        ks = c.ks(j, split_hz, hi_hz)
        for k in ks:
            if np.isnan(prev[k]):
                # First slot of a voiced run anchors cleanly to the speaker's natural phase!
                target[k, j] = now[k, j]
            else:
                sym = int(rng.integers(0, 4))
                target[k, j] = prev[k] + steps[sym]
            prev[k] = target[k, j]
    return c.turn(target)


def to_wav_bytes(x: np.ndarray, sr: int = 16000) -> bytes:
    peak = max(float(np.max(np.abs(x))), 1e-6)
    pcm = np.clip(x / max(peak, 1.0) * 28000.0, -32767, 32767).astype("<i2")
    buf = io.BytesIO()
    with wave.open(buf, "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(sr)
        wf.writeframes(pcm.tobytes())
    return buf.getvalue()


def render_all(out_dir: str, html_path: str | None = None, max_sec: float = 6.0) -> list[dict]:
    os.makedirs(out_dir, exist_ok=True)
    rows = []
    for cid, rel in CLIPS:
        path = os.path.normpath(os.path.join(DATA, rel))
        x = load(path)[:int(max_sec * 16000)]
        c = Clip(x)
        y_orig = ssb(x)
        y_l1, _ = triplets(c, np.random.default_rng(1))
        y_l1 = ssb(y_l1)
        y_3b, _ = coherent(c, np.random.default_rng(1), m=4)
        y_3b = ssb(y_3b)
        y_dq = ssb(dqpsk_split(c, np.random.default_rng(1)))

        xp = dx_preemph(x)
        cp = Clip(xp)
        y_orig_p = ssb(xp)
        y_dq_p = ssb(dqpsk_split(cp, np.random.default_rng(1), split_hz=750.0))
        y_dq_p600 = ssb(dqpsk_split(cp, np.random.default_rng(1), split_hz=600.0))

        variants = [
            ("original", "Original SSB (300-2700 Hz)", y_orig),
            ("layout1", "Layout v1 (odd 500-2600 Hz, 4 b/slot)", y_l1),
            ("idea3b_all", "Idea 3b (all 300-2700 Hz, QPSK)", y_3b),
            ("dqpsk_split", "pi/4-DQPSK Split (pilots <750 Hz, DQPSK 750-2700 Hz)", y_dq),
            ("original_preemph", "Original + DX Pre-emph (+6 dB/oct)", y_orig_p),
            ("preemph_dqpsk_split", "DX Pre-emph + pi/4-DQPSK Split (750-2700 Hz)", y_dq_p),
            ("preemph_dqpsk_split_600", "DX Pre-emph + pi/4-DQPSK Split (600-2700 Hz)", y_dq_p600),
        ]
        # Normalize all variants of this clip to the same RMS for fair A/B listening
        ref_rms = float(np.sqrt(np.mean(y_orig ** 2)) + 1e-12)
        items = []
        for key, label, y in variants:
            y_n = y * (ref_rms / (float(np.sqrt(np.mean(y ** 2))) + 1e-12))
            y_n = np.clip(y_n, -0.98, 0.98)
            wb = to_wav_bytes(y_n)
            fname = f"{cid}__{key}.wav"
            with open(os.path.join(out_dir, fname), "wb") as f:
                f.write(wb)
            items.append({
                "key": key,
                "label": label,
                "file": fname,
                "papr_db": round(float(papr_db(y_n)), 2),
                "b64": base64.b64encode(wb).decode("ascii"),
            })
        rows.append({"clip": cid, "items": items})

    if html_path:
        cards = []
        for row in rows:
            trs = []
            for it in row["items"]:
                trs.append(
                    f"<tr><td><strong>{it['label']}</strong><br><span class='meta'>PAPR {it['papr_db']:.2f} dB</span></td>"
                    f"<td><audio controls preload='none' src='data:audio/wav;base64,{it['b64']}'></audio></td></tr>"
                )
            cards.append(f"<section class='card'><h2>{row['clip']}</h2><table>{''.join(trs)}</table></section>")
        html = f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><title>Nascosto — Original vs. Marked SSB Speech</title>
<style>
  body {{ font-family: system-ui, -apple-system, sans-serif; max-width: 860px; margin: 24px auto; padding: 0 16px; background: #0f1419; color: #e6edf3; }}
  h1 {{ font-size: 1.4rem; margin-bottom: 4px; }}
  p.sub {{ color: #8b949e; margin-top: 0; font-size: 0.92rem; }}
  .card {{ background: #161b22; border: 1px solid #30363d; border-radius: 10px; padding: 14px 18px; margin: 16px 0; }}
  h2 {{ margin: 0 0 10px; font-size: 1.05rem; color: #79c0ff; }}
  table {{ width: 100%; border-collapse: collapse; }}
  td {{ padding: 8px 6px; border-top: 1px solid #21262d; vertical-align: middle; }}
  .meta {{ color: #8b949e; font-size: 0.8rem; }}
  audio {{ width: 320px; height: 34px; }}
</style></head><body>
<h1>Nascosto: Original vs. Marked SSB Speech (Clean 300–2700 Hz)</h1>
<p class="sub">All clips are RMS-matched for fair A/B listening. Compare Layout v1, Idea 3b (every harmonic QPSK), and &pi;/4-DQPSK Split (unmodulated pilots below 750 Hz, time-differential above 750 Hz) with and without +6 dB/oct DX pre-emphasis.</p>
{''.join(cards)}
</body></html>"""
        with open(html_path, "w") as f:
            f.write(html)
    return rows


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out-dir", required=True)
    ap.add_argument("--html", default=None)
    ap.add_argument("--max-sec", type=float, default=6.0)
    args = ap.parse_args()
    rows = render_all(args.out_dir, args.html, args.max_sec)
    for r in rows:
        print(r["clip"], [(i["key"], i["papr_db"]) for i in r["items"]])


if __name__ == "__main__":
    main()
