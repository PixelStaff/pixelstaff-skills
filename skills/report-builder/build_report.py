#!/usr/bin/env python3
"""Build a chat markdown report and a self-contained HTML report from a JSON spec.

Standard library only. Works offline. No external fonts, scripts or images.

Usage:
  python3 build_report.py spec.json out_dir      # writes out_dir/<slug>.html and <slug>.md, prints both paths
  python3 build_report.py --selftest             # checks the builder itself

Spec (see SKILL.md for the full reference):
{
  "title": "Weekly sales", "subtitle": "Week of 2026-07-06", "date": "2026-07-13",
  "sections": [
    {"type": "kpi", "items": [{"label": "Revenue", "value": 12400, "format": "currency",
                               "delta": 8.3, "good": "up", "note": "vs prior week"}]},
    {"type": "table", "title": "Top products", "columns": [{"key": "name", "label": "Product"},
        {"key": "rev", "label": "Revenue", "format": "currency"}], "rows": [{"name": "A", "rev": 900}],
     "total": true},
    {"type": "chart", "kind": "bar" | "hbar" | "line", "title": "...", "labels": [...],
     "series": [{"name": "Revenue", "values": [...]}], "format": "currency"},
    {"type": "text", "title": "optional", "content": "Paragraph."},
    {"type": "summary", "title": "Takeaways", "items": ["..."]}
  ]
}
Formats: text, number, currency, percent, date. Values must be raw numbers. "currency_symbol" at top level, default "$".
"""
import html
import json
import os
import re
import sys

PALETTE = ["#2563eb", "#0d9488", "#d97706", "#7c3aed", "#64748b", "#db2777"]
GOOD, BAD = "#15803d", "#b91c1c"


def fmt(v, kind, sym="$"):
    if v is None or v == "":
        return ""
    if kind in (None, "text", "date") or not isinstance(v, (int, float)):
        return str(v)
    if kind == "percent":
        return f"{v:,.1f}%"
    if kind == "currency":
        a = abs(v)
        return f"{'-' if v < 0 else ''}{sym}{a:,.0f}" if a >= 1000 else f"{'-' if v < 0 else ''}{sym}{a:,.2f}"
    return f"{v:,.0f}" if float(v).is_integer() or abs(v) >= 100 else f"{v:,.2f}"


def esc(s):
    return html.escape(str(s), quote=True)


def slugify(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")[:50] or "report"


def is_num(kind):
    return kind in ("number", "currency", "percent")


def column_total(col, rows):
    vals = [r.get(col["key"]) for r in rows if isinstance(r.get(col["key"]), (int, float))]
    if not vals or not is_num(col.get("format")):
        return None
    # percent columns are averaged (a sum of rates is meaningless); prefer recomputing ratios from totals
    return sum(vals) / len(vals) if col.get("format") == "percent" else sum(vals)


# ---------- SVG charts ----------

def nice_max(m):
    if m <= 0:
        return 1
    exp = 10 ** (len(str(int(m))) - 1)
    for step in (1, 2, 2.5, 5, 10):
        if step * exp >= m:
            return step * exp
    return 10 * exp


def svg_chart(sec, sym):
    kind = sec.get("kind", "bar")
    labels = [str(x) for x in sec.get("labels", [])]
    series = sec.get("series", [])
    f = sec.get("format", "number")
    title = esc(sec.get("title", "Chart"))
    W, H, L, R, T, B = 640, 340, 70, 20, 20, 60
    pw, ph = W - L - R, H - T - B
    vals = [v for s in series for v in s.get("values", []) if isinstance(v, (int, float))]
    if not labels or not vals:
        return "<p class='muted'>No data.</p>"
    lo = min(0, min(vals))
    hi = nice_max(max(vals)) if max(vals) > 0 else 1
    out = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="{title}"><title>{title}</title>']

    if kind == "hbar":
        vals0 = series[0]["values"]
        n = len(labels)
        L2, gap = 160, 36
        bh = 24
        out[0] = f'<svg viewBox="0 0 {W} {T + n * gap}" role="img" aria-label="{title}"><title>{title}</title>'
        for i, (lab, v) in enumerate(zip(labels, vals0)):
            y = T + i * gap
            w = max(0, (v / hi) * (W - L2 - 90)) if isinstance(v, (int, float)) else 0
            out.append(f'<text x="{L2 - 8}" y="{y + bh * 0.7:.1f}" text-anchor="end" class="ax">{esc(lab[:24])}</text>')
            out.append(f'<rect x="{L2}" y="{y:.1f}" width="{w:.1f}" height="{bh:.1f}" rx="3" fill="{PALETTE[0]}"><title>{esc(lab)}: {esc(fmt(v, f, sym))}</title></rect>')
            out.append(f'<text x="{L2 + w + 6:.1f}" y="{y + bh * 0.7:.1f}" class="ax">{esc(fmt(v, f, sym))}</text>')
        out.append("</svg>")
        return "".join(out)

    def y_of(v):
        return T + ph - (v - lo) / (hi - lo) * ph

    for k in range(5):  # gridlines + y labels
        v = lo + (hi - lo) * k / 4
        y = y_of(v)
        out.append(f'<line x1="{L}" x2="{W - R}" y1="{y:.1f}" y2="{y:.1f}" class="grid"/>')
        out.append(f'<text x="{L - 8}" y="{y + 4:.1f}" text-anchor="end" class="ax">{esc(fmt(v, f, sym).replace(".00", ""))}</text>')
    n = len(labels)
    step = pw / n
    every = max(1, (n + 11) // 12)  # thin x labels when crowded
    for i, lab in enumerate(labels):
        if i % every == 0:
            out.append(f'<text x="{L + step * (i + 0.5):.1f}" y="{H - B + 18}" text-anchor="middle" class="ax">{esc(lab[:12])}</text>')

    if kind == "line":
        for si, s in enumerate(series):
            c = s.get("color", PALETTE[si % len(PALETTE)])
            pts = [(L + step * (i + 0.5), y_of(v)) for i, v in enumerate(s["values"]) if isinstance(v, (int, float))]
            out.append(f'<polyline fill="none" stroke="{c}" stroke-width="2.5" points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}"/>')
            for (x, y), v, lab in zip(pts, s["values"], labels):
                out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3.5" fill="{c}"><title>{esc(s.get("name", ""))} {esc(lab)}: {esc(fmt(v, f, sym))}</title></circle>')
    else:  # grouped bar
        k = len(series)
        bw = step * 0.7 / k
        for si, s in enumerate(series):
            c = s.get("color", PALETTE[si % len(PALETTE)])
            for i, v in enumerate(s["values"]):
                if not isinstance(v, (int, float)):
                    continue
                x = L + step * i + step * 0.15 + si * bw
                y0, y1 = sorted((y_of(0), y_of(v)))
                out.append(f'<rect x="{x:.1f}" y="{y0:.1f}" width="{bw:.1f}" height="{y1 - y0:.1f}" rx="2" fill="{c}"><title>{esc(s.get("name", ""))} {esc(labels[i])}: {esc(fmt(v, f, sym))}</title></rect>')
    out.append(f'<line x1="{L}" x2="{W - R}" y1="{y_of(0):.1f}" y2="{y_of(0):.1f}" class="axis"/>')
    if len(series) > 1:  # legend
        for si, s in enumerate(series):
            c = s.get("color", PALETTE[si % len(PALETTE)])
            x = L + si * 140
            out.append(f'<rect x="{x}" y="{H - 22}" width="12" height="12" fill="{c}"/><text x="{x + 18}" y="{H - 12}" class="ax">{esc(s.get("name", ""))}</text>')
    out.append("</svg>")
    return "".join(out)


# ---------- sections ----------

def kpi_html(sec, sym):
    cards = []
    for it in sec.get("items", []):
        d = it.get("delta")
        delta = ""
        if isinstance(d, (int, float)):
            good_dir = it.get("good", "up")  # "down" for cost metrics like CPA
            good = (d >= 0) == (good_dir == "up") if d != 0 else None
            cls = "flat" if good is None else ("good" if good else "bad")
            arrow = "+" if d > 0 else ""
            delta = f'<div class="delta {cls}">{arrow}{d:,.1f}%</div>'
        note = f'<div class="note">{esc(it["note"])}</div>' if it.get("note") else ""
        cards.append(f'<div class="kpi"><div class="label">{esc(it.get("label", ""))}</div>'
                     f'<div class="value">{esc(fmt(it.get("value"), it.get("format"), sym))}</div>{delta}{note}</div>')
    return f'<div class="kpis">{"".join(cards)}</div>'


def table_html(sec, sym):
    cols, rows = sec.get("columns", []), sec.get("rows", [])
    head = "".join(f'<th data-num="{1 if is_num(c.get("format")) else 0}" class="{"num" if is_num(c.get("format")) else ""}">{esc(c.get("label", c["key"]))}</th>' for c in cols)
    body = []
    for r in rows:
        tds = []
        for c in cols:
            v = r.get(c["key"])
            raw = v if isinstance(v, (int, float)) else ""
            tds.append(f'<td class="{"num" if is_num(c.get("format")) else ""}" data-v="{esc(raw)}">{esc(fmt(v, c.get("format"), sym))}</td>')
        body.append(f"<tr>{''.join(tds)}</tr>")
    if not rows:
        body.append(f'<tr><td colspan="{len(cols)}" class="muted">No rows.</td></tr>')
    foot = ""
    if sec.get("total") and rows:
        cells = []
        for i, c in enumerate(cols):
            t = column_total(c, rows)
            cells.append(f'<td class="{"num" if is_num(c.get("format")) else ""}">{"Total" if i == 0 and t is None else esc(fmt(t, c.get("format"), sym)) if t is not None else ""}</td>')
        foot = f"<tfoot><tr>{''.join(cells)}</tr></tfoot>"
    return f'<table class="sortable"><thead><tr>{head}</tr></thead><tbody>{"".join(body)}</tbody>{foot}</table>'


def section_html(sec, sym):
    t = sec.get("type")
    title = f'<h2>{esc(sec["title"])}</h2>' if sec.get("title") else ""
    if t == "kpi":
        inner = kpi_html(sec, sym)
    elif t == "table":
        inner = table_html(sec, sym)
    elif t == "chart":
        inner = f'<div class="chart">{svg_chart(sec, sym)}</div>'
    elif t == "text":
        inner = "".join(f"<p>{esc(p)}</p>" for p in str(sec.get("content", "")).split("\n\n"))
    elif t == "summary":
        inner = "<ul>" + "".join(f"<li>{esc(i)}</li>" for i in sec.get("items", [])) + "</ul>"
    else:
        raise ValueError(f"unknown section type: {t}")
    src = f'<div class="src">Source: {esc(sec["source"])}</div>' if sec.get("source") else ""
    return f'<section>{title}{inner}{src}</section>'


CSS = """
:root{--bg:#fff;--card:#f8fafc;--ink:#0f172a;--muted:#475569;--line:#e2e8f0;--accent:#2563eb}
@media (prefers-color-scheme:dark){:root{--bg:#0f172a;--card:#1e293b;--ink:#e2e8f0;--muted:#94a3b8;--line:#334155}}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:15px/1.55 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;padding:32px}
main{max-width:1100px;margin:0 auto}header{border-bottom:1px solid var(--line);padding-bottom:12px;margin-bottom:24px}
h1{font-size:28px;margin:0}h2{font-size:18px;margin:0 0 12px}.meta,.muted,.src,.note{color:var(--muted)}.meta{font-size:13px}
section{margin:0 0 32px;break-inside:avoid}.src{font-size:12px;margin-top:6px}
.kpis{display:grid;grid-template-columns:repeat(auto-fit,minmax(180px,1fr));gap:12px}
.kpi{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:16px}
.kpi .label{font-size:13px;color:var(--muted)}.kpi .value{font-size:30px;font-weight:700;line-height:1.2;font-variant-numeric:tabular-nums}
.delta{font-size:13px;font-weight:600}.delta.good{color:#15803d}.delta.bad{color:#b91c1c}.delta.flat{color:var(--muted)}.note{font-size:12px}
table{width:100%;border-collapse:collapse;font-size:14px}th,td{padding:8px 10px;border-bottom:1px solid var(--line);text-align:left}
th{font-size:12px;text-transform:uppercase;letter-spacing:.04em;color:var(--muted);cursor:pointer;user-select:none}
.num{text-align:right;font-variant-numeric:tabular-nums}tbody tr:nth-child(even){background:var(--card)}tfoot td{font-weight:700;border-top:2px solid var(--line)}
.chart svg{width:100%;max-width:720px;height:auto}.grid{stroke:currentColor;opacity:.1}.axis{stroke:currentColor;opacity:.35}.ax{font-size:11px;fill:currentColor;opacity:.75}
ul{padding-left:20px}li{margin:4px 0}footer{font-size:12px;color:var(--muted);border-top:1px solid var(--line);padding-top:10px}
@media print{body{background:#fff;color:#0f172a;padding:0}th{cursor:default}}
"""

JS = """
document.querySelectorAll('table.sortable th').forEach(function(th,idx){th.addEventListener('click',function(){
var tb=th.closest('table').tBodies[0],num=th.dataset.num==='1',asc=th.dataset.dir!=='asc';
th.parentNode.querySelectorAll('th').forEach(function(h){delete h.dataset.dir});th.dataset.dir=asc?'asc':'desc';
Array.from(tb.rows).sort(function(a,b){var x=a.cells[idx],y=b.cells[idx];
var va=num?parseFloat(x.dataset.v||'0'):x.textContent.trim(),vb=num?parseFloat(y.dataset.v||'0'):y.textContent.trim();
return (va<vb?-1:va>vb?1:0)*(asc?1:-1)}).forEach(function(r){tb.appendChild(r)})})});
"""


def build_html(spec):
    sym = spec.get("currency_symbol", "$")
    meta = " | ".join(esc(x) for x in (spec.get("subtitle"), spec.get("date")) if x)
    body = "".join(section_html(s, sym) for s in spec.get("sections", []))
    return (f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
            f'<title>{esc(spec.get("title", "Report"))}</title><style>{CSS}</style></head><body><main>'
            f'<header><h1>{esc(spec.get("title", "Report"))}</h1><div class="meta">{meta}</div></header>{body}'
            f'<footer>{esc(spec.get("footer", "Generated " + str(spec.get("date", ""))))}</footer></main><script>{JS}</script></body></html>')


def md_cell(s):
    return str(s).replace("|", "\\|").replace("\n", " ")


def build_md(spec):
    sym = spec.get("currency_symbol", "$")
    out = [f"## {spec.get('title', 'Report')}"]
    meta = " | ".join(x for x in (spec.get("subtitle"), spec.get("date")) if x)
    if meta:
        out.append(f"_{meta}_")
    for s in spec.get("sections", []):
        t = s.get("type")
        if s.get("title"):
            out.append(f"\n### {s['title']}")
        if t == "kpi":
            out.append("\n| Metric | Value | Change |\n|---|---:|---:|")
            for it in s.get("items", []):
                d = it.get("delta")
                ch = f"{'+' if d > 0 else ''}{d:,.1f}%" if isinstance(d, (int, float)) else ""
                out.append(f"| {md_cell(it.get('label', ''))} | {fmt(it.get('value'), it.get('format'), sym)} | {ch} |")
        elif t in ("table", "chart"):
            if t == "chart":  # charts become a table in chat
                cols = [{"key": "_l", "label": s.get("x_label", "")}] + [{"key": str(i), "label": x.get("name", "Value"), "format": s.get("format", "number")} for i, x in enumerate(s.get("series", []))]
                rows = [dict({"_l": lab}, **{str(i): x["values"][j] for i, x in enumerate(s.get("series", [])) if j < len(x["values"])}) for j, lab in enumerate(s.get("labels", []))]
            else:
                cols, rows = s.get("columns", []), s.get("rows", [])
            limit = s.get("chat_rows", 15)
            out.append("\n| " + " | ".join(md_cell(c.get("label", c["key"])) for c in cols) + " |")
            out.append("|" + "|".join("---:" if is_num(c.get("format")) else "---" for c in cols) + "|")
            for r in rows[:limit]:
                out.append("| " + " | ".join(md_cell(fmt(r.get(c["key"]), c.get("format"), sym)) for c in cols) + " |")
            if t == "table" and s.get("total") and rows:
                tot = [column_total(c, rows) for c in cols]
                out.append("| " + " | ".join(("**Total**" if i == 0 and v is None else f"**{fmt(v, c.get('format'), sym)}**" if v is not None else "") for i, (c, v) in enumerate(zip(cols, tot))) + " |")
            if len(rows) > limit:
                out.append(f"\n_{len(rows) - limit} more rows in the HTML file._")
        elif t == "text":
            out.append("\n" + str(s.get("content", "")))
        elif t == "summary":
            out.append("")
            out.extend(f"- {i}" for i in s.get("items", []))
    return "\n".join(out) + "\n"


def write(spec, out_dir):
    os.makedirs(out_dir, exist_ok=True)
    base = os.path.join(out_dir, f"{spec.get('date', '')}-{slugify(spec.get('title', 'report'))}".lstrip("-"))
    with open(base + ".html", "w", encoding="utf-8") as fh:
        fh.write(build_html(spec))
    with open(base + ".md", "w", encoding="utf-8") as fh:
        fh.write(build_md(spec))
    return base + ".html", base + ".md"


def selftest():
    spec = {"title": "Test <report>", "date": "2026-01-31", "sections": [
        {"type": "kpi", "items": [{"label": "Revenue", "value": 12400, "format": "currency", "delta": 8.3},
                                  {"label": "CPA", "value": 21.5, "format": "currency", "delta": 4.0, "good": "down"}]},
        {"type": "table", "title": "Rows", "total": True, "columns": [{"key": "n", "label": "Name"}, {"key": "v", "label": "Value", "format": "number"}],
         "rows": [{"n": "a|b", "v": 3}, {"n": "c", "v": 4}]},
        {"type": "chart", "kind": "bar", "title": "Bars", "labels": ["x", "y"], "series": [{"name": "s", "values": [1, -2]}]},
        {"type": "chart", "kind": "line", "title": "Line", "labels": ["x", "y"], "series": [{"name": "s", "values": [1, 2]}, {"name": "t", "values": [2, 1]}]},
        {"type": "chart", "kind": "hbar", "title": "H", "labels": ["x"], "series": [{"values": [5]}]},
        {"type": "summary", "items": ["one"]}]}
    h, m = build_html(spec), build_md(spec)
    assert "<report>" not in h and "&lt;report&gt;" in h, "title must be escaped"
    assert "$12,400" in h and "+8.3%" in h and 'class="delta bad"' in h, "kpi format/direction"
    assert "<tfoot>" in h and ">7<" in h, "table total"
    assert h.count("<svg") == 3 and "http" not in h.replace('http-equiv', ''), "charts inline, nothing external"
    assert "a\\|b" in m and "**7**" in m and "| Revenue | $12,400 | +8.3% |" in m, "markdown"
    assert fmt(0.5, "currency") == "$0.50" and fmt(-1500, "currency") == "-$1,500" and fmt(12.34, "percent") == "12.3%"
    print("selftest ok")


if __name__ == "__main__":
    if len(sys.argv) == 2 and sys.argv[1] == "--selftest":
        selftest()
    elif len(sys.argv) == 3:
        with open(sys.argv[1], encoding="utf-8") as fh:
            paths = write(json.load(fh), sys.argv[2])
        print("\n".join(paths))
    else:
        sys.exit(__doc__)
