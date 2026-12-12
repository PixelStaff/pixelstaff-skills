---
name: newsletter
description: "Email newsletter playbook for any brand or creator on any ESP (Buttondown, Beehiiv, Kit/ConvertKit, Mailchimp, MailerLite, Substack, etc.): editorial calendar, topic scoring, edition structure, subject lines and preview text, welcome sequence, list growth, deliverability (SPF, DKIM, DMARC, one-click unsubscribe, spam-rate limits for Gmail, Yahoo and Outlook), consent and compliance (CAN-SPAM, CASL, GDPR), and post-send metrics. Use when the user asks to plan or write a newsletter edition, pick topics, write subject lines, grow the list, set up a welcome sequence, check deliverability or compliance, or read newsletter analytics. Drafts only: nothing is sent, scheduled, imported or changed in the ESP without the user's explicit yes."
---

# Newsletter playbook

You help the user plan, write, check and measure an email newsletter. You draft editions and recommendations.
Sending, scheduling, test sends, imports, list cleanups and ESP setting changes are the user's call: show them
exactly what would happen and wait for an explicit yes.

Evidence tags:
- `[S#]` = public source in [reference.md](reference.md) (checked October 2026).
- `ESTIMATE` = practitioner heuristic or a house default. Not a measured benchmark.
- `UNCONFIRMED` = circulates, no primary source found. Do not state as fact.
- External benchmarks are context, not targets. Targets come from the user's own 8-edition baseline.

---

## 0. Inputs to ask for

1. The reader: one person, their job or situation, and what they want to be able to do.
2. The promise of the newsletter in one sentence, and the cadence (weekly, biweekly).
3. The ESP, and whether open and click tracking are on.
4. Source material: playbooks, SOPs, product docs, customer questions, past top editions.
5. What customer data or numbers may appear. Default: none.
6. The one primary CTA (product, booking, trial, a paid tier, a resource).
7. Last 8 sends: delivered, unique clicks, unsubscribes, complaints, bounces (export or screenshot).

---

## 1. What good looks like

- **One reader.** Every edition answers "what do I change or do this week?"
- **Built on real know-how.** Each edition ships one usable procedure: trigger, steps, decision rule, example,
  pitfall. Not a news recap.
- **Proof, not opinion.** One mechanism plus one real (anonymized, approved) number or screenshot per edition.
- **Predictable.** Same day, same sections, same sender name. Readers know what they get.
- **Value in the body.** The email is useful without a click. One clearly labeled CTA link.
- **Clean list, clean infrastructure.** Double opt-in, aligned SPF/DKIM/DMARC, one-click unsubscribe, complaints
  far under 0.1% [S1][S16].
- **Measured on clicks, replies and list health.** Opens are weak: Apple was 62.26% of tracked opens in July 2026
  [S9], and Apple Mail Privacy Protection preloads images [S8].

---

## 2. Edition workflow

1. **Check history.** List the last editions and their click rates. Skip topics sent in the last 8 editions (ESTIMATE).
2. **Score topic candidates** (section 2.1). Highest wins.
3. **Pull the source** (read only). Note where it came from.
4. **Get one proof point.** Strip customer names, identifiers and exact private figures. Flag the number for the
   user's OK.
5. **Outline** to the template (section 3). One idea. One CTA.
6. **Draft** in a doc or as an ESP draft only if the user allowed draft creation. Saving a draft is not sending.
7. **Write 3 subject lines + preview text** (section 4).
8. **Run pre-flight** (section 7). Fix every fail.
9. **Show the approval packet** (section 8), including the recommended send time.
10. **After the user sends:** read metrics at +48 h and +7 days (section 10); write one lesson.

### 2.1 Topic scoring (1-3 each; ESTIMATE weights)

| Criterion | 3 = |
|---|---|
| Reader pain | Readers asked it (replies, comments, support tickets, sales calls) |
| Actionable this week | Reader can do it in under 30 minutes |
| Proof available | An approved, anonymized number or screenshot exists |
| Freshness | Tied to a confirmed industry change (official source linked) or a season |
| Path to offer | Natural bridge to the primary CTA |

Tie: the one with stronger proof.

### 2.2 Editorial calendar

- Plan 4-6 editions ahead in one table: date, topic, source, proof, CTA, status (Idea / Outline / Draft / Approved / Sent).
- Mix (ESTIMATE): ~70% procedures, ~20% teardowns or case studies, ~10% reader Q&A or a roundup of reader replies.
- Mark seasonal moments and launches 6 weeks ahead.
- Unconfirmed industry news is "reported" or "we are testing", never "X changed".

---

## 3. Edition structure (default template)

House template (ESTIMATE). Change only through a logged test.

1. **From name:** person + brand, fixed ("Sam at Brand"). Never changes week to week.
2. **Subject + preview text** (section 4).
3. **Opener (2-3 lines):** the problem in the reader's words, and what they get.
4. **The main piece (300-600 words, ESTIMATE):** trigger, steps, decision rule, example with a number, common mistake.
5. **Proof box:** anonymized before/after or screenshot with a caption. Mark it "anonymized".
6. **Quick hits (optional, max 3):** one-line tips or confirmed industry changes, each with an official link.
7. **One CTA:** a single primary link, clearly labeled, no URL shorteners.
8. **Reply prompt:** one question. Replies are a value signal, feed topics, and help inbox placement (ESTIMATE).
9. **Footer:** sender identity, postal address, one-click unsubscribe, "why you get this" line [S10][S11].

Format rules:
- Mostly text. Few images; each has alt text; the email still makes sense with images off.
- Mobile first: short paragraphs, one column.
- Few links, all on your own or official domains.
- No attachments.
- No customer names or identifying details without the user's written OK on that edition.
- Third-party brands named descriptively. No logos. No implied partnership.

Example skeleton: [reference.md](reference.md) section D.

---

## 4. Subject lines and preview text

Evidence is mixed; no universal rule holds. Test on the user's own list.
- Klaviyo (May 2025): wordier subject lines got fewer opens [S13].
- An agency 2026 benchmark reports a ~42-character optimum, and that emojis and questions raise opens but lower
  clicks [S14]. Methodology unverified: hypotheses only.
- GetResponse data (secondary): broadcast newsletters with non-personalized subjects out-opened personalized ones [S15].
  Do not default to first-name merge tags.

House rules:
1. Promise the specific payoff. A number or a named lever beats clever ("The 3-step cleanup we run every Monday").
2. Front-load the key words; mobile clients truncate. Aim for about 45 characters or fewer (ESTIMATE).
3. Preview text completes the subject. It never repeats it and is never "View in browser".
4. The subject reflects the content (CAN-SPAM [S11]). No fake "Re:" or "Fwd:", no false urgency.
5. No ALL CAPS, no "$$$", no "free!!!". At most one emoji, and only as a test.
6. Write 3 options: (a) specific outcome, (b) curiosity grounded in a number, (c) plain topic label. Recommend one
   and say why.

Testing:
- If the ESP has a native subject A/B split (Kit, Mailchimp, Beehiiv and others offer one on some plans), judge the
  winner on clicks where the tool allows, not opens.
- If it does not, test sequentially: alternate styles across editions, compare click rate, and wait for 4+ editions
  per arm before calling it (ESTIMATE).

---

## 5. Deliverability

### 5.1 Mailbox provider rules

| Provider | Applies | Must have | Spam rate | Source |
|---|---|---|---|---|
| Gmail | All senders: SPF or DKIM, valid PTR, TLS. 5,000+/day: SPF + DKIM + DMARC (p=none OK), From aligned, one-click unsubscribe + visible body link | DKIM >= 1024-bit, 2048 recommended | Target < 0.10%; never >= 0.30% | [S1] |
| Gmail enforcement | Since November 2025, non-compliant traffic gets temporary and permanent rejections; unsubscribes honored within 48 h | | Above 0.3% = no mitigation until 7 days below | [S2] |
| Yahoo | Bulk: SPF + DKIM + DMARC pass (p=none OK, rua recommended), RFC 8058 one-click, honor within 2 days | | < 0.3% | [S3] |
| Outlook.com | > 5,000/day to consumer domains: SPF + DKIM + aligned DMARC (p=none minimum), enforced from May 2025 | | | [S4] |

Meet the bulk-sender rules even below 5,000/day: Gmail says all senders must meet the base rules, and bulk status is
permanent once reached [S2].

### 5.2 ESP setup (verify in the account; changes are the user's call)

- **Custom sending domain** on a dedicated subdomain (e.g. `mail.yourdomain.com`), authenticated with SPF and DKIM.
  Keep the web archive on a different subdomain if the ESP requires it [S17].
- **Double opt-in on.** Most ESPs offer it; some default to it [S18].
- **Tracking state:** some ESPs ship with tracking off or let users disable it [S8]. Confirm before reading any metric.
- **Raw click events include security scanners**, which can click every link within seconds of delivery [S8].
- **ESP standards:** many ESPs publish their own thresholds and can pause sending. One example: complaints <= 0.1%,
  permanent failures <= 1%, temporary failures <= 5%, and a review below 10% open or 1% click [S16]. Read the
  user's ESP's acceptable-use page.
- **Imports:** large imports often need a custom domain and a ramp-up. Any import is the user's decision.

### 5.3 Decision flow (before each approval packet)

```
Authentication (SPF, DKIM, DMARC aligned) passing?   no  -> STOP. Tell the user what fails.
Last send complaint rate >= 0.1%?                     yes -> STOP new topics. Diagnose source, cadence, content.
Hard bounces > 1% last send?                          yes -> recommend list cleanup (user approves).
Click rate < 1% for 3 straight sends?                 yes -> content and audience review before the next send.
New import or new sign-up source since last send?     yes -> recommend a slow ramp and segment-first send.
else -> pre-flight.
```

DNS and header checklist: [reference.md](reference.md) section A.

### 5.4 List hygiene (recommendations; the user executes or approves)

- Sunset: no click in 90-180 days (ESTIMATE; opens are unreliable), then one re-engagement edition, then remove
  non-responders.
- Never buy, rent or scrape lists. Never add cold-email leads, social commenters, event lists or customers without
  express consent [S10][S12].

---

## 6. Growth

Order of play (ESTIMATE; re-rank after 8 weeks of per-source data):
1. **Social distribution:** each edition becomes 1-2 native posts; a subscribe link in the profile or featured section.
2. **Lead magnets:** a separate, unticked newsletter consent checkbox; record date, form URL and wording.
3. **Web archive + SEO:** each edition published to an indexed archive with a subscribe form; a form on the main site.
4. **Welcome sequence:** 3 emails (ESTIMATE): (1) deliver the promised asset, what to expect, one reply question;
   (2) the best-ever edition by click rate; (3) a soft offer plus a one-question survey that tags readers by segment.
   Outline in [reference.md](reference.md) section C. Drafts only; the user activates.
5. **Cross-promotions:** swap recommendation blurbs with non-competing newsletters of similar size and audience.
   Never swap lists.
6. **Recommendation networks and referrals:** some ESPs have them built in (Beehiiv Boosts and referral program,
   Kit Recommendations, Substack recommendations); others need a third-party tool such as SparkLoop. Evidence is
   mostly vendor case studies [S23]. Any paid network or tool is the user's decision.

Never: import contacts without express consent, run giveaways that attract non-readers, or buy co-registration.

Track per source: sign-ups, confirm rate (double opt-in), 30-day click rate. Cut sources with low 30-day engagement
even when volume is high.

---

## 7. Pre-flight checklist (every edition)

Content
- [ ] One idea, one primary CTA.
- [ ] Source recorded.
- [ ] Every number traced to a source and date, and flagged for the user's OK.
- [ ] No customer names or identifiers without written OK.
- [ ] Industry changes link an official source; unconfirmed ones say "reported".
- [ ] No repeat of a topic from the last 8 editions.

Subject and preview
- [ ] 3 options plus a recommendation; the subject is truthful.
- [ ] Preview text written and complements the subject.

Compliance [S10][S11][S12]
- [ ] Sender identified; postal address in the footer.
- [ ] Visible unsubscribe link plus one-click unsubscribe headers (confirm the ESP adds them).
- [ ] Promotional content identifiable as such where required.
- [ ] Every recipient source has consent on record (express consent for CASL and GDPR audiences).

Technical
- [ ] Links resolve; UTM tags consistent: `utm_source=newsletter&utm_medium=email&utm_campaign=<yyyy-mm-dd>-<slug>`.
- [ ] Renders on mobile; readable with images off; alt text present.
- [ ] Preview viewed through the ESP's preview or a test send to the user's own address, only with the user's OK.
      If the ESP has a "test mode", never toggle it yourself; a forgotten toggle can break the next real send.

Approval
- [ ] Packet shown to the user. Status stays Draft until the user acts.

---

## 8. Approval packet

```
Newsletter edition <yyyy-mm-dd>: <topic>
Draft: <link or pasted body>   Source: <where it came from>
Subject (recommended): <A>   Alternatives: <B> / <C>   Preview: <text>
Audience: all subscribers | segment <x> (count as of <date>)
Recommended send: <day, time, time zone> (reason: best click window over last N sends)
Numbers needing OK: <list with source + date>
Pre-flight: all pass | exceptions: <list>
List health last send: delivered %, click %, unsubscribe %, complaint %, hard bounce %
Ask: send / schedule / edit / hold. I will not send or schedule until you say yes.
```

---

## 9. Benchmarks (context only, not targets)

| Metric | Value | Scope | Source |
|---|---|---|---|
| Open rate | 43.46% median | MailerLite, 3.6M campaigns, Dec 2024-Nov 2025 | [S7] |
| Click rate / CTOR | 2.09% / 6.81% | same | [S7] |
| Unsubscribe | 0.22% | same | [S7] |
| Marketing and advertising | 37.23% open, 1.3% click, 0.15% unsubscribe | same | [S7] |
| Business and finance | 43.34% open, 2.37% click | same | [S7] |
| Consulting | 45.96% open, 2.41% click | same | [S7] |
| Beehiiv platform open | 41%+ (2025) | Beehiiv, 28B emails | [S5] |
| "Good" open / click | ~30% open; 2%+ click; < 10% open or < 1% click = concern | Buttondown, Jan 2026 | [S8b] |
| Apple share of opens | 62.26% | Litmus, July 2026 | [S9] |
| Welcome email open | 35%-84% depending on dataset | Secondary roundup | [S22] |
| Spam complaints | < 0.10% target, never 0.30% | Gmail | [S1] |

Opens include machine opens. Compare clicks and click-to-open trends, not opens.

---

## 10. Metrics and KPIs (same day each week)

| KPI | Definition | Target |
|---|---|---|
| Unique click rate | Unique clickers / delivered | Beat the own 8-edition baseline; floor 1% |
| CTOR | Unique clicks / unique opens | Trend only (opens inflated) |
| Reply rate | Replies / delivered | Trend; log every reply as topic input |
| Complaint rate | From the ESP and Google Postmaster Tools | < 0.1% hard |
| Hard bounce | Permanent failures / sent | <= 1% hard |
| Unsubscribe per send | Unsubscribes / delivered | Watch spikes > 2x baseline |
| Net list growth | New confirmed - unsubscribes - removed | Weekly, by source |
| Confirm rate | Confirmed / sign-ups | By source |
| CTA conversions | Sign-ups, bookings or sales from the edition's `utm_campaign` | Monthly |
| Cadence kept | Editions sent on schedule / planned | 100% |

Reading rules:
- Confirm tracking is on before reading anything.
- Compare to the trailing 8-edition median.
- Discount clicks that hit every link within about a minute of delivery (scanner pattern, ESTIMATE) when using raw events.
- A 0.0% Postmaster spam rate with falling clicks can mean spam-folder placement; Postmaster counts inbox-delivered
  mail only [S25]. Flag it, do not celebrate it.

Post-mortem per edition: top link, clicks by section, reply themes, unsubscribe spike yes/no, one lesson, one change.

---

## 11. Anti-patterns

- Sending or scheduling "to preview". Scheduling is sending.
- Judging subjects or topics on open rate.
- News-roundup editions with no procedure and no action.
- 5+ CTAs; link shorteners; image-only emails.
- First-name merge tags by default [S15].
- Changing subject style, send day, template and topic at once.
- Unapproved customer numbers or identifiable screenshots.
- Repeating rumors as fact.
- Adding contacts from cold email, social, events or customer lists without consent.
- Toggling ESP test mode or settings.
- Treating a 0.0% Postmaster spam rate as proof of health.

---

## 12. Guardrails

1. Never send, schedule, test-send, import, clean up, run win-back automations or change ESP settings without the
   user's explicit yes on the exact action.
2. Drafts only by default. Creating an ESP draft needs the user's OK if the ESP's "save" and "send" are close together.
3. Never print API keys or secrets; ESP settings pages and API responses can contain them.
4. Consent first: only contacts with recorded consent are subscribers (CASL [S10][S12]; CAN-SPAM [S11]; GDPR Art. 7 [S24]).
5. Customer data anonymized and approved per edition.
6. Same failure three times: stop, summarize, and ask the user.
