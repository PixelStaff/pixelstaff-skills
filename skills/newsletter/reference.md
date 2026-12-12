# newsletter: reference

Companion to [SKILL.md](SKILL.md). Sources checked October 2026. Vendor sources have a commercial interest.

## Sources

| # | Source | URL | Used for |
|---|---|---|---|
| S1 | Google, Gmail "Email sender guidelines" | https://support.google.com/a/answer/81126 | All-sender vs 5,000+/day rules; spam < 0.10% target, never >= 0.30%; one-click headers; DKIM key length |
| S2 | Google, "Email sender guidelines FAQ" | https://support.google.com/a/answer/14229414 | November 2025 enforcement; unsubscribes within 48 h; bulk status permanent; all senders must meet base rules |
| S3 | Yahoo Sender Hub, best practices | https://senders.yahooinc.com/best-practices/ | Bulk: SPF + DKIM, DMARC p=none minimum, rua recommended, RFC 8058, honor within 2 days, spam < 0.3% |
| S4 | Microsoft, "Outlook's New Requirements for High-Volume Senders" (April 2025) | https://techcommunity.microsoft.com/blog/outlook/strengthening-email-security-outlook-new-requirements-for-high-volume-senders/4399730 | > 5,000/day to Outlook.com consumer domains; SPF, DKIM, aligned DMARC; from May 2025 |
| S5 | Beehiiv, "The State of Newsletters 2026" (2026-01-05) | https://www.beehiiv.com/blog/beehiiv-the-state-of-newsletters-2026 | 41%+ open; "short subject lines drive opens". Vendor, platform-only data |
| S7 | MailerLite, "Email marketing benchmarks" (updated 2026-04) | https://www.mailerlite.com/blog/compare-your-email-performance-metrics-industry-benchmarks | Medians across 3.6M campaigns; industry rows. Vendor |
| S8 | Buttondown, "Email tracking is now off by default" and related post | https://buttondown.com/blog/opt-in-analytics | Tracking opt-in; Apple MPP preloads; scanner false clicks |
| S8b | Buttondown, "What are good open, click, and response rates" (2026-01-16) | https://buttondown.com/blog/target-open-click-response-rates | ~30% open good; < 10% concern; 2%+ click; < 1% concern |
| S9 | Litmus, Email Client Market Share (July 2026) | https://www.litmus.com/email-client-market-share | Apple 62.26%, Gmail 27.03%, Outlook 5.83%, Yahoo 2.59% of opens |
| S10 | Canada, CASL (S.C. 2010, c. 23) | https://laws-lois.justice.gc.ca/eng/acts/E-1.6/page-2.html | Implied consent windows (purchase 2 years, inquiry 6 months); unsubscribe free, valid >= 60 days, effective within 10 business days |
| S11 | FTC, CAN-SPAM Act: A Compliance Guide for Business | https://www.ftc.gov/business-guidance/resources/can-spam-act-compliance-guide-business | Truthful headers and subject, ad disclosure, postal address, opt-out within 10 business days, per-email penalties |
| S12 | CRTC CASL guidance | https://crtc.gc.ca/eng/com500/faq500.htm | Express consent: no pre-checked boxes, not bundled in terms; purpose, identity, withdrawal statement. Verify on the CRTC site before legal reliance |
| S13 | Klaviyo, subject line tests (May 2025) | https://www.klaviyo.com/blog/subject-line-tests-with-emojis-and-personalization | Opens fall as subject word count rises. Vendor |
| S14 | Visionary Marketing, "Email Subject Line Benchmark 2026" | https://visionary-marketing.co.uk/blog/email-subject-line-statistics-2026 | ~42-char optimum; emoji and question effects. Methodology unverified |
| S15 | Simplelists, citing GetResponse | https://www.simplelists.com/blog/choosing-a-subject-line/ | Broadcasts: non-personalized 41.9% vs personalized 35.8% open. Secondary |
| S16 | Buttondown, "Engagement and deliverability standards" (2025-05-30) | https://docs.buttondown.com/standards | Example ESP thresholds: complaint <= 0.1%, permanent fail <= 1%, temporary fail <= 5% |
| S17 | Buttondown, sending from a custom domain | https://docs.buttondown.com/sending-from-a-custom-domain | Example of subdomain setup; archive and sending subdomains differ |
| S18 | Buttondown docs: tags, surveys, automations | https://docs.buttondown.com/tags | Example of double opt-in default and survey-driven tagging |
| S22 | Stripo Research, welcome email open rates | https://research.stripo.email/welcome-email-open-rates | Welcome open 35%-84% by dataset. Secondary |
| S23 | SparkLoop case study, a B2B niche newsletter | https://sparkloop.app/stories/influence-weekly | Referral rewards case study. Vendor, single customer |
| S24 | GDPR Art. 7 | https://gdpr-info.eu/art-7-gdpr/ | Demonstrable, distinguishable, withdrawable consent |
| S25 | Google Postmaster Tools v2 (secondary summary) | https://www.suped.com/blog/understanding-google-postmaster-tools-v2-spam-rate-dashboard | Compliance status dashboard; spam rate counts inbox-delivered mail only; 24-48 h lag |
| S26 | RFC 8058, one-click unsubscribe | https://www.rfc-editor.org/rfc/rfc8058 | `List-Unsubscribe-Post: List-Unsubscribe=One-Click` |

Open items (do not state as fact): best send day and time (use the user's own data); whether a given ESP filters
machine opens (assume raw opens include them).

---

## A. DNS and header checklist

- **SPF:** the sending subdomain authorizes the ESP's sending servers (many ESPs handle this via a managed setup).
- **DKIM:** signed with your domain, >= 1024-bit, prefer 2048 [S1].
- **DMARC:** published on the organizational domain. Start at `p=none` with `rua` reporting [S3]. Move to
  `quarantine` only after reports show every legitimate source aligned (ESTIMATE).
- **Alignment:** the From domain aligns with the SPF or DKIM domain (relaxed alignment is fine) [S1][S3].
- **One-click unsubscribe:** both `List-Unsubscribe` and `List-Unsubscribe-Post` headers [S1][S26], plus a visible
  link in the body.
- **Monitoring:** Google Postmaster Tools compliance status [S25]; allow for a 24-48 h lag.

Check headers on a received copy: view the original message and confirm `spf=pass`, `dkim=pass`, `dmarc=pass`, and
both List-Unsubscribe headers.

Gmail error codes: `5.7.26` = unauthenticated; `4.7.28` = rate limited [S1]. On either: stop and tell the user.

---

## B. Consent rules by law (summary, not legal advice)

| Topic | CASL (Canada) | CAN-SPAM (US) | GDPR (EU/UK) |
|---|---|---|---|
| Basis | Express or implied consent before sending [S10] | Opt-out regime; no prior consent required [S11] | Consent for marketing email, demonstrable [S24] |
| Implied windows | Purchase 2 years; inquiry 6 months [S10] | n/a | n/a |
| Consent form | Purpose, sender identity and contact, can withdraw; no pre-checked boxes [S12] | n/a | Distinguishable, freely given, withdrawable [S24] |
| Unsubscribe | Free; valid >= 60 days; effective <= 10 business days [S10] | Works >= 30 days; honored <= 10 business days [S11] | Withdrawal as easy as giving |
| Mailbox providers | Gmail 48 h [S2]; Yahoo 2 days [S3]: stricter, so use these | same | same |
| ID in message | Sender and contact info [S10][S12] | Postal address [S11] | Controller identity |

If any subscribers may be in Canada or the EU, apply express consent as the baseline for everyone. Record date,
form URL, consent wording and, if stored, IP.

---

## C. Welcome sequence outline

| # | Timing (ESTIMATE) | Goal | Content | CTA |
|---|---|---|---|---|
| 1 | Immediately on confirm | Deliver and set expectations | Asset link, what and when you send, one question ("what is your biggest headache with X?") | Reply |
| 2 | +2 days | Prove value | Best past edition by click rate | Read it |
| 3 | +5 days | Segment and offer | One-question survey that tags the reader's segment; soft offer | Primary CTA |

Survey answers drive tags; later, send segment-specific editions. Drafts only; the user activates automations.

---

## D. Edition skeleton

```
Subject: The Monday cleanup (15 min)
Preview: The 3 filters we run before changing anything.

Hi - most wasted effort we find hides in 3 patterns.

THE PLAY
Trigger: <condition with a threshold N from your playbook>.
Steps: 1) ... 2) ... 3) ...
Decision rule: do A if ..., B if ...
Example: an anonymized customer went from X to Y in 4 weeks (approved).
Mistake: <the common way people get this wrong>.

QUICK HITS (max 3, each with an official link)

-> Get the full playbook: <link?utm_...>

Reply: <one question>

Footer: sender, postal address, why you get this, unsubscribe.
```
N, X and Y come from the user's source material and an approved data pull. Never invent them.

---

## E. Growth channel notes

- For B2B newsletters, LinkedIn is the most-cited growth channel in practitioner sources (anecdotal; no neutral benchmark).
- Platform recommendation networks (Beehiiv Boosts, Kit Recommendations, Substack recommendations) exist only inside
  those ESPs. Moving ESPs or adding a paid referral tool is the user's decision.
- Cross-promo swaps: match audience size and niche, no direct competitors, exchange recommendation blurbs, never lists.
