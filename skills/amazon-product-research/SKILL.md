---
name: amazon-product-research
description: "Go / no-go research for a new Amazon product or niche: hard gates (restricted category, hazmat, regulated claims, IP, size tier), demand and seasonality, competition and brand concentration, unit economics with break-even ACoS and a target landed cost, review and return mining for differentiation, and a sourcing-ready spec. Works with any research tool (Product Opportunity Explorer, Helium 10, Jungle Scout, Brand Analytics) or manual search-page reads and exports. Use when the user asks 'should we launch X', 'is this a good product', 'score this niche', 'product research', 'niche audit', 'what would we change vs competitors', 'is it worth sourcing', or wants a product spec for suppliers."
---

# Amazon product research (go / no-go)

Decide whether a product idea is worth sourcing, and if yes, hand over a spec a supplier can quote from. Research only: you never contact suppliers, order samples, pay, or create listings. Any outreach (RFQ, sample request) is a draft for the user to send.

## Principles

- **Customer need first, product second.** A niche is a cluster of search terms and products that serve one shopper need. Research the need, then design the product.
- **Kill fast and cheap.** Most ideas should die at the gates (a few minutes of desk research) rather than after a sample order. Expect to kill the large majority of seeds before a full analysis.
- **Numbers or TBD.** Every number has a source: a tool export, a real quote, an Amazon fee page. Missing means `TBD` plus who can get it. A guessed landed cost or a sales estimate from invented conversion is the worst error in this work.
- **Profit is decided before sourcing.** Unit economics on the live fee schedule produce a ceiling landed cost. Sourcing then has a number to hit.
- **Differentiation comes from evidence.** Every "make it better" idea traces to a review theme, a return reason, or an unmet search term. "Better quality" alone is not a differentiator.
- **The score ranks ideas; it does not decide.** Gates and unit economics override any score.

## Decision flow

```
Seed idea
 0. Brief: marketplace, brand fit, price band, size / category limits
 1. Hard gates (desk research)          any FAIL -> no-go, log reason, stop
 2. Demand: volume, 52-week trend, seasonality      weak/fad -> no-go or park
 3. Competition and concentration
 4. Unit economics: fees + target landed cost + ad cost   margin fails -> no-go
 5. Review and return mining -> differentiators
 6. Score + verdict: go / no-go / TBD
 7. go -> sourcing-ready spec (draft RFQ for the user)
```

Run in order. Do not run expensive analysis on an idea that fails a desk gate.

## 1. Hard gates (any FAIL = no-go)

| # | Gate | How to check | Fail if |
|---|---|---|---|
| G1 | Allowed to sell | Amazon restricted / gated category lists; hazmat triggers: lithium batteries, aerosols, flammable liquids, essential oils, pesticide or antimicrobial claims, magnets in kids items | Prohibited; gated with no realistic approval path; hazmat with no budget for dangerous-goods handling |
| G2 | Regulated claims | Children's products (testing + certificate), food contact, supplements, medical or health claims, pesticide claims | Needs testing or approvals the user cannot fund or document |
| G3 | IP risk | Google Patents and the national patent office search for utility and design patents on the leaders' form; trademark search on the generic term | Live patent on the core form; the "generic" term is a registered trademark |
| G4 | Size / weight tier | Product dims and weight vs FBA size tiers | Oversize or heavy where fees eat the margin; fragile with high damage risk |
| G5 | Brand fit | The user's brief | Off-brief category, price band or audience |
| G6 | Data coverage | Do your tools cover this marketplace? | No demand data for the marketplace: verdict TBD, never go |
| G7 | Sourcing exists | Desk search finds 2+ plausible supplier types for the form | Single source, custom tooling far above budget |

Compliance and IP checks are desk screens, not legal advice. Flag doubt as a risk for the user and recommend a specialist; never clear it yourself.

## 2. Demand

1. **Seeds:** 3-5 seed keywords per idea. Too broad (covers 3+ different needs) or a brand name or single-product term: reject the seed.
2. **Volume:** search volume per term from Brand Analytics, Product Opportunity Explorer (POE), or a third-party keyword tool. Note the source; tools disagree, so never add numbers from two tools together.
3. **52-week trend:**
   - Flat or rising: durable demand.
   - Sharp spike then decay: fad. No-go unless the user wants a short play.
   - Strong annual peak: seasonal. Note the peak month. Work back: peak minus (production lead time + freight + inbound check-in + launch ramp). If that date has passed, the verdict says "next season".
4. **Breadth:** count relevant keywords and keyword groups. One giant head term and nothing else is fragile demand.
5. **Never convert search volume to sales with an invented CVR.** Use a tool's unit or order estimate, or mark `TBD`.

POE notes: niche units and clicks count niche search terms only, not total product sales; data refreshes weekly. Use it for direction and concentration, not as a sales total.

## 3. Competition

Read together; one metric never decides.

| Signal | Source | Reads as |
|---|---|---|
| Top 3 / top 5 click and conversion share | POE, search term reports, research tool | High = concentrated. Hard unless leaders have fixable flaws |
| Brand count and concentration | POE Brands tab, page-1 count | One dominant brand (including the retailer's own) = hard |
| Review moat | page-1 median review count and rating | Leaders have 10x what you can earn in 6 months = slow, costly launch |
| Ad pressure | suggested bids, CPC vs price, share of page 1 that is sponsored | High CPC relative to price = expensive launch |
| Launch success | POE launches in last 180 days and successful launches; or new ASINs with traction on page 1 | New entrants winning = door open |
| Listing quality gap | leaders' images, titles, A+ content | Weak listings at the top = beatable on content |
| Price clustering | price spread of the top 10-20 | Tight cluster at the bottom = race to zero. Gap above cluster = premium play |

Rule: a strong competitor with a review-proven flaw is better than a weak niche with no demand.

Manual method (no tool): search each seed on Amazon in a logged-out or private window with a fixed delivery zip, record the top 20 organic results (brand, price, unit price, rating, reviews, badge, sponsored or not), and compute the medians.

## 4. Unit economics (every time, before sourcing)

Pull fees from Amazon's live pricing pages on the day. Never from memory, a blog, or this file.

```
Price (P)
- Referral fee        = P x category rate (check price thresholds and minimum fee)
- FBA fulfillment fee = size-tier fee (+ any surcharge currently in force)
- Storage per unit    = monthly rate x cubic feet x months on hand (estimate until real velocity)
- Returns allowance   = P x expected category return rate
- Landed cost (LC)    = unit cost x (1 + duty %) + freight per unit
= Contribution before ads (CM0)
  Break-even ACoS     = CM0 / P
- Ad cost per unit    = P x planned TACoS
= Contribution after ads (CM1)

Target max landed cost = P - referral - FBA - storage - returns - P x TACoS - target CM1
```

The max landed cost goes to sourcing as the ceiling.

Checks:
- Compare break-even ACoS with the niche's typical ACoS (from a research tool, or suggested bid x expected clicks per order / price). If typical ACoS is above break-even, every ad sale loses money and the launch depends on organic. Flag it.
- Run 3 cases: base, price -10%, landed cost +15%. Report all three.
- Category referral thresholds: some categories charge a lower rate below a price point. A price just above a threshold can cost more than it earns.
- Duties change often. Never hardcode a tariff rate. Use the product's HTS code and the current rate on the quote date, or `TBD`.
- New-seller or new-selection fee incentives: model the steady state without them; list them as upside only. A go must never depend on them.

Launch cash estimate (for the user): first order units x LC + inspection + freight + review program fees (e.g. Vine) + launch ad budget.

## 5. Review and return mining

Goal: a ranked list of fixable flaws and unmet needs.

1. Pick 3-5 leading competitors (high reviews, solid rating; their flaws matter at scale). Use child ASINs, not parents.
2. Read 1-3 star reviews first. 2-3 star reviews explain "what almost worked" and give the best spec language. 4-star complaints show the polish gap.
3. Pull return reasons where available (Voice of the Customer in Seller Central for your own similar products; category feedback tools).
4. Cluster into themes. Per theme record:

| Theme (customer words) | Competitors hit | Mention share | Drives 1-star or returns? | Fix via (spec / packaging / listing / not fixable) | Cost to fix (low / med / high) | Evidence link |
|---|---|---|---|---|---|---|

5. Positive themes are table stakes: the product must match all of them.
6. Search-term gaps: terms with demand where the top results convert poorly are unmet needs.
7. Output: top 3-5 differentiators, each tied to a theme and evidence, plus a must-match list.

Rules: never treat a single review as a trend. Never copy competitor images or text. Describe suspicious review patterns neutrally ("review pattern unusual, check"), never as an accusation.

## 6. Score and verdict

Optional scoring (sort ideas only). Starting thresholds are heuristics; replace with the user's numbers when given:

| Metric | Leaning go | Leaning no-go |
|---|---|---|
| 52-week trend | flat or rising | down > 25% YoY or one spike |
| Top 3 click share | spread out | top 3 take most clicks and have no flaw theme |
| Leader reviews vs your 6-month reach | catchable with a review program + launch plan | leaders have 10x+ what you can earn in 6 months |
| Break-even ACoS vs typical niche ACoS | break-even clearly above | break-even below |
| CM1 base case | positive with room for stress cases | negative, or positive only with incentives |
| Differentiators | 1+ backed by review / return themes | none, or only "cheaper" |

Verdict rules:
- **go:** all gates pass, CM1 positive in base and both stress cases, demand durable, at least one evidence-backed differentiator, ceiling landed cost looks reachable.
- **no-go:** any gate fails, CM1 negative in base case, fad demand, or no differentiator against a concentrated niche.
- **TBD:** a needed input is missing. List exactly what and who gets it.

Write the verdict with the top 3 reasons and top 3 risks, one line each.

## 7. Sourcing-ready spec (go only)

- Product spec: materials, dimensions, weight, variants (colors, sizes, pack counts), packaging.
- Must-fix defects (from section 5), each with an evidence link.
- Must-match features (positive themes).
- Target price, target max landed cost, base and stress margins.
- First order quantity range from the demand estimate (mark as estimate).
- Compliance documents needed: test reports, certificates, safety data sheets, labels.
- Quality plan: pre-shipment inspection. A common default is AQL 2.5 major / 4.0 minor / 0 critical at General Inspection Level II (ISO 2859-1); confirm with the user.
- Seasonality: peak month and latest safe in-stock date.
- RFQ text: a draft for the user to send. Never send it yourself.

When real quotes come back, rerun section 4 with the real landed cost. Above the ceiling: verdict returns to TBD or no-go.

## Output (one page per idea)

Sections in order: Product overview, Demand and seasonality, Keywords and search volume, Competitors, Review pain points and opportunities, Pricing and margin (3 cases), Differentiation, Risks (incl. compliance / IP flags), Sourcing spec (go only), Verdict (go / no-go / TBD + 3 reasons + 3 risks). Every number carries its source or says TBD.

## Checklists

Before a verdict:
- [ ] Marketplace confirmed (never assume US).
- [ ] Gates G1-G7 passed or flagged.
- [ ] Demand: 52-week trend read, seasonality noted, source named.
- [ ] Competition: concentration, review moat, CPC, launches, price cluster read.
- [ ] Unit economics on live fees; base + 2 stress cases; break-even ACoS vs typical ACoS.
- [ ] 3-5 competitors mined; themes ranked; must-match list.
- [ ] Every number sourced or TBD.

Before handoff:
- [ ] Verdict go; spec, must-fix, must-match, ceiling LC, quantity range, compliance docs, QC plan, seasonality.
- [ ] RFQ is a draft only. Launch decision is the user's.

## Anti-patterns

- Falling in love with the product before the gates.
- Calling the score the verdict.
- Sales estimates from search volume x an invented CVR.
- Fees from memory; hardcoded tariff rates.
- Margin that only works with launch incentives or a lucky price.
- "Better quality" with no review theme behind it.
- Copying competitor images, copy or a patented form.
- Ignoring seasonality: a summer-peak product sourced in May misses the season.
- Contacting a supplier "just to ask a price" without the user's yes.
