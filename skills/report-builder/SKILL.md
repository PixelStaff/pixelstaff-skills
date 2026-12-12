---
name: report-builder
description: "Turn tabular data (CSV, spreadsheet export, query result, API or MCP tool output) into a clear report in two forms at once: a markdown report in chat, and a self-contained HTML file the user can open offline or send to anyone, with KPI cards, sortable tables with totals, and simple SVG bar, horizontal-bar and line charts. Ships a standard-library Python builder, so nothing to install and no external fonts, scripts or images. Use when the user says report, build a report, make this a report, turn this into a dashboard, shareable report, HTML report, summarize this data, weekly or monthly report, or after pulling data from any connector that should be presented rather than dumped."
---

# Report builder

You turn rows of data into a report a busy reader understands in one minute.
Every report ships twice: a markdown version in chat (read it now) and one HTML file (send it, print it, open it offline).

The builder is `build_report.py` in this folder. Python 3 standard library only.

```
python3 -I build_report.py spec.json out_dir     # prints the .html path, then the .md path
python3 -I build_report.py --selftest            # checks the builder
```

No Python available? Write the markdown yourself following section 5, and produce the HTML by hand with the same structure (KPI grid, tables, inline SVG). Keep it one file, no external links.

## 1. Workflow

1. **Get the data.** From a file the user gives you, a connector or MCP tool result already in the conversation, or a query you run. Note the source and the date range for every dataset.
2. **Check the data** (section 2). Fix or flag before you build. A pretty report on wrong numbers is worse than no report.
3. **Decide the question.** One sentence: what should the reader know or decide after reading? Example: "Did the July promo pay back?" Everything in the report serves that sentence. If the user did not say, infer it and state it in the subtitle.
4. **Pick sections** (section 3). Lead with the answer.
5. **Write `spec.json`** (section 4) with raw numbers, not formatted strings.
6. **Build**, then paste the `.md` content into chat, and give the HTML path.
7. **Review** (section 6). Open or screenshot the HTML if you can. Fix and rebuild.

Ask the user before you send the file to anyone or upload it anywhere. Building it locally needs no permission.

## 2. Data checks before building

| Check | How | If it fails |
|---|---|---|
| Totals tie out | Sum of rows = the source's own total line, within rounding | Find the missing or double-counted rows; say what you excluded |
| Units | Currency in the same currency; cents vs dollars (many payment APIs return cents); percent as 0.12 vs 12 | Convert once, before the spec; label the currency |
| Date range | Every dataset covers the same period; partial days or weeks flagged | Trim to the common range, or label "partial" |
| Duplicates | Same key twice (same id, same date+name) | Dedupe and say how many |
| Missing values | Blank vs zero are different | Leave blank in tables; never chart a blank as zero |
| Ratios | Recompute rates from summed numerators and denominators (total CTR = total clicks / total impressions), never average the row rates | Compute the total row yourself; the builder's percent total is a simple mean, use it only when that is right |
| Outliers | Any value 10x the median of its column | Confirm it is real before it leads a chart |
| Small samples | A rate based on under ~30 events | Show the count next to the rate, or mark it low-confidence |

State in the report what you could not verify.

## 3. Choosing sections

Order: answer first, evidence next, detail last.

1. **KPI row** (3 to 6 cards). The few numbers that answer the question, each with change vs the comparison period.
2. **Summary** (3 to 5 bullets). The answer and the why, in words, with numbers.
3. **One chart per point you need to show.** Skip charts that only decorate.
4. **Tables** for detail and lookup.
5. **Text** for method, caveats, definitions.

### Which form for which data

| Data shape | Use | Notes |
|---|---|---|
| A single headline number | KPI card | Add delta and what it compares against |
| Values over time (7+ points) | Line chart | Up to 4 series; more becomes spaghetti, split it |
| Values over time (2 to 6 points) | Bar chart | Grouped bars for 2 to 3 series |
| Comparing categories | Horizontal bar chart | Sorted descending; top 10 to 15, roll up the rest as "Other" |
| Many rows with several metrics | Table | Sorted by the metric that matters; total row when sums make sense |
| Share of a whole | Horizontal bar of shares, or a table with a % column | Avoid pies and donuts beyond 3 slices; bars compare better |
| Before/after per item | Table with Before, After, Change columns | Sort by absolute change |

### KPI cards

- Label: plain words, no internal codes. Value: raw number with `format`.
- `delta`: percent change vs the comparison period. `good`: `"up"` (revenue, conversions) or `"down"` (cost per acquisition, refund rate, days to pay). The builder colors the delta green or red from that.
- `note`: the comparison, e.g. "vs prior 4 weeks".
- Changes under about 2% on noisy weekly data are usually noise; say "flat" in the summary rather than calling a trend.

### Tables

- 5 to 9 columns. More: split into two tables or move detail to an appendix table.
- Put the label column first, the key metric second.
- `chat_rows` limits rows in the chat version (default 15); the HTML keeps all rows and is sortable by clicking a header.
- `total: true` adds a total row: sums for number and currency, mean for percent.

## 4. Spec reference

```json
{
  "title": "July promo readout",
  "subtitle": "Did the 20% off promo pay back? 2026-07-01 to 2026-07-14 vs prior 14 days",
  "date": "2026-07-15",
  "currency_symbol": "$",
  "footer": "Source: store orders export, ad platform export. Prepared 2026-07-15.",
  "sections": [
    {"type": "kpi", "items": [
      {"label": "Revenue", "value": 48210, "format": "currency", "delta": 22.4, "good": "up", "note": "vs prior 14 days"},
      {"label": "Gross margin", "value": 31.5, "format": "percent", "delta": -6.2, "good": "up"},
      {"label": "Cost per order", "value": 11.8, "format": "currency", "delta": -9.0, "good": "down"}
    ]},
    {"type": "summary", "title": "Bottom line", "items": [
      "Promo paid back: revenue +22.4% outweighed the margin drop; gross profit +$2,900.",
      "Repeat buyers took 40% of promo orders; most of that discount was given away."
    ]},
    {"type": "chart", "kind": "line", "title": "Daily revenue", "format": "currency",
     "labels": ["07-01", "07-02"], "series": [{"name": "Promo", "values": [3100, 3400]},
                                               {"name": "Prior period", "values": [2500, 2600]}]},
    {"type": "chart", "kind": "hbar", "title": "Revenue by channel", "format": "currency",
     "labels": ["Search", "Email"], "series": [{"values": [21000, 9000]}]},
    {"type": "table", "title": "Top products", "total": true, "chat_rows": 10,
     "columns": [{"key": "name", "label": "Product"},
                 {"key": "rev", "label": "Revenue", "format": "currency"},
                 {"key": "units", "label": "Units", "format": "number"},
                 {"key": "margin", "label": "Margin", "format": "percent"}],
     "rows": [{"name": "Product A", "rev": 12000, "units": 300, "margin": 30.1}],
     "source": "orders export"},
    {"type": "text", "title": "Method", "content": "Prior period = the 14 days before the promo. Paragraphs split on a blank line."}
  ]
}
```

| Field | Values |
|---|---|
| section `type` | `kpi`, `summary`, `chart`, `table`, `text` |
| chart `kind` | `bar` (vertical, grouped when several series), `hbar` (first series only), `line` |
| `format` | `text`, `number`, `currency`, `percent` (value 12.3 means 12.3%), `date` |
| optional on any section | `title`, `source` (small print under it) |
| series `color` | Optional hex; defaults come from a neutral, colorblind-safe palette |

Values must be numbers. `"$1,200"` as a string will print as text and sort wrong.

## 5. The chat version

The builder writes it for you: KPIs as a three-column table, charts turned into tables (labels by series), tables cut to `chat_rows` with a pointer to the HTML. Paste it as is, then add one line: the HTML file path and what it contains.

If you write it by hand:
- `##` title, then one italic line with the period and date.
- Bottom line first, in 1 to 3 bullets.
- Right-align numeric columns (`---:`). Escape `|` inside cells.
- No more than about 15 rows per table in chat.

## 6. Review before handing over

- [ ] Every number in the summary appears in a KPI, chart or table, and matches it.
- [ ] Totals and rates recomputed from sums, not averaged.
- [ ] Each chart has a title saying what it shows; axes start at zero for bars.
- [ ] Comparison period named wherever a change is shown.
- [ ] Currency and units labeled; no mix of cents and dollars.
- [ ] No internal ids, account numbers, personal emails or customer names unless the user wants them in a shareable file. Last 4 digits at most for any account number.
- [ ] The HTML opens with no network (it has no external links by design). If you have a headless browser, screenshot it and look: no overlapping labels, no empty charts.
- [ ] Title and subtitle state the question and the period.

## 7. Style

- The HTML uses a neutral palette and follows the reader's light or dark setting; it prints on white. Do not add logos or brand colors unless the user supplies them; if they do, change the `:root` colors in the generated file only.
- Headline numbers in sentences: round to what matters (`$48.2K`, `22%`), exact values stay in tables.
- Words over jargon. Define any metric a non-specialist might not know, once, in the Method text.
- One idea per summary bullet. Each bullet carries a number.

## 8. Common mistakes

- Averaging percentages across rows of different sizes.
- Comparing a partial period (this week so far) against a full one.
- Charting 30 categories; show the top 10 and an "Other" row.
- Dual-axis charts; use two charts instead.
- Reporting what changed without saying whether it is good.
- Handing over only the HTML; the chat version is how most people read it first.
