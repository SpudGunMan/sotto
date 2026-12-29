"""Static HTML listening page for a C7 report (no scripts, no network). SPDX-License-Identifier: MIT

Charts are inline SVG with one y-axis each; every chart has a table view below it, every
series is in the legend and labelled at its line end, and each marker has a hover title.
"""
from __future__ import annotations

import html
from typing import Any

SERIES = (
    ("raw", "Raw SSB", "var(--series-1)"),
    ("legacy", "Legacy RX of marked", "var(--series-3)"),
    ("boosted", "Nascosto boosted", "var(--series-2)"),
)

CHARTS = (
    ("stoi", "STOI", 0.0, 1.0, (0.0, 0.25, 0.5, 0.75, 1.0)),
    ("wer", "Word error rate", 0.0, 1.0, (0.0, 0.25, 0.5, 0.75, 1.0)),
    ("pesq", "PESQ (narrow band)", 1.0, 4.5, (1.0, 2.0, 3.0, 4.0)),
)

STYLE = """
.viz-root {
  color-scheme: light;
  --surface-1: #ffffff;
  --surface-2: #f5f5f5;
  --text-primary: #191919;
  --text-secondary: #666666;
  --grid: #e3e3e3;
  --series-1: #257de0;
  --series-2: #f47230;
  --series-3: #00b894;
  --pass: #008a17;
  --fail: #ec4647;
}
@media (prefers-color-scheme: dark) {
  :root:where(:not([data-theme="light"])) .viz-root {
    color-scheme: dark;
    --surface-1: #191919;
    --surface-2: #232323;
    --text-primary: #efefef;
    --text-secondary: #9c9c9c;
    --grid: #333333;
    --series-1: #338ced;
    --series-2: #e76624;
    --series-3: #00a888;
    --pass: #0aac23;
    --fail: #eb6263;
  }
}
:root[data-theme="dark"] .viz-root {
  color-scheme: dark;
  --surface-1: #191919;
  --surface-2: #232323;
  --text-primary: #efefef;
  --text-secondary: #9c9c9c;
  --grid: #333333;
  --series-1: #338ced;
  --series-2: #e76624;
  --series-3: #00a888;
  --pass: #0aac23;
  --fail: #eb6263;
}
body { margin: 0; }
.viz-root { background: var(--surface-1); color: var(--text-primary);
  font: 14px/1.45 system-ui, sans-serif; padding: 24px; max-width: 1100px; }
h1 { font-size: 22px; margin: 0 0 4px; }
h2 { font-size: 17px; margin: 28px 0 8px; }
h3 { font-size: 15px; margin: 18px 0 6px; }
.sub { color: var(--text-secondary); }
table { border-collapse: collapse; margin: 6px 0 14px; font-variant-numeric: tabular-nums; }
th, td { padding: 3px 10px; border-bottom: 1px solid var(--grid); text-align: right; }
th:first-child, td:first-child { text-align: left; }
th { color: var(--text-secondary); font-weight: 600; }
.pass { color: var(--pass); font-weight: 600; }
.fail { color: var(--fail); font-weight: 600; }
.skipped { color: var(--text-secondary); }
.charts { display: flex; flex-wrap: wrap; gap: 18px; }
.chart { background: var(--surface-2); border-radius: 8px; padding: 8px; }
.chart svg text { fill: var(--text-secondary); font-size: 11px; }
.legend { display: flex; gap: 14px; margin: 4px 0 8px; color: var(--text-primary); }
.legend span::before { content: ""; display: inline-block; width: 14px; height: 2px;
  vertical-align: middle; margin-right: 5px; background: var(--c); }
audio { height: 30px; vertical-align: middle; }
details { margin: 4px 0 12px; }
"""


def _f(v: Any, nd: int = 3) -> str:
    if v is None:
        return "-"
    if isinstance(v, float):
        return f"{v:.{nd}f}"
    return html.escape(str(v))


def _chart(cur: dict, metric: str, title: str, lo: float, hi: float, ticks) -> str:
    snrs = [s for s in cur["snr_db"] if s < 100.0]
    idx = [i for i, s in enumerate(cur["snr_db"]) if s < 100.0]
    series = []
    for key, label, color in SERIES:
        ys = cur.get(f"{metric}_{key}")
        if ys is None:
            continue
        pts = [(snrs[j], ys[i]) for j, i in enumerate(idx) if ys[i] is not None]
        if pts:
            series.append((label, color, pts))
    if not series or len(snrs) < 2:
        return ""
    w, h, ml, mr, mt, mb = 340, 210, 40, 120, 14, 30
    x0, x1 = min(snrs), max(snrs)

    def px(x):
        return ml + (x - x0) / (x1 - x0) * (w - ml - mr)

    def py(y):
        y = min(max(y, lo), hi)
        return mt + (hi - y) / (hi - lo) * (h - mt - mb)

    out = [f'<div class="chart"><svg width="{w}" height="{h}" role="img" '
           f'aria-label="{html.escape(title)} against SNR">']
    for yv in ticks:
        out.append(f'<line x1="{ml}" x2="{w - mr}" y1="{py(yv):.1f}" y2="{py(yv):.1f}" '
                   f'stroke="var(--grid)" stroke-width="1"/>')
        out.append(f'<text x="{ml - 6}" y="{py(yv) + 4:.1f}" text-anchor="end">{yv:g}</text>')
    for s in snrs:
        out.append(f'<text x="{px(s):.1f}" y="{h - mb + 16}" text-anchor="middle">{s:g}</text>')
    out.append(f'<text x="{(ml + w - mr) / 2:.1f}" y="{h - 2}" text-anchor="middle">'
               f'SNR in 2.4 kHz (dB)</text>')
    for label, color, pts in series:
        d = " ".join(f"{'M' if i == 0 else 'L'}{px(x):.1f},{py(y):.1f}"
                     for i, (x, y) in enumerate(pts))
        out.append(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="2" '
                   f'stroke-linejoin="round"/>')
        for x, y in pts:
            out.append(f'<circle cx="{px(x):.1f}" cy="{py(y):.1f}" r="4" fill="{color}" '
                       f'stroke="var(--surface-2)" stroke-width="2"><title>{html.escape(label)}: '
                       f'{y:.3f} at {x:g} dB</title></circle>')
    # direct labels at line ends, nudged apart
    ends = sorted(((py(pts[-1][1]), label) for label, _, pts in series))
    last = -99.0
    for y, label in ends:
        y = max(y, last + 13)
        last = y
        out.append(f'<text x="{w - mr + 8}" y="{y + 4:.1f}" style="fill:var(--text-primary)">'
                   f'{html.escape(label)}</text>')
    out.append("</svg>")
    if len(series) > 1:
        out.append('<div class="legend">' + "".join(
            f'<span style="--c:{c}">{html.escape(lab)}</span>' for lab, c, _ in series) + "</div>")
    out.append(f"<div class=\"sub\">{html.escape(title)}</div></div>")
    return "".join(out)


def _curve_table(cur: dict) -> str:
    keys = [k for k in ("stoi_raw", "stoi_legacy", "stoi_boosted", "estoi_raw", "estoi_boosted",
                        "pesq_raw", "pesq_boosted", "wer_raw", "wer_boosted", "raw_slot_ber",
                        "post_fec_bler", "cfo_err_hz", "pitch_gpe") if k in cur]
    rows = ["<table><tr><th>SNR (dB)</th>" + "".join(f"<th>{k}</th>" for k in keys) + "</tr>"]
    for i, s in enumerate(cur["snr_db"]):
        label = "clean" if s >= 100 else f"{s:g}"
        rows.append(f"<tr><td>{label}</td>" + "".join(f"<td>{_f(cur[k][i])}</td>" for k in keys) +
                    "</tr>")
    rows.append("</table>")
    return "".join(rows)


def render_html(report: dict) -> str:
    sw = report["sweep"]
    parts = [
        "<!DOCTYPE html><html lang=\"en\"><head><meta charset=\"utf-8\">",
        f"<title>Nascosto C7 report: {html.escape(sw['name'])}</title>",
        f"<style>{STYLE}</style></head><body><div class=\"viz-root\">",
        f"<h1>Nascosto evaluation: {html.escape(sw['name'])}</h1>",
        f"<div class=\"sub\">{len(report['clips'])} clips, {len(report['points'])} channel points, "
        f"ASR: {html.escape(str(report['asr'] or 'none (WER not measured)'))}, "
        f"report format {report['format']}, contract v{report['contract_version']}</div>",
    ]
    comp = report["pipeline"]
    parts.append("<h2>Components</h2><table>" + "".join(
        f"<tr><td>{html.escape(k)}</td><td style=\"text-align:left\">{_f(v)}</td></tr>"
        for k, v in comp.items()) +
        "</table>")
    parts.append("<h2>Milestone gates</h2><table><tr><th>Gate</th><th>Status</th>"
                 "<th>Values</th><th>Notes</th></tr>")
    for name, g in report["gates"].items():
        vals = ", ".join(f"{html.escape(k)} = {_f(v)}" for k, v in g["values"].items())
        parts.append(f"<tr><td>{name}</td><td class=\"{g['status']}\">{g['status']}</td>"
                     f"<td style=\"text-align:left\">{vals}</td>"
                     f"<td style=\"text-align:left\">{html.escape('; '.join(g['notes']))}</td></tr>")
    parts.append("</table>")
    gain_rows = [(c, g) for c, g in report["snr_gain"].items() if g]
    if gain_rows:
        parts.append("<h2>Net SNR gain over raw SSB</h2><table><tr><th>Condition</th>"
                     "<th>Target</th><th>Raw SSB (dB)</th><th>Boosted (dB)</th><th>Gain (dB)</th></tr>")
    for cond, g in gain_rows:
        for key, ent in g.items():
            raw = ent["raw"]
            bo = ent.get("boosted", {})
            gain = ent.get("gain_db")
            bound = " (at least)" if ent.get("gain_bound") == "lower" else ""
            parts.append(f"<tr><td>{html.escape(cond)}</td><td>{key}</td>"
                         f"<td>{_f(raw.get('snr_db'), 1)} {html.escape(raw['bound'])}</td>"
                         f"<td>{_f(bo.get('snr_db'), 1)} {html.escape(bo.get('bound', ''))}</td>"
                         f"<td>{_f(gain, 1)}{bound}</td></tr>")
    if gain_rows:
        parts.append("</table>")
    def curves_block(curves, prefix=""):
        for cond, cur in curves.items():
            parts.append(f"<h3>{html.escape(prefix + cond)}</h3><div class=\"charts\">")
            for metric, title, lo, hi, ticks in CHARTS:
                parts.append(_chart(cur, metric, title, lo, hi, ticks))
            parts.append("</div><details><summary>Table view</summary>" + _curve_table(cur) +
                         "</details>")

    if report["curves"]:
        parts.append("<h2>Curves: human corpus</h2>")
        curves_block(report["curves"])
    by_set = report.get("by_set") or {}
    if by_set:
        parts.append("<h2>Synthesized phrases</h2><div class=\"sub\">Scored apart from the "
                     "human corpus and never counted in the gates. SottoTTS (stts_sweet) is the "
                     "synthesizer C6 speaks with, so judge C6 on the other voices.</div>")
        for g, ent in by_set.items():
            curves_block(ent["curves"], prefix=f"{g} · ")
    if report["listening"]:
        parts.append("<h2>Listen</h2><table><tr><th>Clip</th><th>Condition</th><th>SNR</th>"
                     "<th>Signals</th></tr>")
        for ent in report["listening"]:
            players = " ".join(
                f"<div>{html.escape(n)} <audio controls preload=\"none\" "
                f"src=\"{html.escape(p)}\"></audio></div>" for n, p in ent["files"].items())
            parts.append(f"<tr><td>{html.escape(ent['clip_id'])}</td>"
                         f"<td>{html.escape(ent['condition'])}</td><td>{ent['snr_db']:g}</td>"
                         f"<td style=\"text-align:left\">{players}</td></tr>")
        parts.append("</table>")
    errs = [(p["clip_id"], p["condition"], p["channel"]["snr_db"], e)
            for p in report["points"] for e in p["errors"]]
    if errs:
        parts.append("<h2>Errors</h2><table>" + "".join(
            f"<tr><td>{html.escape(c)}</td><td>{html.escape(k)}</td><td>{s:g}</td>"
            f"<td style=\"text-align:left\">{html.escape(e)}</td></tr>" for c, k, s, e in errs[:200])
            + "</table>")
    parts.append("</div></body></html>\n")
    return "".join(parts)
