---
name: amazon-bid-placement-review
description: "Reviews bids, placement multipliers (top of search, rest of search, product pages), budgets and bidding strategy for one Amazon Sponsored Products campaign or keyword group, and proposes the smallest change that moves it toward its goal. Never moves a lever on one signal: reads organic rank, spend and ACoS vs break-even, placement CVR, demand, share and TACoS together first. Use when the user asks to review or optimize bids, placements, top of search modifiers, bidding strategy, budgets, budget capping, 'why is this campaign not spending', 'should I raise top of search', 'is this keyword group working', or a rank push check."
---

# Amazon bid, placement and budget review

Scope: one campaign, one keyword group (a set of campaigns serving one shopper need), or one product's campaigns. For account-wide cleanups, run this per group.

The goal is a short list of proposals, each the smallest change that moves the group toward its objective, backed by five signals read together.

## Guardrails

- Read-only until the user says yes. Every proposal shows: entity, lever, current value, proposed value, the numbers behind it, expected effect, check date, rollback.
- Use preview / dry-run on writes when the tool offers it. One yes covers only the change set shown. After applying, read the values back and report what is live.
- One lever per group per review. Two levers changed together cannot be read apart.
- If campaigns are run by an automated bidding tool or rule engine, a direct bid or placement edit is often overwritten on its next run. Find out first and change the tool's setting (target ACoS, max bid, placement target) instead.

## Inputs

| Input | Source |
|---|---|
| Campaign, keyword and placement performance, 4-8 weeks, weekly | retail media MCP such as PixelStaff Retail Media, or Amazon Ads console exports (Campaign report, Targeting report, Placement report) |
| Current settings: bids, placement modifiers, bidding strategy, daily budget, portfolio caps | MCP, console, or bulk file |
| Budget-out times (hour the campaign ran out) | console "out of budget" indicator / budget report |
| Organic rank for the group's top terms, daily | rank tracker, or manual search snapshots |
| Demand and share: search volume trend, impression / click / purchase share | Brand Analytics, Search Query Performance (brand-registered sellers), or a keyword research tool |
| Total sales per ASIN (for TACoS) | Business Reports / Sales dashboard |
| Price, COGS, fees; target ACoS; group objective (rank or profit) | the user |
| Gates: stock days of supply, Buy Box, listing suppressed, active deal or price change | Seller Central / inventory tool |

Missing objective or target ACoS: ask. Never infer the goal from the data.

## Unit economics

```
Break-even ACoS = (price - COGS - fees - other variable cost) / price
Profit target   = 0.6-0.7 x break-even (or the user's number)
Rank target     = up to break-even; up to ~1.5x break-even only as a named, time-boxed push
Break-even CPC  = price x break-even ACoS x CVR
TACoS           = ad spend / total sales
```

ACoS is the dial; TACoS is the scoreboard. Falling TACoS with flat or rising spend means paid is building organic. Rising TACoS with flat organic means ads are replacing organic orders.

## Data floors (below these, the verdict is "not enough data")

- 20 ad clicks before any bid or placement call, and before using a CVR for break-even CPC.
- 10 clicks on a placement before judging that placement.
- 500 of our impressions before a CTR read.
- 30 of our search query clicks before a CVR-vs-market read.
- 2 weeks of data after the last change before judging that change.
- Ignore ACoS on the last 7 days (14 for vendors, Sponsored Brands, Sponsored Display): attribution is still filling in.

## Step 1: Gates (any fail = no bid or placement change)

- Stock under ~3 weeks of supply: do not push. A stockout mid-push wastes spend and loses rank.
- Lost Buy Box, suppressed listing, broken variation: fix first.
- A price change, coupon or deal inside the window: the window is confounded. Note it, no verdict change.
- A split test or open experiment on the listing: do not touch.
- Recent changes (yours, the user's, an agency's, a tool's): read the change history before blaming or crediting anything.

## Step 2: The five signals (read all, write them in one line)

| # | Signal | Question |
|---|---|---|
| 1 | Organic rank | Where now; 7/14/30-day trend; median across the group's terms |
| 2 | Spend + efficiency | Spend, ACoS vs break-even and target, CVR, CPC trend, budget capped? |
| 3 | Placement | Spend share and CVR / CPC / ACoS per placement: top of search (TOS), rest of search (ROS), product pages (PP) |
| 4 | Demand | Search volume up, flat, down, or seasonal |
| 5 | Share + edge | Impression / click / purchase share; our CVR vs market CVR on the same query |

Evidence line format:
```
<group> | goal <rank|profit> | rank <median> (7d <x>, trend <+/-x>) | demand <up/flat/down>
spend $<x> ACoS <x>% (BE <x>%) | TOS <x>% of spend, CVR <x>% | ROS <x>% | PP <x>%
share imp <x>% clk <x>% purch <x>% | edge CVR <+/-x pp> | TACoS <x>% (4wk trend <+/->) | gates <ok|fail: ...>
```

## Step 3: Verdict per group

| Verdict | When |
|---|---|
| rank working | goal rank; rank trend improving or inside target band; share not falling |
| rank stalled | goal rank; rank moved <= 1 spot for 7+ days while spend ran, or page 2-3 with flat share |
| profit OK | goal profit; ACoS <= target |
| profit over target | goal profit; ACoS > target |
| waste | ACoS high AND rank, demand and share all flat |
| unknown | rank data or a data floor missing. No ACoS verdict; getting the data is the action |

ACoS is never "bad" on its own. High ACoS on a rank group with rank rising is an investment. Low ACoS on a term we already rank top 3 for organically can still be waste.

## Step 4: Find the binding constraint, then the lever

### Share diagnosis (before touching bids)

| Pattern | Means | Lever |
|---|---|---|
| Purchase share > click share | Under-exposed winner | Raise visibility on this group |
| Impression share OK, click share weak | CTR problem: main image, title, price shown | No bid raise. Fix listing |
| Click share OK, purchase share weak | Detail page, price or reviews problem | No bid raise. Fix listing / offer |
| All shares low | Indexing or visibility | Check keyword is in title / backend, then consider a push |
| Shares falling vs a competitor | Competitive pressure | Fight (rank) or redirect to profit: user decides |

### Decision table

| Pattern | Read as | Proposal |
|---|---|---|
| Rank slipping, demand flat, TOS share falling, CPC rising | Competitor pressure on a rank term | Raise max bid or TOS modifier on that group only, one step |
| Rank slipping, demand falling (seasonal) | Market shrink | Hold. Note it |
| Rank slipping + stockout / Buy Box / price jump | Listing problem | No PPC change |
| Organic top 3 for 5+ days, still paying heavily | Buying sales we get anyway | Step down on that exact term: lower bid, or a 14-day off test unless competitor ads sit above our organic listing |
| Bids at max, still not ranking | Max bid is not the constraint, or the term is not winnable | Diagnose conversion and offer before raising again |
| High ACoS, high new-to-brand, rank rising | Investment working | Keep inside the approved budget and time box |
| High ACoS, rank / demand / share flat | Waste | Move the group to profit target, or pause candidate |
| Low ACoS, low impression share, not capped | Under-bid winner | Raise bid or TOS modifier one step |
| Low ACoS, budget capped early | Budget is the limit | Propose a budget raise with cap-out hour and expected extra orders |
| High ACoS + budget capped | Efficiency problem | Never a budget raise. Fix bids / terms first |
| Rank stalled, conversion at or above market | Velocity gap | More TOS share, a deal, or a price move; not lower bids |
| Rank stalled, conversion below market (CVR < 0.7x group or market) | Conversion ceiling | Move to profit, fix the listing. More spend will not fix it |

## Step 5: Placements

Platform facts (re-check Amazon's help pages; they change without dates):
- SP placements: top of search (first page), rest of search, product pages, plus Amazon Business. Modifiers on TOS, ROS and PP go up to +900%.
- Bidding strategies: dynamic down only, dynamic up and down, fixed.
- Dynamic up and down can raise a bid up to 100% (Amazon's own guides have also said +100% TOS / +50% elsewhere). Plan for the worst case: 2x on every placement.
- The placement modifier applies first; dynamic bidding then works on the adjusted bid.

**Multiplier stack:** effective max CPC = base bid x (1 + placement %) x dynamic multiplier (up to 2). Example: $1.00 base, TOS +200%, up and down: up to $1.00 x 3 x 2 = $6.00. Say this in any proposal that touches a TOS modifier, and check it against break-even CPC.

Rules:
1. Never change a placement alone. Read placement CVR, CPC, organic rank and share first.
2. TOS emphasis only when TOS CVR beats ROS / PP on enough clicks AND the term is a rank term or high-margin. Rank is earned at top of search; off-TOS rank spend does little for organic.
3. A rank push should put ~60-70%+ of its spend on TOS. A push at 40% TOS is half a profit campaign.
4. Product pages are often weak for generic keywords but can be strong for product targeting and competitor conquest. Judge per campaign type.
5. Steps of at most ~25 percentage points per review. Skip placements with under 10 clicks.
6. Rule of thumb: raise a placement whose ACoS is under target with real orders; cut one far over target.

## Step 6: Bidding strategy

- **Dynamic down only:** default for most campaigns. Protects against overpaying on weak placements.
- **Dynamic up and down:** only on catch-all or discovery campaigns, or a short rank push where you have checked the multiplier stack against break-even CPC.
- **Fixed:** rarely. Useful for a clean test where you need the exact bid to hold.

List every campaign that breaks the default, with its spend and why it might be intentional.

## Step 7: Budgets

- Amazon can spend up to 100% over a campaign's average daily budget on a given day; the budget averages over the calendar month. One high day is not a bug.
- Report the hour a campaign runs out of budget. A rank campaign that caps at 2 pm loses top of search for the evening.
- Profitable + capped early: propose a raise, with the expected extra orders at current CVR.
- Unprofitable + capped: efficiency problem. Fix bids and terms; never raise budget.
- Under-pacing (not spending the budget): find the cause first (bids below market, targets too narrow, stock, listing) before talking budget.
- Day of week: compare weekday vs weekend spend/day and ACoS over 4+ weeks. If weekends lose money consistently, propose a portfolio or schedule cap for those days.
- Dayparting: propose only where hourly CVR differs clearly with 20+ clicks per hour block, over 2-4+ weeks, and never cut a rank campaign's peak hours.

## Step 8: Rank push time box

A rank push without an exit can spend forever. Each review, check every group with goal rank:

| Check | Fail = park candidate |
|---|---|
| Milestones | not top 20 by fair day 14, not top 10 by fair day 30 |
| Progress | 7-day median rank improved < 3 positions vs 2 weeks ago |
| Economics | ACoS > 2x target for 14 days with no rank-band change (bands 1-3 / 4-10 / 11-20 / 21-40 / 41+) |
| Off page | still unranked after 14 days and 15+ clicks |

Fair-test gate first (a push that never got a fair test has not failed; fix the test):
- Fair days only: bid at market, not budget-capped before evening, in stock.
- TOS share of push spend >= 60%.
- >= 100 clicks or >= 10 orders on the keyword before "can't rank".
- Velocity: our weekly orders on the term should be ~5%+ of the query's weekly purchases. Below that the push is underfunded, not failed.
- Keyword CVR < 0.7x the group's CVR = conversion problem. Park and fix the listing.

Verdicts: working (keep), unfair (fix placement / bid / budget, restart the clock), underfunded (fund it or park on purpose: the user decides), failed (park to profit), conversion (park + listing fix).

## Output

1. Evidence line per group (Step 2 format) and verdict.
2. Proposals, max ~5 per group, ranked by dollars at stake:

| # | Entity | Lever | Current | Proposed | Why (verdict + numbers) | Expected effect | Check date | Rollback |
|---|---|---|---|---|---|---|---|---|

3. **Not doing:** levers considered and rejected, one line each with the reason.
4. **Data gaps:** what was missing and how to get it.

End with "Reply yes to apply proposals #..." and apply nothing until then.

## Checklist before any proposal

- [ ] Group objective and target ACoS from the user, not inferred.
- [ ] Gates pass (stock, Buy Box, deal / price, open tests, recent changes).
- [ ] Five signals read and written in the evidence line.
- [ ] Data floors met; last 7-14 days excluded from ACoS.
- [ ] Binding constraint named; one lever per group.
- [ ] Multiplier stack checked against break-even CPC for any TOS / strategy change.
- [ ] Automated bidder checked: change its setting, not the bid it will overwrite.
- [ ] Expected effect, check date and rollback written.

## Anti-patterns

- "ACoS high, cut the bid." "Rank dropped, raise TOS." Single-signal moves.
- Ranking campaigns by ACoS and cutting the worst before group verdicts and rank are known.
- Raising budget to fix poor efficiency.
- Bidding through a conversion problem.
- Editing bids under an automated bidder that overwrites them hourly.
- Judging on the last 1-14 days of attribution-lagged data.
- Using an industry-average CPC or ACoS as a target.
