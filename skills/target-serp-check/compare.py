#!/usr/bin/env python3
"""Week-over-week diff of Target SERP snapshots.

Input: two JSONL files, one line per keyword, each line the window.__tsxSummary JSON from overlay.js
(or any line with the same keys: kw, date, our_organic, our_ads, ads, ad_holders, top10).

usage: python3 compare.py last_week.jsonl this_week.jsonl
       python3 compare.py --selftest
Stdlib only.
"""
import json
import sys


def load(path):
    out = {}
    with open(path, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line:
                d = json.loads(line)
                out[d["kw"].lower()] = d  # later lines win: rerun of the same keyword replaces it
    return out


def best(ranks):
    return min(ranks) if ranks else None


def fmt(r):
    return "-" if r is None else str(r)


def diff(prev, curr):
    lines = []
    for kw in sorted(set(prev) | set(curr)):
        a, b = prev.get(kw), curr.get(kw)
        if not a or not b:
            lines.append(f"{kw}: only in {'this' if b else 'last'} week")
            continue
        ba, bb = best(a.get("our_organic", [])), best(b.get("our_organic", []))
        if ba is None and bb is None:
            move = "not on page"
        elif ba is None or bb is None:
            move = "entered page" if ba is None else "dropped off page"
        else:
            move = "same" if ba == bb else (f"up {ba - bb}" if bb < ba else f"down {bb - ba}")
        holders_a = {h["tcin"]: h["name"] for h in a.get("ad_holders", [])}
        holders_b = {h["tcin"]: h["name"] for h in b.get("ad_holders", [])}
        top_a = {t["tcin"]: t["name"] for t in a.get("top10", [])}
        top_b = {t["tcin"]: t["name"] for t in b.get("top10", [])}
        lines.append(
            f"{kw} ({a.get('date')} -> {b.get('date')}): best organic {fmt(ba)} -> {fmt(bb)} ({move}) | "
            f"our ad slots {len(a.get('our_ads', []))}/{a.get('ads', 0)} -> {len(b.get('our_ads', []))}/{b.get('ads', 0)}"
        )
        new_ads = [holders_b[t] for t in holders_b if t not in holders_a]
        gone_ads = [holders_a[t] for t in holders_a if t not in holders_b]
        new_top = [top_b[t] for t in top_b if t not in top_a]
        gone_top = [top_a[t] for t in top_a if t not in top_b]
        for label, items in (("new advertisers", new_ads), ("stopped advertising", gone_ads),
                             ("entered top 10", new_top), ("left top 10", gone_top)):
            if items:
                lines.append(f"  {label}: {', '.join(items)}")
        if a.get("zip") != b.get("zip"):
            lines.append(f"  WARNING zip changed {a.get('zip')} -> {b.get('zip')}: ranks not comparable")
    return lines


def selftest():
    a = {"tea bags": {"kw": "tea bags", "date": "2026-01-01", "zip": "10001", "our_organic": [8], "our_ads": [], "ads": 4,
                      "ad_holders": [{"tcin": "1", "name": "Brand A"}], "top10": [{"tcin": "9", "name": "Brand Z"}]}}
    b = {"tea bags": {"kw": "tea bags", "date": "2026-01-08", "zip": "10001", "our_organic": [5, 12], "our_ads": [2], "ads": 5,
                      "ad_holders": [{"tcin": "2", "name": "Brand B"}], "top10": [{"tcin": "9", "name": "Brand Z"}]}}
    out = diff(a, b)
    assert "best organic 8 -> 5 (up 3)" in out[0], out
    assert "our ad slots 0/4 -> 1/5" in out[0], out
    assert "  new advertisers: Brand B" in out and "  stopped advertising: Brand A" in out, out
    assert diff(a, {})[0] == "tea bags: only in last week"
    print("selftest ok")


if __name__ == "__main__":
    if sys.argv[1:] == ["--selftest"]:
        selftest()
    elif len(sys.argv) == 3:
        print("\n".join(diff(load(sys.argv[1]), load(sys.argv[2]))))
    else:
        sys.exit(__doc__)
