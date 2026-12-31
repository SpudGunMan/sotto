"""C7 benchmark runner: corpus x channel sweep -> deterministic JSON report. SPDX-License-Identifier: MIT

The runner drives whatever components exist through the frozen protocols. Any of C1, C2, C3, C5
and C6 may be missing: without an embedder the transmitter sends plain speech, without a receiver
there is no boosted output, and the report says which gates had no data. The C4 channel is
always there.

Transmit (once per clip):
    events  = C1.extract(ref)            or oracle_events(clip_id, ref, sr)
    payload = C1.pack(events)            or seeded random bytes at PAYLOAD_BPS
    slots   = C2.encode_slots(payload, voiced_mask(ref), bits_per_slot)
    marked  = C3.embed(ref, slots)
    The blocks C2 sent are found by decoding the transmit slots with perfect LLRs.

Per channel point (same seed for every signal, so raw and boosted see the same noise):
    raw     = C4(ref)                    raw analog SSB, the baseline
    legacy  = C4(marked)                 what a legacy receiver hears of the marked signal
    rx_slots, cues = C5.demodulate(legacy)
    blocks  = C2.decode_slots(rx_slots)
    events' = C1.unpack(good payloads)   (or the transmit events when phonemes="oracle")
    boosted = C6.reconstruct(events', cues, legacy, block_ok_mask)
    The unmarked raw signal also goes through C5 + C2 to count false CRC accepts (FAR).

The report holds no timestamps or host details, floats are rounded, and keys are sorted, so the
same inputs give the same bytes.
"""
from __future__ import annotations

import json
import os
import zlib
from dataclasses import asdict, dataclass, field
from typing import Any, Callable, Sequence

import numpy as np

from nascosto.c4_channel import HfSsbChannel
from nascosto.contracts import (
    CONTRACT_VERSION,
    SAMPLE_RATE_HZ,
    WM_SLOT_SAMPLES_16K,
    ChannelConfig,
    ChannelSim,
    FecTransport,
    HybridSynth,
    PhaseDemodulator,
    PhaseEmbedder,
    PhonemeEvent,
    PhonemeFrontend,
    WmSlotRx,
)

from . import metrics as M
from .evaluator import SpeechQualityEvaluator
from .gates import check_gates

REPORT_FORMAT = 1
PAYLOAD_BPS = 48
NASCOSTO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
MANIFEST = os.path.join(NASCOSTO_ROOT, "data", "corpus_manifest.json")
TRANSCRIPTS = os.path.join(NASCOSTO_ROOT, "data", "transcripts.json")
SYNTH_MANIFEST = os.path.join(NASCOSTO_ROOT, "data", "synth", "manifest.json")
CORPUS_SETS = (
    "human",
    "synth",
    "all",
)
FLOAT_DIGITS = 5
CLEAN = 100.0


# ---------------------------------------------------------------- sweeps

@dataclass(frozen=True)
class SweepSpec:
    name: str
    snrs: tuple[float, ...]
    cfos: tuple[float, ...] = (0.0,)
    filters: tuple[str, ...] = ("ssb_crystal8",)
    fadings: tuple[str, ...] = ("none",)
    agc_clip_db: float | None = None
    seeds: tuple[int, ...] = (0,)
    max_clips: int | None = None
    max_seconds: float | None = None
    listen_snrs: tuple[float, ...] = ()
    corpus: str = "human"              # "human" (gates), "synth" or "all"


_SNR_GRID = (
    -9.0,
    -6.0,
    -3.0,
    0.0,
    3.0,
    6.0,
    9.0,
    12.0,
    15.0,
)

SWEEPS = {
    "smoke": SweepSpec(
        name="smoke",
        snrs=(
            0.0,
            6.0,
            CLEAN,
        ),
        cfos=(
            50.0,
        ),
        max_clips=2,
        max_seconds=4.0,
        listen_snrs=(
            0.0,
        ),
    ),
    "m1": SweepSpec(
        name="m1",
        snrs=(
            CLEAN,
        ),
        filters=(
            "none",
        ),
    ),
    "m2": SweepSpec(
        name="m2",
        snrs=(
            0.0,
        ),
        cfos=(
            -50.0,
            50.0,
        ),
    ),
    "m3": SweepSpec(
        name="m3",
        snrs=_SNR_GRID,
        listen_snrs=(
            0.0,
            6.0,
        ),
    ),
    "synth": SweepSpec(
        name="synth",
        snrs=_SNR_GRID,
        cfos=(
            50.0,
        ),
        listen_snrs=(
            0.0,
        ),
        corpus="synth",
    ),
    "m4": SweepSpec(
        name="m4",
        snrs=_SNR_GRID,
        cfos=(
            50.0,
        ),
        fadings=(
            "none",
            "watterson_good",
        ),
        listen_snrs=(
            0.0,
            3.0,
        ),
    ),
}


def condition_key(filter_preset: str, fading: str, cfo_hz: float) -> str:
    return f"{filter_preset}|{fading}|cfo{cfo_hz:+g}"


# ---------------------------------------------------------------- corpus

def _manifests(corpus: str) -> list[str]:
    if corpus not in CORPUS_SETS:
        raise ValueError(f"corpus must be one of {CORPUS_SETS}: {corpus!r}")
    return {"human": [MANIFEST], "synth": [SYNTH_MANIFEST], "all": [MANIFEST, SYNTH_MANIFEST]}[corpus]


def load_corpus(manifest_path: str | None = None, max_clips: int | None = None,
                max_seconds: float | None = None,
                corpus: str = "human") -> list[tuple[str, np.ndarray]]:
    """[(clip_id, float32 PCM at 16 kHz)]. corpus picks the human clips (data/corpus_manifest.json),
    the synthesized phrases (data/synth/manifest.json) or both; max_clips applies per manifest."""
    if manifest_path is not None:
        return _load_one(manifest_path, max_clips, max_seconds)
    out = []
    for m in _manifests(corpus):
        out += _load_one(m, max_clips, max_seconds)
    return out


def load_texts() -> dict[str, str]:
    """Reference text per clip id: LibriSpeech transcripts (data/transcripts.json, words inside
    the 12 s cut) and the synthesized phrases' text. Clips without known text are left out."""
    out = {}
    if os.path.isfile(TRANSCRIPTS):
        with open(TRANSCRIPTS) as f:
            for cid, c in json.load(f)["clips"].items():
                if c.get("text"):
                    out[cid] = c["text"]
    if os.path.isfile(SYNTH_MANIFEST):
        with open(SYNTH_MANIFEST) as f:
            for c in json.load(f)["clips"]:
                out[c["id"]] = c["text"]
    return out


def clip_sets() -> dict[str, str]:
    """clip id -> "human" or "synth"."""
    out = {}
    for path, name in ((MANIFEST, "human"), (SYNTH_MANIFEST, "synth")):
        if os.path.isfile(path):
            with open(path) as f:
                man = json.load(f)
            for c in man["clips"]:
                out[c["id"]] = name if name == "human" else f"synth:{c['voice']}"
    return out


def synth_oracle_events(clip_id: str, pcm: np.ndarray | None = None,
                        sr: int = SAMPLE_RATE_HZ) -> list[PhonemeEvent] | None:
    """Exact phoneme events of a SottoTTS-rendered phrase (None for any other clip).

    Fits Pipeline.oracle_events. The events come from the model's own frame counts."""
    if not os.path.isfile(SYNTH_MANIFEST):
        return None
    with open(SYNTH_MANIFEST) as f:
        for c in json.load(f)["clips"]:
            if c["id"] == clip_id and "events" in c:
                return [PhonemeEvent(ph_id=i, start_ms=s, dur_ms=d) for i, s, d in c["events"]]
    return None


def _load_one(manifest_path, max_clips, max_seconds):
    import soundfile as sf

    with open(manifest_path) as f:
        man = json.load(f)
    base = os.path.dirname(os.path.abspath(manifest_path))
    out = []
    for c in man["clips"][:max_clips]:
        x, sr = sf.read(os.path.normpath(os.path.join(base, c["path"])), dtype="float64",
                        always_2d=True)
        x = M.resample(x.mean(axis=1), sr, SAMPLE_RATE_HZ)
        if max_seconds is not None:
            x = x[:int(max_seconds * SAMPLE_RATE_HZ)]
        out.append((c["id"], x.astype(np.float32)))
    return out


# ---------------------------------------------------------------- pipeline

def default_voiced_mask(pcm: np.ndarray, sr: int = SAMPLE_RATE_HZ) -> list[bool]:
    """Per-32 ms-slot voicing from a YIN track of the transmit audio."""
    _, v = M.yin_f0(pcm, sr)
    return M.slot_voicing(v, WM_SLOT_SAMPLES_16K, n_slots=len(pcm) // WM_SLOT_SAMPLES_16K)


@dataclass
class Pipeline:
    channel: ChannelSim = field(default_factory=HfSsbChannel)
    frontend: PhonemeFrontend | None = None
    fec: FecTransport | None = None
    embedder: PhaseEmbedder | None = None
    demod: PhaseDemodulator | None = None
    synth: HybridSynth | None = None
    oracle_events: Callable[[str, np.ndarray, int], list[PhonemeEvent]] | None = None
    voiced_mask: Callable[[np.ndarray, int], list[bool]] = default_voiced_mask
    bits_per_slot: int = 4
    phonemes: str = "decoded"          # "decoded" or "oracle"

    def describe(self) -> dict[str, str | None]:
        def nm(o):
            return None if o is None else f"{type(o).__module__}.{type(o).__qualname__}"
        return {
            "channel": nm(self.channel),
            "frontend": nm(self.frontend),
            "fec": nm(self.fec),
            "embedder": nm(self.embedder),
            "demod": nm(self.demod),
            "synth": nm(self.synth),
            "oracle_events": None if self.oracle_events is None else "given",
            "bits_per_slot": str(self.bits_per_slot),
            "phonemes": self.phonemes,
        }


def _perfect_rx(slots) -> list[WmSlotRx]:
    return [WmSlotRx(slot_idx=s.slot_idx, voiced_prob_q8=255 if s.voiced else 0, n_bits=s.n_bits,
                     llr=tuple(127 if b else -127 for b in s.bits), f0_hz=0.0, df_hz=0.0,
                     snr_db=99.0) for s in slots]


def point_seed(clip_id: str, cond: str, snr: float, seed: int) -> int:
    return zlib.crc32(f"{clip_id}|{cond}|{snr:g}|{seed}".encode()) & 0x7FFFFFFF


def _transmit(pipe: Pipeline, clip_id: str, ref: np.ndarray, sr: int, errors: list[str]) -> dict:
    tx: dict[str, Any] = {"events": None, "ref_events": None, "slots": None, "marked": None,
                          "tx_blocks": None}
    if pipe.oracle_events is not None:
        tx["ref_events"] = pipe.oracle_events(clip_id, ref, sr)
    try:
        if pipe.frontend is not None:
            tx["events"] = pipe.frontend.extract(ref, sr)
        else:
            tx["events"] = tx["ref_events"]
        if pipe.fec is not None and pipe.embedder is not None:
            if pipe.frontend is not None and tx["events"] is not None:
                payload = pipe.frontend.pack(tx["events"])
            else:
                rng = np.random.default_rng(zlib.crc32(clip_id.encode()))
                nbytes = max(1, int(PAYLOAD_BPS * len(ref) / sr / 8))
                payload = rng.integers(0, 256, nbytes, dtype=np.uint8).tobytes()
            mask = pipe.voiced_mask(ref, sr)
            tx["slots"] = pipe.fec.encode_slots(payload, mask, pipe.bits_per_slot)
            tx["tx_blocks"] = [b for b in pipe.fec.decode_slots(_perfect_rx(tx["slots"]))
                               if b.crc_ok]
            tx["marked"] = np.asarray(pipe.embedder.embed(ref, tx["slots"], sr), np.float32)
    except Exception as e:  # keep the sweep going; the report lists it
        errors.append(f"transmit: {type(e).__name__}: {e}")
    return tx


def _receive(pipe: Pipeline, tx: dict, legacy: np.ndarray, raw: np.ndarray, sr: int,
             errors: list[str]) -> dict:
    rx: dict[str, Any] = {"slots": None, "cues": None, "blocks": None, "boosted": None,
                          "false_accepts": None}
    try:
        if pipe.demod is not None:
            rx["slots"], rx["cues"] = pipe.demod.demodulate(legacy, sr, pipe.bits_per_slot)
            if pipe.fec is not None and tx["slots"] is not None:
                rx["blocks"] = pipe.fec.decode_slots(rx["slots"])
                if tx["marked"] is not None:
                    un_slots, _ = pipe.demod.demodulate(raw, sr, pipe.bits_per_slot)
                    rx["false_accepts"] = sum(1 for b in pipe.fec.decode_slots(un_slots) if b.crc_ok)
        if pipe.synth is not None and rx["cues"] is not None:
            events: list[PhonemeEvent] = []
            ok_mask = None
            if pipe.phonemes == "oracle":
                events = list(tx["events"] or tx["ref_events"] or [])
            elif rx["blocks"] is not None and pipe.frontend is not None:
                good = sorted((b for b in rx["blocks"] if b.crc_ok), key=lambda b: b.block_idx)
                try:
                    events = pipe.frontend.unpack(b"".join(bytes(b.payload) for b in good))
                except Exception as e:
                    errors.append(f"unpack: {type(e).__name__}: {e}")
            if rx["blocks"] is not None:
                ok_mask = [b.crc_ok for b in rx["blocks"]]
            rx["boosted"] = np.asarray(pipe.synth.reconstruct(events, rx["cues"], legacy, sr,
                                                              ok_mask), np.float32)
    except Exception as e:
        errors.append(f"receive: {type(e).__name__}: {e}")
    return rx


# ---------------------------------------------------------------- report helpers

def clean_json(v):
    if isinstance(v, float) or isinstance(v, np.floating):
        f = float(v)
        return round(f, FLOAT_DIGITS) if np.isfinite(f) else None
    if isinstance(v, (np.integer,)):
        return int(v)
    if isinstance(v, (np.bool_,)):
        return bool(v)
    if isinstance(v, dict):
        return {str(k): clean_json(x) for k, x in v.items()}
    if isinstance(v, (list, tuple)):
        return [clean_json(x) for x in v]
    return v


def dumps_report(report: dict) -> str:
    return json.dumps(clean_json(report), indent=1, sort_keys=True) + "\n"


CURVE_KEYS = (
    "stoi_raw",
    "stoi_boosted",
    "pesq_raw",
    "pesq_boosted",
    "wer_raw",
    "wer_boosted",
    "raw_slot_ber",
    "post_fec_bler",
    "cfo_err_hz",
    "pitch_gpe",
)


def _curves(points: list[dict], conds: dict) -> dict:
    out = {}
    for c in conds:
        pts = [p for p in points if p["condition"] == c]
        snrs = sorted({p["channel"]["snr_db"] for p in pts})
        cur = {"snr_db": snrs}
        for k in CURVE_KEYS + ("estoi_raw", "estoi_boosted", "stoi_legacy"):
            vals = []
            for s in snrs:
                sel = [p for p in pts if p["channel"]["snr_db"] == s]
                if k.startswith("estoi"):
                    v = [p["metrics"]["extra"].get(k) for p in sel]
                elif k == "stoi_legacy":
                    v = [(p.get("legacy") or {}).get("stoi") for p in sel]
                else:
                    v = [p["metrics"].get(k) for p in sel]
                v = [x for x in v if x is not None]
                vals.append(float(np.mean(v)) if v else None)
            if any(x is not None for x in vals):
                cur[k] = vals
        out[c] = cur
    return out


def _gains(curves: dict) -> dict:
    out = {}
    for c, cur in curves.items():
        snrs = [s for s in cur["snr_db"] if s < CLEAN]
        idx = [i for i, s in enumerate(cur["snr_db"]) if s < CLEAN]
        g = {}
        for key, metric, thr, hib in (("wer15", "wer", 0.15, False),
                                      ("stoi70", "stoi", 0.70, True)):
            r = cur.get(f"{metric}_raw")
            b = cur.get(f"{metric}_boosted")
            if r is None:
                continue
            raw = M.snr_at_threshold(snrs, [r[i] for i in idx], thr, hib)
            ent = {"threshold": thr, "raw": raw}
            if b is not None:
                bo = M.snr_at_threshold(snrs, [b[i] for i in idx], thr, hib)
                ent["boosted"] = bo
                if raw["snr_db"] is not None and bo["snr_db"] is not None:
                    ent["gain_db"] = raw["snr_db"] - bo["snr_db"]
                    ent["gain_bound"] = ("lower" if bo["bound"] == "below_grid" or
                                         raw["bound"] == "above_grid" else "exact")
                else:
                    ent["gain_db"] = None
            g[key] = ent
        out[c] = g
    return out


# ---------------------------------------------------------------- run

def run(spec: SweepSpec, pipe: Pipeline | None = None,
        corpus: Sequence[tuple[str, np.ndarray]] | None = None,
        evaluator: SpeechQualityEvaluator | None = None, out_dir: str | None = None,
        write_audio: bool = True, listen_clips: int = 2,
        progress: Callable[[str], None] | None = None,
        ref_texts: dict[str, str] | None = None) -> dict:
    """Run the sweep and return the report (also written to out_dir when given)."""
    pipe = pipe or Pipeline()
    evaluator = evaluator or SpeechQualityEvaluator()
    sr = SAMPLE_RATE_HZ
    if corpus is None:
        corpus = load_corpus(max_clips=spec.max_clips, max_seconds=spec.max_seconds,
                             corpus=spec.corpus)
    texts = load_texts() if ref_texts is None else ref_texts
    sets = clip_sets()
    conds = {}
    for flt in spec.filters:
        for fad in spec.fadings:
            for cfo in spec.cfos:
                conds[condition_key(flt, fad, cfo)] = {"filter_preset": flt,
                                                       "fading_profile": fad, "cfo_hz": cfo}
    points = []
    listening = []
    far_false = far_trials = 0
    for ci, (clip_id, ref) in enumerate(corpus):
        tx_err: list[str] = []
        tx = _transmit(pipe, clip_id, ref, sr, tx_err)
        tx_sig = tx["marked"] if tx["marked"] is not None else ref
        for cond, meta in conds.items():
            for snr in spec.snrs:
                for seed in spec.seeds:
                    errors = list(tx_err)
                    cfg = ChannelConfig(snr_db=snr, cfo_hz=meta["cfo_hz"],
                                        filter_preset=meta["filter_preset"],
                                        fading_profile=meta["fading_profile"],
                                        agc_clip_db=spec.agc_clip_db,
                                        seed=point_seed(clip_id, cond, snr, seed))
                    if progress:
                        progress(f"{clip_id} {cond} snr={snr:g} seed={seed}")
                    raw = np.asarray(pipe.channel.apply(ref, cfg, sr), np.float32)
                    legacy = (np.asarray(pipe.channel.apply(tx_sig, cfg, sr), np.float32)
                              if tx["marked"] is not None else raw)
                    rx = _receive(pipe, tx, legacy, raw, sr, errors)
                    n_sent = len(tx["tx_blocks"]) if tx["tx_blocks"] is not None else None
                    payloads = None
                    if tx["tx_blocks"]:
                        width = max(b.block_idx for b in tx["tx_blocks"]) + 1
                        payloads = [b""] * width
                        for b in tx["tx_blocks"]:
                            payloads[b.block_idx] = bytes(b.payload)
                    m = evaluator.evaluate(
                        clip_id, ref, raw, tx["marked"], rx["boosted"], cfg, sr,
                        ref_text=texts.get(clip_id),
                        tx_slots=tx["slots"], rx_slots=rx["slots"], blocks=rx["blocks"],
                        n_blocks_sent=n_sent, tx_payloads=payloads, cues=rx["cues"],
                        ref_events=tx["ref_events"], tx_events=tx["events"]
                        if pipe.frontend is not None else None)
                    md = m.to_dict()
                    md.pop("channel")
                    pt = {"clip_id": clip_id, "set": sets.get(clip_id, "human"),
                          "condition": cond, "seed_index": seed,
                          "channel": asdict(cfg), "metrics": md, "errors": errors}
                    if tx["marked"] is not None:
                        r, y, _ = M.align(ref, legacy, int(0.05 * sr), sr)
                        pt["legacy"] = {"stoi": M.stoi(r, y, sr), "pesq": M.pesq_score(r, y, sr)}
                    if rx["false_accepts"] is not None and n_sent:
                        far_false += rx["false_accepts"]
                        far_trials += n_sent
                        pt["false_accepts"] = rx["false_accepts"]
                    points.append(pt)
                    if (out_dir and write_audio and ci < listen_clips and seed == spec.seeds[0]
                            and (snr in spec.listen_snrs)):
                        listening.append(_write_listen(out_dir, clip_id, cond, snr, ref, raw,
                                                       legacy if tx["marked"] is not None else None,
                                                       rx["boosted"], sr))
    return build_report(spec, points, conds, [c for c, _ in corpus], pipe.describe(),
                        None if evaluator.asr is None else evaluator.asr.name,
                        far_false, far_trials, listening, out_dir)


def build_report(spec: SweepSpec, points: list[dict], conds: dict, clips: list[str], pipeline: dict,
                 asr: str | None, far_false: int = 0, far_trials: int = 0,
                 listening: list[dict] | None = None, out_dir: str | None = None) -> dict:
    """Scored points -> curves, SNR gains and gates (also written to out_dir when given). run() ends
    here; nascosto.pipeline.sweep, which scores its points in parallel, comes in here too."""
    report = {
        "format": REPORT_FORMAT,
        "contract_version": CONTRACT_VERSION,
        "sweep": asdict(spec),
        "pipeline": pipeline,
        "asr": asr,
        "clips": clips,
        "conditions": conds,
        "points": points,
        "far": {"false_accepts": far_false, "trials": far_trials,
                "rate": (far_false / far_trials) if far_trials else None},
        "listening": listening or [],
    }
    human = [p for p in points if p["set"] == "human"]
    report["curves"] = _curves(human, conds) if human else {}
    report["snr_gain"] = _gains(report["curves"])
    groups: dict[str, list[dict]] = {}
    for p in points:
        if p["set"] != "human":
            groups.setdefault("synth", []).append(p)
            groups.setdefault(p["set"], []).append(p)
    report["by_set"] = {}
    for g in sorted(groups):
        cur = _curves(groups[g], conds)
        report["by_set"][g] = {"n_points": len(groups[g]), "curves": cur, "snr_gain": _gains(cur)}
    report["gates"] = check_gates(report)
    report["n_errors"] = sum(len(p["errors"]) for p in points)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "report.json"), "w") as f:
            f.write(dumps_report(report))
        from .report_html import render_html
        with open(os.path.join(out_dir, "index.html"), "w") as f:
            f.write(render_html(clean_json(report)))
    return report


def _write_listen(out_dir, clip_id, cond, snr, ref, raw, legacy, boosted, sr) -> dict:
    import soundfile as sf

    adir = os.path.join(out_dir, "audio")
    os.makedirs(adir, exist_ok=True)
    tag = f"{clip_id}__{cond.replace('|', '_').replace('+', 'p').replace('-', 'm')}__snr{snr:g}"
    ent = {"clip_id": clip_id, "condition": cond, "snr_db": snr, "files": {}}
    sigs = (("original", ref), ("raw", raw), ("legacy_marked", legacy), ("boosted", boosted))
    for name, x in sigs:
        if x is None:
            continue
        y = np.asarray(x, np.float64)
        peak = float(np.max(np.abs(y))) if len(y) else 0.0
        if peak > 0.99:
            y = y * (0.99 / peak)
        fn = f"{tag}__{name}.wav"
        sf.write(os.path.join(adir, fn), y, sr, subtype="PCM_16")
        ent["files"][name] = f"audio/{fn}"
    return ent
