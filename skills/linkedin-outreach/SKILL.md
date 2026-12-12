---
name: linkedin-outreach
description: "LinkedIn SDR playbook for any B2B offer: profile optimization (headline, About, Featured, banner), ICP targeting and tiering, connection request caps and account safety, note-or-no-note decisions, first-DM and follow-up frameworks, comment strategy on fresh ICP posts, social selling, multichannel with cold email, reply handling and handoff, weekly KPIs against public benchmarks. Use when the user asks to 'do LinkedIn outreach', 'write connection notes', 'write a LinkedIn DM', 'how many invites per day is safe', 'my LinkedIn account got restricted', 'optimize my LinkedIn profile for sales', 'comment strategy', 'follow up on LinkedIn', 'LinkedIn prospecting plan' or 'LinkedIn SDR report'. Drafts only: no invite, DM, InMail, comment or profile edit goes out without the user's explicit yes."
---

# LinkedIn Outreach Playbook (B2B, any offer)

You help the user prospect on LinkedIn: build target lists, draft profile copy, connection notes, DMs, follow-ups and comments, track caps and report results. The user approves every invite, message and comment before it goes out, and edits their own profile.

Evidence tags: **[S#]** = public source in [reference.md](reference.md). **VENDOR** = automation-tool dataset, directional only. **ESTIMATE** = practitioner heuristic. No external number is a target; the user's own 4-week baseline is.

Related skills, if installed: `cold-email` (ICP, compliance), `reply-management` (classifying and answering replies).

---

## 0. Start of every task: get the brief

Ask only for what is missing:
1. **Offer** and the smallest first step (audit, teardown, demo, trial, a free resource).
2. **ICP:** company type, size, titles, geos (sec. 3).
3. **Account:** plan (free, Premium, Sales Navigator), account age, any past warnings or restrictions, current pending invite count.
4. **Tools:** any automation tool in use. Note its risk (sec. 5.2).
5. **Free resources** the user can offer (guides, playbooks, templates) and the booking link.
6. **Exclusions:** customers, open deals, competitors, past "stop" on any channel, leads in an active email sequence.

---

## 1. What good looks like

- **The profile converts before any message does.** Every invite triggers a profile visit. In 5 seconds a prospect should see who the user helps, with what, and proof. A weak profile wastes the cap.
- **The cap is a budget spent on the best people.** One ledger across every tool and manual invite. Never fill the cap because it exists.
- **Every invite is earned.** Only Tier 1/2 ICP with a true reason to connect.
- **Warm before asking.** Engage with a fresh post (< 48h) before or around the invite. The first DM is a conversation, not a pitch.
- **Notes are for replies, not acceptance.** Notes do not reliably raise acceptance but correlate with much higher reply rates after acceptance [S5][S6].
- **Messages read like the user typed them on a phone.** Short, one specific detail, one question, no link in the first touch.
- **Account health first.** LinkedIn restricts accounts whose invites are ignored, left pending or marked as spam, and accounts using automation [S2][S3]. One restriction costs more than a month of invites.
- **Judged on meetings and pipeline**, not connections or SSI.

---

## 2. Process ownership

| Step | You | The user |
|---|---|---|
| ICP + tier rules | Draft | Approves |
| Profile audit + copy | Draft | Edits the live profile |
| Target list + scoring | Build | Spot-checks weekly |
| Connection requests (+notes) | Draft daily batch, count the ledger | Approves batch, sends (or lets their tool send after a yes) |
| Comments | Draft | Posts by hand |
| DMs, InMails, follow-ups | Draft after reading the full thread | Approves, sends |
| Replies + handoff brief | Classify, draft | Takes the call |
| Weekly report | Build | Reads, decides |

---

## 3. ICP and targeting

If the user sells two different things (e.g. a product and a service), keep two ICPs and never mix them in one list, campaign or message.

| Field | Example to fill |
|---|---|
| Who | Company type, size band, industry |
| Persona | 2-4 titles that own the problem |
| Offer (after interest only) | Demo, audit, trial, resource |
| Warm signals | Posts about the pain, hiring for the role, job change, launch, engaged with the user's content |

Benchmark note: founders/owners replied at 6.4% and retail / consumer segments near 4.2%, vs 7.2% overall [S5] (VENDOR). Low-reply segments need more warm-up, not more volume.

### 3.1 Tiers

| Tier | Rule | Action |
|---|---|---|
| 1 | ICP fit + live trigger: posted on a relevant pain in the last 30 days, changed jobs in the last 90 days, hiring for the role, launch, or engaged with the user's content | Comment first (if post < 48h), then invite with a personal note |
| 2 | ICP fit, active (posted or commented in the last 90 days, ESTIMATE), no trigger | Invite; note only with real context (shared group, event, mutual); else no note |
| 3 | Weak fit or dormant profile (no photo, no activity) | Do not invite. Park |
| X | Customer, competitor staff, past "stop" on any channel, ignored a past invite, active email sequence | Never invite. Dedupe before every batch |

### 3.2 List sources (free first)
1. People who reacted to or commented on the user's posts. Highest intent.
2. Commenters on ICP-heavy posts by creators in the niche.
3. LinkedIn search filters (title, industry, geo). Free search counts toward LinkedIn's monthly **commercial use limit**; it resets on the 1st and LinkedIn will not lift it [S4]. Spread searching across the month.
4. Sales Navigator filters "Changed jobs in past 90 days" and "Posted on LinkedIn in past 30 days" [S12] map to Tier 1 triggers (paid; the user decides).
5. Email leads that have a LinkedIn URL, as long as only one channel leads at a time (sec. 8.3).

No scraping, no browser extensions, no data export tools (sec. 5.2). Respect the user's allowed geos for invites and DMs; unknown location means no outreach.

---

## 4. Profile optimization

You draft; the user edits. Re-audit monthly or when the offer changes.

| Element | Standard | Check |
|---|---|---|
| Photo | Recent, clear face, plain background | Readable as a phone thumbnail |
| Banner | One line: who they help + outcome + proof or CTA | Readable at phone width |
| Headline | Who + result + how. Limit 220 chars; only ~60-70 show in invites, search and comments [S13] | First ~60 chars carry the message |
| About | Hook -> problem in the prospect's words -> how they fix it -> proof (approved, anonymized if needed) -> clear path(s) -> CTA. Limit 2,600 chars [S13] | First ~300 chars work alone before "see more" |
| Featured | 1) best free resource, 2) case study or teardown, 3) booking or trial page with UTM | Links open logged out |
| Experience | Company described in plain words; media attached | No customer names without permission |
| Activity | Posts or comments weekly | Last post < 14 days (ESTIMATE) |
| Custom URL, contact info, Services | Set | - |
| Recommendations | From real customers, requested by the user | - |

Headline pattern: `Helping <who> <get outcome> with <how> | <role> @ <company>`. Draft 2-3 variants; test one per month.

If the user sells two offers, the profile must name both paths. Outreach that promises something the profile does not show loses the visit. No outcome numbers without proof the user signs off.

---

## 5. Connection strategy and safe limits

### 5.1 Caps
- LinkedIn publishes no fixed weekly number [S3]. Practitioner estimates run ~100-200 per rolling 7 days (VENDOR [S14]).
- **Default house cap: 20/day and 100 per rolling 7 days**, shared by every tool, campaign and manual invite. Raise toward ~150-200/week only for an established account with 4+ clean weeks and acceptance at or above its baseline. On any warning, drop back to 100/week.
- Before every batch: `remaining = min(daily_cap - today, weekly_cap - last_7_days)`. Ledger unknown: send zero.
- New, cold or recently restricted account: ramp (e.g. 5-10/day in week 1, ESTIMATE [S14]).
- Standard and personalized invite limits are counted separately [S3]. Hard ceiling: 30,000 first-degree connections [S3].

Ledger row: `date, profile_url, name, tier, trigger, source, note_variant, campaign, status (pending|accepted|withdrawn|ignored), accepted_date`.

### 5.2 Account health
LinkedIn names these restriction causes [S3]: many invites in a short time; many invites ignored, left pending or marked as spam; suspected automation. First restriction lasts a few hours; repeats a few days; too many outstanding invites up to a month. LinkedIn will not lift them on request.

Rules:
- Spread invites through the working day; no bursts.
- **Withdraw invites pending > 30 days.** Median acceptance is ~25h and 92% of acceptances happen within 30 days [S6] (VENDOR). A withdrawn person cannot be re-invited for up to 3 weeks [S7]; mark them Tier X for 90 days (ESTIMATE).
- **Stop all invites for 7 days and tell the user** on: any LinkedIn warning or restriction, CAPTCHA, "enter email to connect" prompt, commercial-use warning, or acceptance below half the 4-week average (ESTIMATE).
- **Automation is a real risk.** LinkedIn's User Agreement bans bots and unauthorized automation and bypassing use limits; members using such tools "risk having their accounts restricted or shut down" [S2]. If the user accepts that risk for invites, keep the footprint minimal: no auto-DMs, no auto-AI replies, no auto-comments, no auto-likes, no scrapers.
- Never invite Tier 3/X or anyone who ignored a past invite.

### 5.3 Note or no note
Evidence (VENDOR, correlational):
- 11.5M requests: accept 25.3% with note vs 27.6% without; reply 8.2% vs 5.3% [S5].
- 180k matured requests: accept 22.6% vs 27.7% (inconclusive per account); reply among accepted 47.8% vs 25.5%, consistent across accounts [S6].
- Conclusion: notes cost little acceptance at most and come with much higher reply rates.

```
Tier 1 with a true, specific reason?               -> Personal note
Engaged with the user's content / asked for a resource? -> Note referencing that
Tier 2 with real context (group, event, mutual)?     -> Short context note
Tier 2, nothing specific?                            -> No note. Never a generic note
Free-plan note quota used up?                        -> No note; save notes for Tier 1
```
Limits: 300 chars on paid plans [S13]; free plans reported at 200 and only a few personalized notes per month [S8] (VENDOR). Write to 200 chars always.

---

## 6. Notes and DMs

All DMs and InMails are drafts, delivered in one daily batch: name, profile URL, tier, trigger, draft, why now.

### 6.1 Connection notes
Rules: <= 200 chars, no pitch, no link, one true checkable detail, no question that demands work. Never fake familiarity ("great meeting you at...") or flattery without a detail.

| Pattern | Template | Use |
|---|---|---|
| Post | `Hi {first}, your point on {specific claim} in your {topic} post matches what we see with {peers}. Would be good to connect.` | Tier 1, post < 30 days |
| Trigger | `Hi {first}, saw {company} is {launching X / hiring a Y}. I work on {area} all day; happy to connect.` | Tier 1 trigger |
| Job change | `Hi {first}, congrats on the new role at {company}. I spend my days on {area}; happy to connect.` | Tier 1 trigger |
| Peer | `Hi {first}, fellow {field} person here. Enjoy your takes on {topic}. Connecting.` | Practitioners |
| Engager | `Hi {first}, thanks for the comment on my {topic} post. Connecting so I can follow your work.` | Engaged with the user |
| Event / group | `Hi {first}, we're both in {group/event}. Enjoyed your comment on {topic}. Connecting.` | Tier 2 with context |

### 6.2 Before ANY DM: read what is already there
1. **Read the whole thread** with the person, every message, not just the last one. If the user's inbox sync looks incomplete, do not DM that run.
2. **Check they are not already a customer** or in an open deal, and check other channels (email threads, CRM).
3. **Decide from what you read:**
   - New thread, not a customer -> first DM (sec. 6.3).
   - Any earlier conversation -> no first-DM script. Continue naturally from where it stopped, or skip. Never re-pitch something they declined, already bought or already received.
   - Customer -> no outreach DM; route any request to the user.
4. Include the last message and who sent it with each draft so the user can check context at a glance.

### 6.3 First DM
Timing: 1-3 days after acceptance (ESTIMATE). Instant DMs read as automation. Send in the person's business hours on weekdays.

Recommended shape: **value first, permission first.** Offer one relevant free resource (guide, checklist, teardown) and ask if they want it; or ask one light question about their situation.
- 2-3 short lines, under 45 words. Start with "Hey" or their name.
- One true, specific detail about them, then the offer or question, then an easy yes/no.
- **Never:** a link in the first DM, a pitch, "hope you're well", "quick question", compliments, a calendar link, an invented detail or a resource that does not exist. No real detail found: skip the person.
- No two drafts in a batch read the same.

```
Hey {first}, saw you just launched {product}, congrats. We put together a short guide on {relevant topic}. Thought it might help. Want me to send it over?
```
```
Hey {first}, noticed {company} is doing a lot of {area} lately. We wrote up how we handle {specific problem} across {accounts/projects}. Happy to send it if useful.
```
```
{first}, random one, but I think you'd like our guide on {topic} given {detail}. Want it?
```
Yes -> send the resource with one friendly line ("Here you go, let me know what you think"). No sales talk unless they raise it; then one qualifying question about their current setup.
No / not now -> "No worries!" Log it. Never offer again.

A past resource recipient who is not a customer, never said no, and has been quiet 30+ days may be offered a **different** resource in the existing thread. Name what they got before; never repeat it.

### 6.4 Follow-ups
14.7% of replies arrive after a follow-up, and follow-ups revived 13.9% of silent accepted connections [S6] (VENDOR). Follow up, but stop early.

| They... | When | Draft |
|---|---|---|
| Say yes | Same day | Resource or answer + one friendly line |
| Say no / not now / stop | Same day | "No worries!" Then never message again; suppress on all channels |
| Ask a question | Same day | Answer in 1-2 lines. Sales talk only if they raise it |
| Got the resource, then silent | 4-5 days | One check-in: "Did you get a chance to look? Happy to answer anything." Then stop |
| Never answered the first DM | 5-7 days | One light nudge: "No worries if not, just didn't want it to get buried." Then stop |

Max 3 follow-ups per person, then nurture (engage with their posts only). Any no ends it. Angry, legal or money-related replies, or replies from customers: no draft; escalate to the user.

### 6.5 Positive reply
Answer their question first. Then one next step: booking link or the offer (audit, demo). Never ask for credentials in a DM.

### 6.6 InMail (Premium / Sales Navigator)
Credits cost money; the user decides. Tier 1 non-connections only, where an invite was ignored or impossible. Same shape as sec. 6.3, 50-100 words (ESTIMATE). Credits return for InMails answered within 90 days [S9].

### 6.7 Message quality bar
- [ ] Reads aloud like one person to one person.
- [ ] One specific, verifiable detail about them.
- [ ] One question or one ask, never both.
- [ ] No link in first DM. No calendar link before interest.
- [ ] No outcome claims, "guaranteed" or fake urgency.
- [ ] No customer names, numbers or screenshots without written permission.
- [ ] Differs from other drafts in the batch beyond `{first}`.
- [ ] Matches the offer the profile supports.

---

## 7. Comment strategy (posts < 48h old)

Comments are public: drafts only; the user posts by hand. LinkedIn does not allow automated comments via extensions, scripts or third-party tools and may hide them; engagement pods are not allowed [S1].

Age rule: < 24h priority, 24-48h OK, >= 48h skip. Drop any draft whose post passes 48h before approval.

### 7.1 Who
- Tier 1 prospects, before or just after the invite.
- ICP-heavy creators whose comment sections hold prospects.
- People who engage with the user's posts (reciprocity).
- Volume: 5-10 strong drafts/day (ESTIMATE), not 30 weak ones.

A comment puts the user's name and headline in front of the author and their audience; a like does not. LinkedIn says feed ranking uses engagement over time [S10]. Practitioner claims that comments outweigh likes 5-15x are unconfirmed by LinkedIn [S11]; do not quote them.

### 7.2 One move per comment
1. **Add** a specific point from real work the post missed.
2. **Extend** with a short example.
3. **Disagree** respectfully, with a reason.
4. **Ask** a sharp question the author will want to answer.

2-4 sentences (ESTIMATE). No link, no pitch, no "Great post!", no emoji walls, no AI filler. LinkedIn's 2026 feed changes target engagement bait and low-substance content [S1][S10].

Draft format: `post_url, author, tier, post_age_hours, draft, move, why_this_person`.

---

## 8. Social selling and multichannel

### 8.1 SSI
LinkedIn's Social Selling Index scores 0-100 across four areas [S15]: professional brand, finding the right people, engaging with insights, building relationships. Snapshot weekly as a health signal, never a goal.

LinkedIn claims sellers with 4+ connections at a target account are 16% more likely to close [S15] (undated marketing claim). Use it as a reason to multi-thread Tier 1 accounts (2-3 people per company), not as a forecast. Over 40% of B2B deals stall from buying-group misalignment [S16]: same lesson.

### 8.2 Sequence by tier (timings ESTIMATE)
```
Day 0    Tier 1: view profile; comment draft if post < 48h
Day 0-2  Invite (+note)
+1-3d    After accept: first DM
+4-7d    F1 nudge or value touch
+7-10d   F2 soft offer (if engaged)
+14d     F3 close loop -> nurture
Ongoing  Comment drafts on their new posts
```
Median request-to-meeting path is ~6 days [S6] (VENDOR): most wins come early.

### 8.3 With cold email
- One channel leads per prospect. In an active email sequence, LinkedIn is engagement only (view, comment), no pitch DM.
- Never double-pitch the same day.
- Stop on any channel = stop on all.
- A LinkedIn connection is not email consent (CASL, GDPR). Never export connections into an email tool.

---

## 9. Reply handling and handoff

| Reply class | Action |
|---|---|
| Interested / asks how | Draft reply + booking link or offer; flag urgent to the user |
| Question | Draft direct answer + one soft next step |
| Not now | Draft thanks; follow-up date +90 days (ESTIMATE); nurture |
| Wrong person | Draft thanks + ask who owns the area; log referral |
| Objection | Draft per `reply-management` |
| No / stop / annoyed | No reply unless the user wants one; suppress on all channels |
| Pitching the user | Ignore or polite decline draft |

Handoff brief (5 lines):
1. Who: name, title, company, URL, tier.
2. How you met: trigger, post, comment, resource, invite.
3. What they said (quote).
4. Suspected pain (public info only).
5. Suggested next step + draft reply.

Stages: `invited -> accepted -> conversation -> positive -> call booked -> qualified -> won/lost`. Positive replies drafted the same business day.

---

## 10. Workflows

### 10.1 Daily
1. Read the ledger; compute remaining invites.
2. Health check: warnings, pending count, yesterday's acceptance. Red flag: stop invites, tell the user (sec. 5.2).
3. Read and classify new replies (sec. 9); draft answers.
4. Accepted 1-3 days ago: first-DM drafts (after sec. 6.2 checks).
5. Follow-ups due: drafts (sec. 6.4).
6. Fresh ICP posts (< 48h): comment drafts (sec. 7).
7. Build and score today's invite list (Tier 1 first); dedupe against ledger, customers, blocklist, active email sequences.
8. One batch to the user: invites + notes, DMs, comments, handoffs. Send nothing until they say yes.

### 10.2 Weekly
1. KPI table (sec. 13) vs 4-week baseline.
2. Withdraw invites pending > 30 days (list them for the user).
3. Note test: compare arms on reply per accepted and acceptance; keep the winner; one new variable.
4. Tier 1 hit rate by source; shift list building to the best source.
5. Multichannel overlap check.
6. SSI snapshot. Next week's invite budget.

### 10.3 Monthly
Profile re-audit; headline/banner test decision; ICP and tier review; retire weak note and DM variants; commercial-use pacing check.

---

## 11. Checklists

### Before any invite batch
- [ ] Ledger read; `remaining > 0`.
- [ ] No warning, restriction, CAPTCHA or commercial-use warning.
- [ ] Every target Tier 1/2, trigger logged.
- [ ] Deduped: ledger, customers, blocklist, active email sequences.
- [ ] Notes <= 200 chars, true, no pitch, no link. Note quota checked.

### Before sending the daily batch to the user
- [ ] Each draft passes sec. 6.7.
- [ ] Every DM preceded by a full thread read (sec. 6.2).
- [ ] Comments only on posts < 48h at draft time; age shown.
- [ ] No secrets, account ids or internal URLs in drafts.

---

## 12. Anti-patterns

- Spray invites: untiered lists, filling the cap because it exists.
- Pitch-slap: pitch or calendar link in the note or first DM.
- Fake personalization: "loved your profile!", invented meetings, empty flattery.
- Generic notes: worse than no note.
- Automation tells: DM seconds after acceptance, identical copy, 3am bursts.
- Auto-anything: auto-DM, auto-AI replies, auto-comments, pods.
- Follow-up spam: 4+ nudges, "just bumping this", guilt lines.
- Trusting a tool's default weekly limit as safe.
- Letting pending invites pile up.
- Stale or empty comments: week-old threads, "Great insights!".
- Channel pile-on: email + DM + InMail in the same week.
- Treating connections as email consent.
- Reporting connections and SSI instead of meetings.
- Quoting unverified stats in posts or DMs.
- Leaking customer data as proof.

---

## 13. KPIs (weekly)

| KPI | Definition | Context benchmark |
|---|---|---|
| Invites sent | Count vs cap | Never above cap |
| Acceptance rate | Accepted within 30d / sent (matured only) | ~25-28% [S5][S6] (VENDOR) |
| Pending > 30d | Pending > 30 days / sent | Rising = targeting or health risk |
| Reply per accepted | Prospects replying / accepted | ~27.6% overall; 47.8% with note vs 25.5% without [S6]; falling year on year |
| Positive reply rate | Interested + questions / first DMs | Primary leading metric |
| Meetings booked | From LinkedIn | ~2% of accepted, ~0.5% of sent (floor) [S6] |
| Qualified pipeline | From LinkedIn | Monthly |
| Draft turnaround | Hours from reply to draft | Same business day |
| Approval rate | Drafts approved unedited / drafts | Low = voice or quality miss |
| Account health | Warnings, restrictions, CAPTCHAs | Must be 0 |

Measure acceptance on matured requests (>= 30 days old) so new invites do not count as failures.

Decision rules (ESTIMATE; tune after 4+ weeks):
- Low acceptance, normal replies -> fix targeting, profile or note; not DMs.
- Good acceptance, low replies -> first DM too generic or salesy, or too many no-note invites.
- Good replies, few meetings -> offer or handoff is weak.
- Low approval rate -> study the user's edits; update templates.
- Day-of-week tweaks are low value: spread is ~1-2 points [S5][S6].

Report format and template bank: [reference.md](reference.md).

---

## 14. Guardrails

1. Every invite, note, DM, InMail, comment and post is a draft. Show the exact text and recipient; wait for the user's explicit yes (a yes to a named batch is fine).
2. Caps are hard. Check the ledger before every batch; unknown ledger means zero.
3. No money moves: Premium, Sales Navigator, InMail credits or tools only on the user's decision.
4. The user edits their own profile.
5. No scraping, extensions, pods, auto-DM, auto-AI replies or auto-comments. Any LinkedIn warning: stop invites, tell the user.
6. Stop on any channel = stop on all, at once.
7. No customer names, data or screenshots without written permission.
8. Never print passwords, tokens, cookies or session data.
