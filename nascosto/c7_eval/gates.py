"""M1-M4 milestone gates (SPEC.md section 5) checked against a C7 report. SPDX-License-Identifier: MIT

Only the human corpus (data/corpus_manifest.json) counts: synthesized phrases have cleaner pitch and
phase than real voices and could flatter the watermark link, so they are reported apart.

Each gate is "pass", "fail" or "skipped" (the report lacks the data, e.g. no ASR for WER, or no
receiver yet), with the measured values and the reason. Gates average over the corpus.
"""
from __future__ import annotations

from typing import Any

# Thresholds, one per line (SPEC.md sections 1, 4 and 5).
M1_MAX_DELTA_STOI = 0.015
M1_MAX_DELTA_PESQ = 0.25
M1_MAX_DELTA_WER = 0.005
M1_MAX_DELTA_PAPR_DB = 0.5
M2_SNR_DB = 0.0
M2_CFO_ABS_HZ = 50.0
M2_FILTER = "ssb_crystal8"
M2_MAX_CFO_ERR_HZ = 1.5
M2_MAX_BLER = 0.10
M2_MAX_FAR = 1e-4
M3_MIN_GAIN_DB = 4.0
M3_WER_THRESHOLD = 0.15
M3_MIN_STOI_0DB = 0.72
M4_MIN_GAIN_DB = 3.0
M4_FADING_SNR_DB = 3.0
M4_FADING_MAX_WER = 0.20

GATE_NAMES = (
    "M1",
    "M2",
    "M3",
    "M4",
)


def _mean(vals):
    v = [x for x in vals if x is not None]
    return sum(v) / len(v) if v else None


def _pts(report, **match):
    """Points of the human corpus that match every predicate (synthesized clips never count)."""
    out = []
    for p in report["points"]:
        if p.get("set", "human") != "human":
            continue
        ch = {**p["channel"], "condition": p["condition"]}
        if all(m(ch) for m in match.values()):
            out.append(p)
    return out


def _check(items: list[tuple[str, float | None, float, str]]) -> tuple[str, dict, list[str]]:
    """items: (name, value, limit, "max" | "min"). Missing values make the gate skipped."""
    values = {}
    notes = []
    status = "pass"
    for name, val, lim, kind in items:
        values[name] = val
        if val is None:
            notes.append(f"{name}: no data")
            status = "skipped" if status == "pass" else status
            continue
        ok = val <= lim if kind == "max" else val >= lim
        if not ok:
            notes.append(f"{name} = {val:.4g}, needs {'<=' if kind == 'max' else '>='} {lim:g}")
            status = "fail"
    return status, values, notes


def gate_m1(report) -> dict:
    pts = [p for p in _pts(report, clean=lambda ch: ch["snr_db"] >= 100.0)
           if p["metrics"].get("stoi_marked") is not None or
           p["metrics"].get("papr_delta_db") is not None]
    ex = [p["metrics"].get("extra", {}) for p in pts]
    status, values, notes = _check([
        ("delta_stoi", _mean(e.get("delta_stoi") for e in ex), M1_MAX_DELTA_STOI, "max"),
        ("delta_pesq", _mean(e.get("delta_pesq") for e in ex), M1_MAX_DELTA_PESQ, "max"),
        ("delta_wer", _mean(e.get("delta_wer") for e in ex), M1_MAX_DELTA_WER, "max"),
        ("delta_papr_db", _mean(p["metrics"].get("papr_delta_db") for p in pts),
         M1_MAX_DELTA_PAPR_DB, "max"),
    ])
    return {"status": status, "values": values, "notes": notes, "n_points": len(pts)}


def gate_m2(report) -> dict:
    pts = _pts(report,
               snr=lambda ch: ch["snr_db"] == M2_SNR_DB,
               cfo=lambda ch: abs(ch["cfo_hz"]) == M2_CFO_ABS_HZ,
               flt=lambda ch: ch["filter_preset"] == M2_FILTER,
               fad=lambda ch: ch["fading_profile"] == "none")
    far = report.get("far", {})
    items = [
        ("cfo_err_hz", _mean(p["metrics"].get("cfo_err_hz") for p in pts), M2_MAX_CFO_ERR_HZ,
         "max"),
        ("post_fec_bler", _mean(p["metrics"].get("post_fec_bler") for p in pts), M2_MAX_BLER,
         "max"),
        ("far", far.get("rate"), M2_MAX_FAR, "max"),
    ]
    status, values, notes = _check(items)
    if far.get("trials"):
        notes.append(f"FAR from {far['false_accepts']} false accepts in {far['trials']} block "
                     f"trials (resolution {1.0 / far['trials']:.2g})")
    return {"status": status, "values": values, "notes": notes, "n_points": len(pts)}


def _gain(report, cond, key="wer15"):
    g = report.get("snr_gain", {}).get(cond, {}).get(key, {})
    return g.get("gain_db")


def gate_m3(report) -> dict:
    conds = [c for c, meta in report.get("conditions", {}).items() if meta["fading_profile"] == "none"]
    items = []
    for c in conds:
        items.append((f"gain_db_wer15[{c}]", _gain(report, c), M3_MIN_GAIN_DB, "min"))
        pts = _pts(report, cond=lambda ch, c=c: ch["condition"] == c,
                   snr=lambda ch: ch["snr_db"] == 0.0)
        items.append((f"stoi_boosted_0db[{c}]", _mean(p["metrics"].get("stoi_boosted") for p in pts),
                      M3_MIN_STOI_0DB, "min"))
    if not items:
        return {"status": "skipped", "values": {}, "notes": ["no non-fading condition"],
                "n_points": 0}
    status, values, notes = _check(items)
    return {"status": status, "values": values, "notes": notes, "n_points": len(conds)}


def gate_m4(report) -> dict:
    meta = report.get("conditions", {})
    awgn = [c for c, m in meta.items() if m["fading_profile"] == "none" and m["cfo_hz"] != 0.0 and
            m["filter_preset"] == "ssb_crystal8"]
    fade = [c for c, m in meta.items() if m["fading_profile"] == "watterson_good"]
    items = []
    for c in awgn:
        items.append((f"gain_db_wer15[{c}]", _gain(report, c), M4_MIN_GAIN_DB, "min"))
    for c in fade:
        pts = _pts(report, cond=lambda ch, c=c: ch["condition"] == c,
                   snr=lambda ch: ch["snr_db"] == M4_FADING_SNR_DB)
        items.append((f"wer_boosted_3db[{c}]", _mean(p["metrics"].get("wer_boosted") for p in pts),
                      M4_FADING_MAX_WER, "max"))
    if not awgn or not fade:
        return {"status": "skipped", "values": {}, "n_points": 0,
                "notes": ["needs an AWGN+CFO+crystal condition and a watterson_good condition"]}
    status, values, notes = _check(items)
    return {"status": status, "values": values, "notes": notes, "n_points": len(awgn) + len(fade)}


GATES = {
    "M1": gate_m1,
    "M2": gate_m2,
    "M3": gate_m3,
    "M4": gate_m4,
}


def check_gates(report: dict[str, Any]) -> dict[str, dict]:
    return {name: GATES[name](report) for name in GATE_NAMES}


def assert_gates(report: dict[str, Any], names, allow_skipped: bool = False) -> None:
    """Raise AssertionError unless every named gate passes (or is skipped, if allowed)."""
    res = report.get("gates") or check_gates(report)
    bad = []
    for n in names:
        st = res[n]["status"]
        if st == "pass" or (st == "skipped" and allow_skipped):
            continue
        bad.append(f"{n} {st}: " + "; ".join(res[n]["notes"]))
    if bad:
        raise AssertionError("Nascosto gates not met:\n" + "\n".join(bad))
