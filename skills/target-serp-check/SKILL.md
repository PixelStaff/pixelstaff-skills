---
name: target-serp-check
description: "Snapshot of Target.com search results for a set of keywords: organic rank vs sponsored slots, share of shelf, badges (Bestseller, Highly rated, New at), 'bought in last month', deals, unit price, competitor positions, taken in a clean logged-out browser so ads and ranks are not personalised. Records one line per keyword and compares week over week. Use when the user asks for a Target SERP check, Target search snapshot, Target rank check, who holds ad slots on Target, share of shelf on target.com, Target competitor positions, or a weekly Target search tracking report."
---

# Target.com search results check

Capture what a shopper sees on target.com for each keyword, measure where the user's products sit (organic and sponsored) against competitors, and track it week over week. Read-only: ad or listing changes it suggests are proposals for the user.

## What you need

- A browser you can drive with page JavaScript and screenshots (for example Claude in Chrome), using a **clean profile** (below).
- The user's product IDs on Target (TCINs: the number after `A-` in a target.com product URL) and, optionally, competitor TCINs to watch.
- A keyword list, grouped by shopper need (see Step 1).
- Optional: the brand's Target ads data (Roundel / Criteo search term and share-of-voice reports) to tie each keyword to its campaign and spend.
- Helpers in this folder:
  - [overlay.js](overlay.js): paste into the browser JavaScript tool on a search page. Numbers tiles, tags ads, banners and modules, outlines ours red and watched competitors orange, and returns per-tile data plus a one-line summary for the log.
  - [compare.py](compare.py): stdlib Python. Diffs two weekly logs per keyword (`python3 compare.py last.jsonl this.jsonl`; `--selftest` to check it).

## Clean browser method (required)

Ads and some ranking on target.com are personalised by cookies, sign-in state and store. A snapshot from a normal, signed-in browser shows that shopper's page, not the market's.

1. Use a **separate browser profile** that has never signed in to Target. In Chrome: launch with its own `--user-data-dir` (a dedicated folder), install the browser-automation extension there once, and select that browser/profile in your tool.
2. Before each batch, clear target.com cookies and site storage for that profile (quit the browser, delete them, reopen). Do not clear the automation extension's own login.
3. Note the **ship-to zip and store** shown in the header on the first page. Keep the same zip and store for every keyword in the batch and every week, so ranks compare. If the zip changes, say so; ranks across different zips are not comparable.
4. Do not automate target.com with headless or scripted browsers (Playwright, Puppeteer). Target blocks them with a bot challenge. Never try to get around that. Drive a real browser window at human pace, one keyword at a time.
5. Close any notification or sign-in popup before the screenshot.

## Step 1: Pick keywords

- Group keywords by shopper need, usually a 2-word root (for example "protein snacks", "dog harness", "face serum").
- Per group, take the head term plus the 1-2 highest-volume variants (from the brand's Target search term report, share-of-voice report, or a keyword tool). 3-15 groups is typical.
- Keep the list fixed week to week. Add new terms at the end; do not silently swap terms, or the trend breaks.

## Step 2: Capture each keyword

For each keyword:

1. Open `https://www.target.com/s?searchTerm=<keyword with + for spaces>`. Wait for the grid to load.
2. Set the config and run overlay.js as an async function body in the page:
   ```js
   window.__tsx = {mode: 'page1', n: 12, ours: ['<TCIN>', '<TCIN>'], watch: ['<TCIN>']};
   // then run the contents of overlay.js
   ```
   - `mode: 'page1'`: first N tiles in page order, ads and modules tagged. Shows how much of the top of the page is bought.
   - `mode: 'organic'`: ads, banners and modules hidden; top N organic only. Shows true organic rank.
   - Both modes can run on the same loaded page. Order can shift between reloads, so take both views from one load when comparing them.
3. Screenshot the tagged page. For a tall result, call `window.__tsxShot(0)`, screenshot, `window.__tsxShot(1)`, screenshot, and so on until it returns `null`; each call scrolls and returns the crop box, so the shots can be cropped and stacked into one image.
4. Read `window.__tsxSummary` and append it as one line to this week's log, e.g. `target-serp-<YYYY-MM-DD>.jsonl`.
5. Look at the screenshot yourself before writing conclusions: item type, pack size, claims on pack, whether the tiles are really the same product type.

If the overlay reports no tiles, Target changed its markup: inspect a product tile, update the `LINK` selector at the top of overlay.js, and rerun.

### Backup: SERP data API

When a browser is not available, or for bulk runs, a Target search results API (for example RedCircle) returns page-1 position, sponsored flag, brand, TCIN, title, price, rating and review count. It does **not** return badges, deals, "bought in last month", in-grid modules or banner ads, and prices can lag the live site. Label any result from it as "from API data" and spot-check key terms in the browser.

## Step 3: Measure

Always say which number you mean:

- **Organic rank:** position among non-sponsored product tiles only.
- **Page position:** position counting ads too.
- Target desktop shows about 24 organic products per page. "Not on page 1" means "not in the top ~24 organic".

Per keyword:

| Metric | Definition |
|---|---|
| Our best organic rank | lowest organic rank among our TCINs, or "not on page 1" |
| Our ad slots / total ad slots | sponsored tiles that are ours / all sponsored tiles on page 1 |
| Share of shelf (page 1) | our tiles (organic + sponsored) / all product tiles in the first N |
| Organic share of top 10 | our tiles in organic 1-10 / 10 |
| Ad holders | who holds sponsored slots 1-3 |
| Above-the-fold bought | sponsored + banner tiles in the first row(s) |
| Badges | Bestseller / Highly rated / New at on ours vs top 10 |
| Demand proxy | "Xk+ bought in last month" on the top tiles |
| Price | our price and unit price vs top-10 median unit price |
| Social proof | our rating and review count vs top-10 median |
| Retailer own brand | presence and rank of Target's private-label items |

Across the keyword set: weighted share of shelf (weight each keyword by its search volume when known), count of keywords where we are top 3 / top 10 / page 1 / absent, and the competitors that appear most often in ad slots and organic top 10.

## Step 4: Compare week over week

Run `python3 compare.py last_week.jsonl this_week.jsonl`. Per keyword it reports best organic rank then and now (up / down / entered / dropped off), our ad slots then and now, new and departed advertisers, and brands entering or leaving the top 10. It warns when the zip changed.

Read movement with care:
- A single snapshot is one moment. Ranks shift between loads; a move of 1-2 positions is noise. Treat a change as real when it holds 2+ weeks or is large (5+ positions, or entering / leaving page 1).
- Cross-check with any daily rank tracker the user has; name which source each number comes from when they differ.
- Note context that explains moves: a deal or Circle offer, a price change, a stockout, a new competitor launch, the brand's ad budget change.

## Step 5: Write the analysis (per keyword group)

1. Heading: `<Group>: "<keyword>" (Target, <date>, zip <zip>, clean session)`.
2. Page-1 image, then organic image.
3. **Ranks:** our best organic rank per TCIN (or not on page 1), our ad slots / total, who holds ad slots 1-3. Week-over-week change.
4. **What wins here:** item type and format of the top 10 ("8 of 10 are bars"), median unit price vs ours, median review count and rating vs ours, repeating brands, private-label presence, badges.
5. **Gaps vs us:** claims on pack or in title we lack, item type mismatch (Target ranks by expected item type for the query; a product in a different item type rarely ranks), unit price, review count, missing badge.
6. **Ads read:** is the page bought (ads crowd the top row)? Which competitors spend? Does our ad show? If the user has ads data, tie the keyword to its campaign, bid and daily spend.
7. **Proposals**, each with the metric that would prove it at the next check:
   - Ads: raise / hold / cut on this keyword, which TCIN to advertise.
   - Listing: title words, attributes, item type.
   - Content: image claims, pack callouts.
   - Price / promo: unit price gap, a deal to test.

Close with a summary table across all keywords:

| Keyword | Best organic (last -> now) | Our ads / total | Share of shelf | Slot-1 ad holder | Top competitor organic | Notes |
|---|---|---|---|---|---|---|

## Guardrails

- Read-only. Never add to cart, sign in, or change anything on Target. Ad, price or listing changes are proposals; the user decides and applies them.
- Clean profile only; never the user's personal signed-in browser profile.
- Do not bypass bot protection. If Target challenges the session, stop, wait, and resume at a slower pace, or use the API backup.
- Never copy competitor images or copy into the user's listings. Screenshots are for internal analysis.
- Store snapshots and logs in the user's own folder; do not publish them without the user's yes.

## Checklist

- [ ] Clean profile, cookies cleared, zip and store noted and unchanged from last week.
- [ ] Same keyword list as last week (additions at the end).
- [ ] Both page-1 and organic views from one load per keyword.
- [ ] Every screenshot looked at before conclusions.
- [ ] Organic rank vs page position named every time.
- [ ] Log line appended per keyword; compare.py run against last week.
- [ ] Moves of 1-2 positions treated as noise unless they persist.
- [ ] Proposals each tied to a metric for the next check.
