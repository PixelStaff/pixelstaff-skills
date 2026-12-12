# cold-email - reference

Companion to `SKILL.md`. Public sources, DNS templates and worked detail. Sources were checked in late 2026; re-check any figure before quoting it outside the team. Status keys: `primary` = regulator or provider page; `vendor` = vendor's own report (measures its own users); `secondary` = third-party summaries only.

## 1. Sources

### 1.1 Mailbox provider rules
| Source | URL | Key content | Status |
|---|---|---|---|
| Google email sender guidelines | https://support.google.com/a/answer/81126 | All senders: SPF or DKIM, PTR, TLS, spam < 0.3% (aim < 0.10%). Bulk: DMARC (p=none ok), aligned From, one-click unsubscribe | primary |
| Google sender guidelines FAQ | https://support.google.com/a/answer/14229414 | Bulk count = all mail from the same primary domain incl. subdomains; bulk status permanent; enforcement ramp from Nov 2025 | primary |
| Google Postmaster Tools | https://postmaster.google.com | Compliance dashboard (SPF, DKIM, DMARC, alignment, unsubscribe, spam rate) | primary |
| Yahoo sender best practices | https://senders.yahooinc.com/best-practices/ | Spam < 0.3%; SPF + DKIM, DMARC p=none min; one-click unsubscribe honored within 2 days | secondary |
| Microsoft Outlook high-volume sender requirements | https://techcommunity.microsoft.com/blog/outlook/strengthening-email-ecosystem-outlook%E2%80%99s-new-requirements-for-high%E2%80%90volume-senders/4399730 | > 5,000/day to consumer Outlook: SPF, DKIM, DMARC p=none min; rejection code `550 5.7.515` | primary |
| RFC 8058 | https://www.rfc-editor.org/rfc/rfc8058 | One-click `List-Unsubscribe-Post` | primary |
| RFC 7489 (DMARC), RFC 7208 (SPF) | https://www.rfc-editor.org/rfc/rfc7489 ; https://www.rfc-editor.org/rfc/rfc7208 | DMARC policies and alignment; SPF 10-lookup limit | primary |

### 1.2 Law
| Source | URL | Key content | Status |
|---|---|---|---|
| FTC CAN-SPAM compliance guide | https://www.ftc.gov/business-guidance/resources/can-spam-act-compliance-guide-business | Accurate headers, honest subject, ad disclosure, postal address, opt-out honored within 10 business days, works 30 days; no B2B exception; up to $53,088 per email | primary |
| CASL (S.C. 2010, c. 23) | https://laws-lois.justice.gc.ca/eng/acts/E-1.6/ | s.10(9) conspicuous publication; s.10(10) implied consent 2 years after purchase/contract, 6 months after inquiry; s.11 unsubscribe within 10 business days | primary |
| CompuFinder v Canada (FCA 2020) | summaries by Canadian law firms | Sender bears proof burden; third-party directory mining does not qualify as conspicuous publication | secondary |
| ICO PECR electronic mail marketing | https://ico.org.uk/for-organisations/direct-marketing-and-privacy-and-electronic-communications/ | Corporate subscribers can be emailed; sole traders and some partnerships count as individuals; soft opt-in does not cover prospects | primary |
| UK Data (Use and Access) Act 2025 | https://www.legislation.gov.uk/ukpga/2025/18 | PECR fines raised to GDPR level | primary |
| Germany UWG s.7 | https://www.gesetze-im-internet.de/uwg_2004/__7.html | Email ads need prior consent, B2B included | primary |
| ACMA spam rules | https://www.acma.gov.au/avoid-sending-spam | Unsubscribe works 30+ days, honored within 5 working days | primary |

### 1.3 Benchmarks
| Source | URL | Figures used | Status |
|---|---|---|---|
| Instantly Cold Email Benchmark 2026 | https://instantly.ai/cold-email-benchmark-report-2026 | Avg reply 3.43%; top 10% 10.7%+; 58% replies from step 1; < 80 words; bounce < 2%; ramp 5-10/day over 4-6 weeks; consistent sending +15-20%; reply-style step 2 ~+30% | vendor |
| Hunter State of Cold Email (2025 data) | https://hunter.io/the-state-of-cold-email | 31M emails. Reply 4.5%; bounce 3.6%; tracking off 7.4% vs 4.4%; 21-50 recipients 6.2% vs 500+ 2.4%; 20-49/day 5.7%; 1-2 contacts/company 5.1% vs 3.5%; 3 messages 6.8%; 2 custom attributes 5.6% vs 3.6%; manual edit 5.2% vs 4.4%; Workspace 5.9% vs M365 ~4% | vendor |
| Belkins follow-up study 2026 | https://belkins.io/blog/sales-follow-up-statistics | Step 1 = 41.4% of replies; step 3 = 35.6% of email meetings; 3-5 steps; LinkedIn instead of a 4th email | vendor |
| Gong Labs cold email CTA study | https://www.gong.io/blog/this-surprising-cold-email-cta-will-help-you-book-a-lot-more-meetings | Interest CTA ~2x meetings vs specific-time CTA | vendor |
| Gong Labs follow-up email study | https://www.gong.io/blog/7-tips-for-writing-the-perfect-follow-up-sales-email-according-to-science | "thoughts?" -20%, "never heard back" -14%, "following up" -5% meetings; generic bubble-ups 15x less likely to help | vendor |

Caveats: vendor reply rates use different definitions (some count auto-replies) and different user bases. All vendor data is correlational.

### 1.4 Free tools
MXToolbox (https://mxtoolbox.com) for SPF/DKIM/DMARC and blacklist checks; Spamhaus lookup (https://check.spamhaus.org); Google Postmaster Tools.

## 2. Detail

### 2.1 DNS templates (illustrative; use your provider's values)
```
get-yourbrand.com.        TXT  "v=spf1 include:_spf.google.com ~all"
google._domainkey         TXT  "v=DKIM1; k=rsa; p=<2048-bit key from your provider>"
_dmarc                    TXT  "v=DMARC1; p=none; rua=mailto:<reports-address>; fo=1"
```
- Microsoft 365 SPF include: `include:spf.protection.outlook.com`.
- One SPF record per domain; two records = permerror.
- Move `p=none` to `p=quarantine` after ~2-4 weeks of clean DMARC reports (ESTIMATE).

### 2.2 Personalization depth by tier
| Tier | Time per lead (ESTIMATE) | Content |
|---|---|---|
| 1 | 5-10 min | Specific observed fact + why it matters + interest ask |
| 2 | 1-2 min | 2 segment attributes (industry, size, tool, region) |
| 3 | 0 | not emailed |

### 2.3 CASL evidence record (per Canadian lead)
`email | page URL where published | screenshot path + date | "no unsolicited email" notice present? (must be no) | recipient role | why the message fits the role`

### 2.4 Lost-deal revival score (ESTIMATE weights; tune with outcomes)
| Factor | Points |
|---|---|
| Furthest stage: proposal/trial 3, demo/call 2, reply only 1 | 0-3 |
| Last two-way activity: < 90 d 3, 90-180 d 2, 180-365 d 1, older 0 | 0-3 |
| Lost reason revivable: TIMING/PRODUCT-GAP 2, NO-DECISION/BUDGET/COMPETITOR/GHOSTED 1, BAD-FIT 0 | 0-2 |
| Live trigger present | 0-3 |
| Their stated revisit date within 14 days or passed | +2 |
| Still fits ICP | gate: no -> drop |
| Consent basis OK for their country | gate: no -> drop or ask the user |

Work the top 10 by score with hand-written drafts. Score >= 8 without a trigger earns a permission ask; below that, park with a revisit date.

### 2.5 Revival templates (replace every `<>`)
Stated date arrived:
```
Hi <first name>,

When we spoke in <month> you said to come back after <event/quarter>.
Since then <one fresh fact>.

If <their goal in their words> is still on the list, here's a time
picker: <booking link> - or reply with two times that work.
```
Ghosted:
```
Hi <first name> - is <their goal> still a priority for <quarter>, or
should I close the file and check back in <month>? Either answer helps.
```
Product gap closed:
```
Hi <first name> - when we spoke you needed <feature in their words>.
It shipped in <month>. Worth a 10-minute look?
```
Breakup:
```
Hi <first name> - I'll stop here so I'm not cluttering your inbox. If
<goal> comes back around, reply to this thread any time.
```
