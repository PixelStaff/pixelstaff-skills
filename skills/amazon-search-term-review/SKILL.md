---
name: amazon-search-term-review
description: "Weekly Amazon Sponsored Products search term review. Harvests converting customer search terms into exact-match targets, negates wasted spend, and checks every move against break-even ACoS, keyword groups and organic rank. Works from a retail media MCP or a search term report export (CSV). Use when the user asks for a search term review, search term harvest, keyword harvesting, negative keywords, wasted spend cleanup, n-gram analysis, 'which terms should go to exact', 'what should I negate', or a weekly Amazon PPC cleanup."
---

# Amazon search term review

A weekly pass over the Sponsored Products (SP) search term report. Two outputs:

1. **Harvest list:** customer search terms that convert, promoted to their own exact-match target.
2. **Negation list:** terms that spend without converting, blocked so the money goes elsewhere.

Every item is judged against the product's unit economics, its keyword group and its organic rank. ACoS alone never decides.

## Guardrails

- Read-only until the user says yes. Present the full harvest and negation lists, with the exact change per row (campaign, ad group, match type, bid), then wait for an explicit yes. One yes covers only the list shown.
- Negatives are effectively permanent in practice (nobody revisits them). Prefer under-negating to over-negating.
- If the user's tool has a preview or dry-run mode for writes, always use it first and show the preview.
- Never negate a term the user is deliberately pushing for organic rank, a branded term, or a term with rising demand (see "Never negate" below).
- Max about 10-20 changes per account per week unless the user asks for a bulk cleanup. Bulk changes are hard to read back and hard to undo.

## Inputs

| Input | Where from | Needed for |
|---|---|---|
| SP search term report, last 30-60 days (spend, clicks, orders, sales per term per campaign/ad group/targeting) | retail media MCP such as PixelStaff Retail Media, or Amazon Ads console export (Reports > Sponsored Products > Search term) | everything |
| Price, COGS, Amazon fees per ASIN | the user, or their accounting / profit tool | break-even ACoS |
| Target ACoS per product or keyword group | the user | thresholds |
| Current targets and existing negatives per campaign | MCP or bulk file export | avoid duplicates |
| Organic rank for the top terms (optional, strongly preferred) | a rank tracker, Brand Analytics, or a manual search snapshot | rank guard |
| Search Query Performance (SQP) or Brand Analytics (optional) | Seller Central / Vendor Central (brand-registered) | demand + share reads |

If COGS or target ACoS is missing, ask. Do not guess a margin. Without it, label every ACoS verdict "provisional".

## Step 0: Unit economics (do this first, every time)

```
Break-even ACoS = (price - COGS - referral fee - FBA fee - other variable cost) / price
Target ACoS (profit terms) = break-even ACoS x 0.6 to 0.7, or the user's own target
Target ACoS (rank terms)   = up to break-even, and up to ~1.5x break-even only as a named, time-boxed choice
Expected clicks per order  = 1 / CVR   (use the product's own trailing 60-90 day SP CVR)
Break-even CPC             = price x break-even ACoS x CVR
```

Worked example: price $30, COGS $7.50, fees $10.50, other $1.00. Contribution before ads $11.00. Break-even ACoS = 36.7%. Profit target ~24-26%. At CVR 10%, expected clicks per order = 10, break-even CPC = $30 x 0.367 x 0.10 = $1.10.

## Step 1: Set the window and clean the data

- Use full days ending **at least 7 days ago** for the "no orders" judgement (14 days for vendors and for Sponsored Brands / Display). Sales keep arriving inside the attribution window, so recent terms look worse than they are.
- Window: 30 days for normal accounts, 60-90 days for low-volume accounts. For low volume, lengthen the window. Never lower the thresholds.
- Drop ASIN-shaped search terms (they come from product targeting and auto close/loose/substitute matching) into a separate "product targets" list. Judge them the same way, but harvest them as ASIN product targets, not keywords.
- Aggregate each term across campaigns first (total spend, clicks, orders, sales, ACoS), then keep the per-campaign rows for the actual change.

## Step 2: Group before you judge

- Put each term into a **keyword group**: terms that express the same shopper need, usually sharing a 2-word root ("protein bars", "dog harness", "hand wipes"). Keep a short list of groups per product.
- Decide each group's **objective** before reading single terms:
  - **Rank:** a term the product can realistically win organically (real demand, competitive conversion, organic currently page 1-3). Spend here buys sales velocity that lifts organic rank. ACoS up to break-even is expected.
  - **Profit:** everything else. Buy orders at target ACoS.
- Roll term spend up to the group. A group with healthy total ACoS and a few weak terms needs a few negatives. A group that loses money everywhere is a group-level question (bids, listing, relevance), not a negation exercise.
- Terms that fit no group are either new groups (if they convert) or irrelevance (negate).

## Step 3: Harvest (promote winners to exact)

A term is a harvest candidate when all hold:

| Test | Profit group | Rank group candidate |
|---|---|---|
| Orders in window | >= 2 (>= 1 for a cheap test) | >= 5 |
| Clicks | >= 3 | >= 10 |
| ACoS | <= target ACoS | <= break-even |
| Relevant to the advertised ASIN | yes | yes |
| Already an exact target somewhere | no | no |

For each harvested term:

1. Add it as an **exact** keyword in the group's exact (or single-keyword) campaign. Starting bid: the term's average CPC in the source campaign, capped at break-even CPC. On rank terms you may start at break-even CPC.
2. Add it as a **negative exact** in the source campaign (auto, broad, phrase). Without this, the source and the new target compete and you cannot read either.
3. One home per term: a term lives as a positive in exactly one campaign.
4. Note the check date: read the new target after 14 days and 20+ clicks.

Also harvest **ASIN search terms** that convert into product-targeting campaigns (competitor conquest or own-catalog defense), using the same thresholds.

Structure guidance when deciding where harvested terms go:
- Shallow demand (a few terms carry the group): single-keyword exact campaigns.
- Deep demand (many relevant terms): broad carries reach, exact holds the proven winners.
- Prefer broad over phrase for discovery; phrase adds little control broad lacks. Keep auto and product targeting a small share of spend (auto for discovery, PT for defense or a clear conquest).
- Fewer, fatter targets beat many thin ones. A target needs ~20 clicks before its bid means anything.

## Step 4: Negate (stop waste)

Candidate rules (use the strictest that fits):

| Situation | Rule | Match type |
|---|---|---|
| Clearly irrelevant (wrong product, size, use, competitor's brand the user does not want to conquest) | any click count | negative exact (or phrase for a bad root) |
| Zero orders, relevant-looking | clicks >= max(20, 2 x expected clicks per order) | negative exact |
| Has orders but ACoS far above target | ACoS > 2x target with >= 20 clicks | do not negate first; lower the bid or isolate the term; negate only if it keeps bleeding next review |
| A word that bleeds across many terms (n-gram) | the 1-2 word fragment has >= 50 clicks across >= 3 terms with 0 orders, and the word does not belong to a group you want | negative phrase on the fragment |

Example: CVR 10%, expected clicks per order 10, so negate a relevant zero-order term at 20+ clicks. At CVR 4%, expected is 25, so wait for 50 clicks.

### Never negate

- Terms in a rank group the user is actively pushing, whatever the ACoS (unless the review has already concluded the push failed on conversion).
- Branded terms (own brand). Branded spend is defense; manage it with bids, not negatives.
- Terms whose search volume is rising (check Brand Analytics / SQP or a demand tool).
- Terms whose clicks all fall inside the last 7-14 days (attribution lag).
- Terms with too few clicks to judge. "No data" is not "bad".

Prefer negative exact. Use negative phrase only for roots that are clearly wrong for the product, and check the phrase does not also block good terms (search the report for every term containing the fragment before proposing).

## Step 5: N-gram pass

Split every search term into 1-grams and 2-grams. Sum spend, clicks, orders and sales per gram across all terms.

- High spend, zero or very low orders, and the word does not belong to a wanted group: negative phrase candidate.
- High conversion gram with no dedicated target: a new keyword group or broad target candidate.
- Check rank first: a gram that runs above target ACoS inside a rank push may be working as intended.

## Step 6: Wasted spend ratio (campaign-level sanity check)

```
Wasted spend ratio = campaign ACoS / ACoS of only the terms that produced sales
```

1.0 = no waste. 1.5-2.0 = acceptable. Above 2.0 = the campaign spends heavily on non-converting terms. Negatives alone do not fix a ratio above 2, because the campaign then spends its budget on other terms; pair negatives with a budget or bid throttle on that campaign, or move budget to campaigns that convert. A rank campaign mid-push can sit above 2 for a while; judge it after the push settles.

## Step 7: Organic rank interplay

Read organic rank for the top 10-20 terms by spend before finalising:

- **We rank organic 1-3 for 5+ days and still pay heavily on the exact term:** paying for sales we may get anyway. Do not negate. Propose a 14-day turn-off test on that exact term only, unless competitors' sponsored results sit above our organic listing, it is our brand term under attack, or a deal makes the term worth defending this week. Stop rule: organic rank drops 3+ spots for 3 days, or the term's total purchases fall more than ~10%; then turn paid back on at the last setting.
- **We rank page 2-3, term converts at or above market:** this is a rank candidate. Harvest to exact and weight top of search; do not trim it on ACoS.
- **Unranked and not converting:** relevance or indexing problem. Check the term is in the title/backend keywords before spending more.
- **Organic orders estimate** for a term = total purchases (SQP) minus ad orders over the same weeks. It is an estimate (attribution differs) and can come out negative. Read its trend, not one week.

Competitor brand terms: advise against targeting other brands' names unless the user runs a deliberate, capped conquest test. Show the spend, orders and ACoS on them and propose negatives in broad and auto.

## Output format

Start with one summary line: window, total spend, spend on zero-order terms (and %), wasted spend ratio for the account, harvest count, negation count, estimated weekly saving.

Then:

**Harvest**

| Term | Group / objective | Clicks | Orders | ACoS | Avg CPC | From (campaign / match) | To (campaign, exact) | Start bid | Negate in source |
|---|---|---|---|---|---|---|---|---|---|

**Negate**

| Term or n-gram | Clicks | Spend | Orders | Reason (irrelevant / zero orders past N clicks / n-gram) | Campaign(s) | Match type |
|---|---|---|---|---|---|---|

**Kept on purpose** (not negated): term, why (rank push, branded, rising demand, attribution lag, too few clicks).

**Organic top 3 still paid:** term, rank (days held), weekly ad spend, ad orders, organic orders estimate, proposed test or why ads stay.

**Open questions:** missing COGS, missing rank data, campaigns with no clear group.

Close with: "Reply yes to apply the harvest list, the negation list, or both." Apply nothing until then. After applying, read the targets and negatives back and report what is live.

## Weekly checklist

- [ ] Break-even and target ACoS known (or flagged provisional).
- [ ] Window ends 7+ days ago for zero-order calls (14 for vendors, SB, SD).
- [ ] Terms grouped; group objective set before term verdicts.
- [ ] Harvest: thresholds met, negative exact added in source, one home per term.
- [ ] Negations: thresholds met, none on rank / branded / rising / recent terms.
- [ ] N-gram fragments checked against good terms before a negative phrase.
- [ ] Wasted spend ratio read per campaign; budget throttle paired with negatives where > 2.
- [ ] Organic top 3 terms listed with a test or a keep reason.
- [ ] Last week's harvested targets read at 14 days: keep, adjust bid, or pause.

## Anti-patterns

- Negating on ACoS alone, or on the last 7 days of data.
- Harvesting to exact without negating in the source campaign.
- Mass negative phrase on a common word that also appears in winning terms.
- Lowering thresholds because volume is low (lengthen the window instead).
- Negating a term you are pushing for rank because it "looks expensive".
- Building many thin exact targets that never reach 20 clicks.
- Treating an industry-average ACoS as the target. The product's own break-even wins.
