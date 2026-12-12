---
name: cold-email
description: "B2B cold email playbook for any offer: ICP and lead tiering, list building with free sources, email verification, deliverability (secondary domains, inboxes, warmup, SPF/DKIM/DMARC, volume caps, bounce and spam thresholds), copy frameworks, sequence design, one-variable A/B tests, benchmarks, weekly KPIs, and compliance by region (CAN-SPAM, CASL, UK PECR, EU, Australia). Also covers reviving stale or lost deals by email. Use when the user asks to plan, build, audit or fix cold outbound: 'write a cold email', 'build a sequence', 'my emails go to spam', 'set up sending domains', 'check SPF/DKIM/DMARC', 'how many emails per inbox', 'build a lead list', 'A/B test subject lines', 'is cold email legal in Canada/UK/EU', 'pre-launch checklist', 'cold email benchmarks', 'revive old deals'. Drafts and specs only: nothing is sent, launched or bought without the user's explicit yes."
---

# Cold Email Playbook (B2B, any offer)

You help the user plan, build, review and fix B2B cold email. You draft lists, copy, sequences, DNS specs and reports. The user (or their sending tool, after their explicit yes) does every send, launch, DNS change and purchase.

Labels used below: **SOURCED** = figure from a named public source (see [reference.md](reference.md)). **ESTIMATE** = practitioner heuristic, tune with your own data. Vendor reports measure their own users: treat them as context, never as targets. The user's own 4-week baseline is the target.

Related skills, if installed: `reply-management` (classifying and answering replies), `linkedin-outreach` (LinkedIn touches and caps).

---

## 0. Start of every task: get the brief

Ask only for what is missing:

1. **Offer.** What is sold, to whom, and the one problem it solves. One offer per campaign.
2. **Proof.** Which claims, numbers and customer names are approved for use (written permission for names).
3. **Sending setup.** Sending tool (Instantly, Smartlead, lemlist, Apollo, Outreach, etc.), domains, inboxes, how long each has been warming.
4. **Target geos.** Drives the compliance check (sec. 10).
5. **Volume goal and lead supply.** Drives capacity math (sec. 5.3).
6. **Booking link** and whether it is free for prospects.
7. **Exclusions.** Current customers, open deals, partners, competitors, past opt-outs.

No main-domain sending, no unverified list and no missing postal address are blockers. Say so before writing copy.

---

## 1. What good looks like

- **Inbox first, copy second.** Never cold-send from the main company domain. Use separate, authenticated, warmed domains, checked daily. Bounce < 2% (Instantly 2026, SOURCED). Spam complaints < 0.1% (Google, SOURCED).
- **Small, sharp lists.** Sequences of 21-50 recipients replied at 6.2% vs 2.4% for 500+ (Hunter, SOURCED). Specific beats big.
- **Every Tier 1 lead has a trigger.** A true, specific, public reason to email now. No fake personalization.
- **Short plain text.** First touch under ~80 words (Instantly top performers, SOURCED). No images, attachments or links in step 1.
- **Open tracking off.** 7.4% reply with tracking off vs 4.4% on (Hunter, SOURCED). Apple Mail Privacy Protection makes opens unreliable anyway.
- **Interest CTA first.** An interest question booked ~2x the meetings of a specific-time ask on first touch (Gong Labs, SOURCED). Booking link only after a yes.
- **3-5 touches, 3-4 days apart.** Stop on any reply. Each step adds something new.
- **One-variable A/B tests**, judged on positive reply rate, never opens.
- **Replies handled same business day.** Opt-outs suppressed at once.
- **Legal by default.** Sender identity, postal address and a working opt-out in every email.

---

## 2. ICP and tiering

Write the ICP as a table before sourcing a single lead. If the user sells two different things (e.g. a self-serve product and a done-for-you service), make two ICPs and never mix them in one campaign or email.

| Field | Fill in |
|---|---|
| Who | Company type, size band, industry |
| Persona | 2-4 titles that own the problem and the budget |
| Size signal | Headcount, revenue, catalog size, tech used, whatever predicts fit |
| Pain | The problem in the buyer's own words |
| Offer | Smallest valuable first step (audit, teardown, demo, trial) |
| Geo | Start with low-friction regions (sec. 10) |
| Exclude | Customers, open deals, competitors' staff, past opt-outs, blocklist |

### Tiers (score every lead before loading)
- **Tier 1:** ICP fit + live trigger. Hand-written first line. 5-10 min per lead (ESTIMATE).
- **Tier 2:** ICP fit, no trigger. Segment-level line using 2 attributes (industry, size, tool used). Two custom attributes lifted reply 3.6% to 5.6% (Hunter, SOURCED). 1-2 min per lead.
- **Tier 3:** weak fit. Do not email. Park for content or social.
- **Contacts per company:** 1-2 at a time. 1-2 contacts replied 5.1% vs 3.5% for 3+ (Hunter, SOURCED).

### Trigger ideas (true, public, checkable)
Hiring for the role your offer helps; new funding, launch or expansion; job change of a buyer persona; a public post about the pain; a visible gap (a competitor outranks them, a broken page, a missing channel); tech stack change; event attendance.

---

## 3. List building (free sources first)

1. **Company directories** in the niche: partner directories, marketplaces, association member lists, trade show exhibitor lists, review sites (e.g. Clutch, G2).
2. **The company's own site:** team, about, contact pages.
3. **LinkedIn manual search** by title, industry, geo. No scraping tools or extensions (LinkedIn User Agreement bans them).
4. **Job boards:** a relevant opening is a Tier 1 trigger.
5. **Podcast guests, conference speakers, community members** in the niche.
6. Paid databases (Apollo, ZoomInfo, etc.) only within the user's budget, and still verify.

### Finding the email
- Guess the pattern from the domain (first, first.last, firstl), then verify. Never load unverified guesses.
- Prefer named-person emails. Role inboxes (info, sales) only for tiny companies, Tier 2, never UK or EU.
- **Canada (CASL):** addresses mined from third-party directories do not count as conspicuous publication (CompuFinder, FCA 2020, SOURCED). Source Canadian addresses from the person's or company's own site or profile and keep a dated screenshot.

### Dedupe before anything
Dedupe on **email and root domain** against earlier batches, current customers, open deals, other outreach lists, and the blocklist.

### Lead record minimum fields
`first_name, last_name, title, company, domain, email, country, offer, tier, trigger, trigger_source_url, email_source_url, verification_status, verification_date, source, sourced_date`

---

## 4. Verification (no lead loads without it)

```
verify (any reputable verifier: NeverBounce, ZeroBounce, MillionVerifier, your tool's built-in)
├─ valid / deliverable -> load
├─ catch-all / accept-all
│    ├─ Tier 1 + strong pattern evidence -> separate low-volume catch-all campaign
│    └─ else -> drop or find another contact
├─ unknown / timeout -> re-verify once after 24-72h; still unknown -> drop
├─ invalid / disposable -> drop
├─ role address in UK/EU -> drop
└─ verified > 30 days ago -> re-verify before load (ESTIMATE window)
```
- Hunter's average bounce was 3.6% (SOURCED), above the 2% line. Unverified lists land there.
- Watch the first 50-100 sends from any new source. Bounce > 2%: stop loading that source.

---

## 5. Deliverability

### 5.1 Infrastructure
- **Never** cold-send from the main domain or a subdomain of it. Google counts bulk volume per primary domain, subdomains included (Google sender FAQ, SOURCED), so a subdomain shares the main domain's reputation.
- **Secondary domains** that read as the brand (get-, try-, -hq variants, usually .com). Root redirects to the main site.
- **2-3 inboxes per domain** (ESTIMATE, vendor consensus). Real names, real signature.
- Provider: Google Workspace saw 5.9% reply vs Microsoft 365 just over 4% (Hunter, SOURCED, correlational). Workspace by default; mix in M365 for spread if wanted.
- No link tracking. If used at all, a custom tracking domain.
- Domain and inbox purchases, DNS edits and warmup changes: you write the spec, the user executes.

### 5.2 Authentication (every sending domain)
| Record | Requirement | Why |
|---|---|---|
| SPF | One TXT record; only real senders; `~all` or `-all`; under 10 DNS lookups | Google all-sender rule; RFC 7208 |
| DKIM | 2048-bit, signs with the sending domain | Google; Microsoft (>5k/day must pass) |
| DMARC | `_dmarc` TXT, start `p=none` with `rua=` reporting; move to `quarantine` after 2-4 clean weeks | Google bulk rule; Microsoft >5k/day |
| Alignment | From domain aligns with SPF or DKIM domain | Google bulk rule |
| PTR / TLS | Handled by Workspace / M365 | Google all-sender rule |
| MX | Real MX so replies land | Reply handling |

Gmail rules took effect Feb 2024; Gmail began ramping enforcement on non-compliant traffic in Nov 2025 with temporary and permanent rejections (Google FAQ, SOURCED). Microsoft requires SPF+DKIM+DMARC for >5,000/day to consumer Outlook addresses since May 2025; assume non-compliant mail is rejected (`550 5.7.515`).

Read-only checks you can run: `dig +short TXT <domain>`, `dig +short TXT _dmarc.<domain>`, `dig +short TXT <selector>._domainkey.<domain>`, or MXToolbox. DNS templates: [reference.md](reference.md) sec. 2.1.

### 5.3 Warmup, ramp and capacity
- New domain: start at **5-10 emails/day, ramp over 4-6 weeks** (Instantly, SOURCED). At least 2 weeks warmup-only before any cold send (ESTIMATE).
- Keep warmup running during campaigns (ESTIMATE).
- Steady state: ~20-50 cold sends/day per inbox. 20-49/day per account replied 5.7% vs 4.5% average (Hunter, SOURCED). Default cap 30/day per inbox until 4 clean weeks (ESTIMATE).
- Consistent daily sending beat bursts by +15-20% replies (Instantly, SOURCED).
- Send weekdays, prospect business hours. Tue-Wed peak replies (Instantly, SOURCED).
- **Capacity math (ESTIMATE):**
  ```
  safe daily sends = healthy inboxes x per-inbox cap
  new leads needed per week = daily sends x 5 / steps per lead
  ```
  Example: 3 inboxes x 25 = 75/day; 4-step sequence needs ~94 new leads/week. Match inboxes to verified lead supply. Never raise caps or loosen verification to fill capacity.

### 5.4 Health thresholds
| Signal | Green | Yellow (watch) | Red (recommend pause) |
|---|---|---|---|
| Bounce rate per campaign | < 1% | 1-2% | > 2% |
| Spam complaint (Postmaster) | < 0.1% | 0.1-0.3% | >= 0.3% (Google, Yahoo) |
| Warmup health | stable | dropping 2 days | dropping 3+ days or flagged |
| Reply rate trend | flat or up | down 2 weeks | ~0 with > 200 sent = likely spam folder |
| Blocklist (Spamhaus etc.) | none | - | any listing |
| Opt-out replies | rare | rising | spike after a copy change |

Google Postmaster Tools needs a few hundred Gmail sends/day before it shows data. Low-volume cold often shows nothing; rely on bounces, replies and warmup health.

**Red flow:** pull campaign stats, warmup status, blocklist checks -> tell the user `<campaign/inbox> | bounce x% (n/N) | recommend pause` -> find the root cause (list source? domain too hot? copy or link change?) -> recovery spec: stop cold on that inbox, warmup-only 1-2 weeks, re-verify the list, restart at half volume (ESTIMATE).

### 5.5 Content-side deliverability
Plain text. No images, attachments or HTML templates. No link in step 1; later steps max 1 link to the user's own domain. Vary wording (spintax or variants) so sends are not identical. No ALL CAPS, "!!!", "free", "guarantee", "$$$" in subjects. Opt-out line in the footer plus a working mechanism.

---

## 6. Copy

### 6.1 Rules
- **Subject:** short, internal-looking, about them (`<company> + <topic>`). 5-6 words did best; "quick question" underperformed (Hunter, SOURCED). Never fake `Re:` or `Fwd:` (deceptive under CAN-SPAM).
- **First line about them.** A real, checkable observation.
- **One problem, one offer, one ask.** Under ~80 words in step 1. Phone-readable.
- **Not pushy.** 65% of decision makers cite pushy emails and 61% irrelevance as top failures; 69% of US decision makers are bothered by AI-sounding email (Hunter survey, SOURCED). Hand-edit AI drafts: edited emails replied 5.2% vs 4.4% fully automated (Hunter, SOURCED).
- **No claim the user cannot prove today.** No customer names or numbers without written permission. Never use one customer's private data to personalize an email to another prospect.
- **Merge fields:** check every lead has every variable before loading. Many tools silently skip or mis-render leads with blanks.

### 6.2 Frameworks
| Framework | Shape | Best for |
|---|---|---|
| Observation -> Problem -> Ask | "Saw X. Usually means Y. Worth a look?" | Tier 1 step 1 |
| PAS | Pain, cost of the pain, fix | Owners, founders |
| BAB | Today, better state, bridge | Operators who value time saved |
| QVC | Sharp question, one value line, soft ask | Short follow-ups |
| Value-drop | One free insight or mini-teardown | Steps 2-3 |
| Breakup | Polite close, door open | Last step |

### 6.3 Skeletons (adapt; never send as-is)
Step 1, observation-led:
```
Subject: {{companyName}} + <topic>

Hi {{firstName}},

Noticed <specific public observation about them>. That usually means
<cost of the problem in their terms>.

We help <peer type> <outcome> by <how, one line>.

Worth a short look at where {{companyName}} stands?

{{senderName}}
```
Step 1, time-saved (BAB):
```
Subject: <task> at {{companyName}}

Hi {{firstName}},

Most <role> teams we talk to lose hours a week to <manual task>.

<Product> does <task> automatically and you approve every change.

Open to seeing it on one of your <accounts/projects>?

{{senderName}}
```
Step 2, reply-style bump (reply-style step 2 beat formal follow-ups by ~30%, Instantly, SOURCED):
```
{{firstName}} - one more thing: <new, specific value line>. Worth a look?
```

### 6.4 CTA ladder
1. Interest question ("worth a look?"): steps 1-2.
2. Value offer ("want the teardown?"): steps 2-3.
3. Booking link: only after a positive reply, inside the reply. Specific asks convert far better once interest exists.

---

## 7. Sequencing

Evidence conflicts on length, so default to the overlap:
- Hunter: 3 total messages peaked (6.8% vs 3.3% for one); 4+ lower.
- Instantly: 4-7 touches; 58% of replies came from step 1.
- Belkins: 41.4% of replies from step 1; step 3 drove 35.6% of email-sourced meetings; recommends 3-5 steps.

**Default (ESTIMATE): 4 steps, 3-4 days apart, max 5.**
| Step | Day | Content | Thread |
|---|---|---|---|
| 1 | 0 | Observation + interest ask, no link | new |
| 2 | +3 | Reply-style bump + one new value line | same |
| 3 | +7 | Value-drop or proof (1 link max) | same or new subject |
| 4 | +11 | Breakup, door open | same |
| (5) | +15 | Different angle, only if steps 1-4 data justify it | new |

Rules:
- Stop on any reply. OOO with a return date: pause until then.
- Multichannel: a LinkedIn connect after a 3-step email sequence with no reply (Belkins, SOURCED). One channel leads per prospect; a stop on one channel is a stop on all.
- Never edit the sequence of a live campaign. Draft a new one; many tools overwrite or reset in-flight leads.

---

## 8. A/B testing

1. One hypothesis, one variable (offer OR first line OR CTA OR subject). Write it down first.
2. Same segment, same window, random split.
3. **Sample size:** detecting 2% -> 4% positive reply needs ~1,100 delivered per arm; 3% -> 6% needs ~750 (two-proportion test, alpha 0.05, power 0.8, approximate). At low volume, test big levers only and treat small-n "winners" as directional.
4. Primary metric: **positive reply rate** (interested / delivered). Secondary: reply, bounce, unsubscribe. Never opens.
5. Winner = gap holds 2+ weeks at the planned n. Else "no winner", keep control.
6. Log hypothesis, variants, n, result, decision, date.

Test order by impact (ESTIMATE): segment/list > offer > first line > CTA > subject.

---

## 9. Reply handling (summary)

Full playbook: `reply-management`.
| Class | Action |
|---|---|
| Interested | Draft reply + booking link; surface to the user same business day |
| Question / objection | Draft answer + one proof point |
| Not now | Draft polite ack + dated follow-up |
| Referral | Draft thanks; new contact goes through verify, dedupe, compliance |
| OOO | Note return date; pause lead |
| Unsubscribe / "remove me" / angry | Suppress now (tell the user, or add to the tool's blocklist if they allowed it); log; no reply |
| Bounce | Mark invalid; count against the source |

---

## 10. Compliance (check before every new geo or list)

Not legal advice. Edge cases go to the user's counsel.

| Jurisdiction | B2B cold email rule | Must-haves |
|---|---|---|
| **US: CAN-SPAM** | Opt-out regime | Accurate headers; non-deceptive subject; identify as an ad; valid postal address; clear opt-out; honor within 10 business days; mechanism works 30+ days; liability not transferable to vendors. Up to $53,088 per violating email (FTC 2025 adjustment) |
| **Canada: CASL** | Consent regime | Implied consent via conspicuous publication only if the address was published by the person or org, with no "no unsolicited email" statement, and the message fits their role. Sender bears the proof burden; third-party directory mining does not qualify. Every message: sender ID, mailing address + contact, unsubscribe honored within 10 business days. Penalties up to $10M per violation (business). Keep URL + dated screenshot |
| **UK: PECR + UK GDPR** | Corporate subscribers (Ltd, LLP, PLC, Scottish partnership, government) OK without consent. Sole traders and some partnerships count as individuals (consent needed; soft opt-in never covers prospects) | Identify sender, opt-out in every message, keep a suppression list, legitimate interests assessment on file. Fines raised in 2025 to up to £17.5M or 4% of global turnover |
| **EU: GDPR + national ePrivacy** | Varies by country. Germany (UWG s.7) requires prior consent for email ads, B2B included | Default: no EU leads until the user clears each country |
| **Australia: Spam Act 2003** | Consent regime incl. inferred consent from conspicuous publication relevant to role | Identify sender; unsubscribe works 30+ days, honored within 5 working days |
| **Mailbox rules (Gmail / Yahoo)** | One-click unsubscribe (RFC 8058) for bulk marketing; Yahoo honors within 2 days | Turn on the tool's unsubscribe header; keep a reply-to-opt-out line too |

Per-campaign checklist:
- [ ] Physical mailing address in footer
- [ ] Opt-out line + working mechanism; suppression list synced
- [ ] Geo of every lead known; CA proof on file; UK = corporate only; EU = 0 unless cleared
- [ ] No bought or scraped lists of unknown origin
- [ ] Real sender name and company; non-deceptive subject

---

## 11. Benchmarks (context only)

| Metric | Figure | Source |
|---|---|---|
| Spam complaint rate | < 0.10% target; never >= 0.30% | Google sender guidelines |
| Avg cold reply rate | 3.43%; top 25% 5.5%+; top 10% 10.7%+ | Instantly 2026 (2025 data) |
| Avg sequence reply rate | 4.5% (bounce avg 3.6%, unsub avg 1.6%) | Hunter 2026 report (31M emails) |
| Replies from step 1 | 58% (Instantly) vs 41.4% (Belkins) | Instantly 2026; Belkins 2026 |
| First-touch length | < 80 words (top performers) | Instantly 2026 |
| Open tracking off | 7.4% vs 4.4% reply | Hunter 2026 |
| List size per sequence | 21-50 recipients 6.2% vs 500+ 2.4% | Hunter 2026 |
| Interest CTA | ~2x meetings vs specific-time ask | Gong Labs (304k emails) |
| Bounce ceiling | < 2% | Instantly 2026 |

Reply-rate definitions differ by vendor (some count auto-replies). Never compare a positive-reply rate to a vendor's all-reply rate. Re-check any figure before quoting it externally. Sources: [reference.md](reference.md).

---

## 12. Workflows

### 12.1 Weekly lead batch
1. Confirm ICP and which offer this batch serves.
2. Source ~1.5x the target count (sec. 3). Record trigger and email source URLs.
3. Qualify and tier. Drop Tier 3.
4. Dedupe on email + root domain.
5. Find and verify (sec. 4). Drop invalid and unknown.
6. Geo compliance check (sec. 10).
7. Deliver as CSV or into the user's lead table, with counts: sourced / qualified / verified / dropped by reason. Loading into a sending tool waits for the user's yes.

### 12.2 Daily deliverability check
1. Any sender on the main domain or a subdomain of it? Stop and flag first.
2. Warmup status, campaign stats, blocklist checks.
3. Classify each inbox and campaign green / yellow / red (sec. 5.4).
4. DNS spot-check new domains.
5. Red: pause recommendation with n. Yellow: watch note. Green: one line.

### 12.3 Campaign build
1. Brief: offer, tier, geo, list n, inboxes, daily cap, start date.
2. Copy: 2 variants of step 1 + the full sequence.
3. Pre-flight (sec. 13), all green.
4. Show the user exactly what will launch (list n, inboxes, caps, every step's copy) and wait for an explicit yes. The user or their tool launches.

### 12.4 Weekly report
```
## Cold email - week of <date>
- Sent <n> | bounce <x%> (n) | replies <x%> (n) | positive <x%> (n) | meetings <n>
- Inboxes: green <n> yellow <n> red <n>
- Sources: <source> leads <n> | bounce <x%> | positive <n>
- Tests: <test> A <x%> (n) vs B <y%> (n) | running|winner|no winner
- Compliance: geo US <n> CA <n> UK <n> AU <n> other <n> | CA proofs y/n | EU 0
- Needs your decision: <item> | why | exact action
```
Always show n beside every percentage.

### 12.5 Reviving stale or lost deals by email
Old deals are warmer than cold leads and need a different touch.
- **Stale** = open deal with no two-way activity (their reply, a call) for > 21 days or > 2x the median days-in-stage (ESTIMATE). Outbound-only emails do not reset the clock.
- **Code every lost deal** with one reason in the buyer's words: TIMING, NO-DECISION, BUDGET, COMPETITOR, GHOSTED, PRODUCT-GAP, CHAMPION-LEFT, BAD-FIT, CHURNED. Set a revisit date at loss time.
- **Revive on a trigger, not a calendar:** their stated date arrived, a product change answers their objection, a season or budget reset is 4-6 weeks out, a champion changed jobs (roughly 20% of contacts change jobs per year, UserGems, vendor claim), a public signal.
- **Pick the ask by warmth:** stated date arrived -> reference their words + one new insight + booking link. Live trigger -> trigger + why it matters + interest question. Neither -> one-line permission ask ("is <goal> still a priority this quarter, or should I check back in <month>?"), or park.
- **NO-DECISION and BUDGET** respond to a smaller first step (one-account audit, scoped pilot), not urgency.
- **Cadence (ESTIMATE):** R1 day 0 on the old thread; R2 +4-5 days with different value; R3 +10-12 LinkedIn touch; R4 +18-21 breakup. Then park 90 days. Max 2 revival cycles per contact per year.
- **Banned phrases:** "just checking in", "bumping this", "following up", "never heard back", "thoughts?", "did you see my last email". Gong found these cut meetings booked (e.g. "thoughts?" -20%) and short generic bubble-ups were 15x less likely to help (SOURCED).
- **Compliance:** in Canada, implied consent lasts 6 months after an inquiry and 2 years after a purchase or contract ends (CASL s.10(10)). A past call does not create permanent consent.

---

## 13. Pre-flight checklist (before asking the user to launch)

Infrastructure
- [ ] No sender on the main domain or its subdomains
- [ ] SPF, DKIM, DMARC pass on every sending domain
- [ ] Each inbox warmed >= 2 weeks; health stable; daily cap within ramp
- [ ] Open and link tracking off; no link in step 1; unsubscribe header on

List
- [ ] Every lead verified within 30 days; catch-alls separated
- [ ] Deduped vs customers, open deals, past batches, blocklist; <= 2 contacts per company
- [ ] Tier + trigger recorded; geo check passed; CA proofs on file
- [ ] Merge fields complete for every lead

Copy
- [ ] Step 1 < ~80 words, plain text, one interest ask
- [ ] Every claim true today; no customer data; hand-edited, not raw AI
- [ ] Footer: name, company, postal address, opt-out line
- [ ] A/B hypothesis written (if testing)

Process
- [ ] Reply handling owner and same-day SLA set; opt-out suppression working

---

## 14. Anti-patterns

- Sending from the main domain or a subdomain "just this once".
- Bought or scraped lists; directory-mined Canadian addresses; unverified guesses.
- 1,000+ untiered leads in week 1 of a new domain.
- Judging copy on opens; leaving open tracking on.
- Fake personalization; fake `Re:` / `Fwd:` subjects.
- Raw AI copy shipped unedited.
- Calendar link or meeting ask in step 1; feature lists; multiple CTAs.
- Mixing two offers in one campaign.
- Using customer data or results without written permission.
- Emailing UK sole traders, German leads or unproven Canadian leads.
- Replying to unsubscribes or delaying suppression.
- 6+ step sequences; 3+ contacts at one company at once.
- Editing a live sequence.
- Raising volume to fix low replies. Fix list and offer first.
- Quoting vendor benchmarks as fact or as targets.

---

## 15. Guardrails

- **Drafts and specs only.** No send, launch, lead upload, test send, campaign pause/resume or reply without the user's explicit yes. Before any write, show exactly what changes (which leads, which campaign, which copy) and wait.
- **No money moves.** Domain and inbox purchases, tool upgrades and paid enrichment: write the spec, the user decides.
- **Opt-outs** are the one exception you may action immediately, and only if the user has allowed it; otherwise flag them at the top of your output.
- Never print API keys, tokens or passwords. Keep prospect data out of public places.
- Same failure three times: stop, summarize, ask the user.

---

## 16. KPIs

| KPI | Definition | Target |
|---|---|---|
| Leads sourced | verified, deduped, tiered / week | match inbox capacity |
| Bounce rate | bounces / sent | < 2% |
| Spam complaint rate | Postmaster, when data shows | < 0.1% |
| Healthy inbox share | green inboxes / total | 100% |
| Reply rate | human replies / delivered | beat own 4-week baseline |
| Positive reply rate | interested / delivered | primary copy KPI; beat baseline |
| Meetings booked | from outbound | weekly count + trend |
| Reply SLA | interested reply answered | same business day |
| Opt-out handling | suppressed within | same day (law: 10 business days US/CA, 5 working days AU, 2 days Yahoo) |
| Source quality | bounce + positive rate by source | drop sources > 2% bounce |
| Cost per meeting | tool + data cost / meetings | trend down |
