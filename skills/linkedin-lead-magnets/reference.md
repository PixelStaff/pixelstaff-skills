# linkedin-lead-magnets: reference

Companion to [SKILL.md](SKILL.md). Sources checked October 2026.

---

## 1. Sources

| # | Source | URL | Used for | Type |
|---|---|---|---|---|
| S1 | LinkedIn, "How LinkedIn Is Improving the Feed to Show More Relevant, Authentic Professional Content" (12 Mar 2026) | https://news.linkedin.com/2026/ImprovingTheFeed | Favors "genuine insight, actionable ideas"; fewer "comment to agree" prompts and "recycled and click-driven posts" | Official |
| S2 | LinkedIn, "What We're Doing to Support Authentic Content and Conversations on LinkedIn" (13 Mar 2026) | https://news.linkedin.com/2026/authentic-content-and-conversations | Pods not allowed; automated comments may be hidden; may restrict members using automation | Official |
| S3 | MagicPost, "LinkedIn Comment Bait Now Gets Half the Reach (2026 Data)" (30 Sep 2026) | https://magicpost.in/studies/linkedin-comment-bait | 684k posts, 16k creators: "comment KEYWORD" +9% to -52% vs author average after 27 Jul 2026; closing question -4% both periods; link in first comment -11% | VENDOR, single study, no causal claim |
| S4 | LinkedIn Professional Community Policies | https://www.linkedin.com/legal/professional-community-policies | No artificial engagement; no pre-agreed liking or resharing; repetitive comments as spam | Official |
| S5 | AuthoredUp, "Best Performing Content on LinkedIn in 2026" (updated 2 Sep 2026) | https://authoredup.com/blog/best-performing-content-on-linkedin | Reach and engagement multipliers by format, personal profiles | VENDOR |
| S5b | MagicPost, "The Best LinkedIn Post Format in 2026" | https://magicpost.in/blog/best-linkedin-post-format | Ranks formats by median likes; conflicts with S5 | VENDOR |
| S6 | FeedBoss, "Do Links Reduce LinkedIn Reach?" (2026) | https://www.feedboss.ai/blog/do-linkedin-links-reduce-reach | Link penalty size uncertain; no LinkedIn statement | Weak; do not quote a number |
| S7 | Social Media Today, LinkedIn downranks engagement-baiting posts (5 May 2022) | https://www.socialmediatoday.com/news/linkedin-updates-feed-algorithm-to-downrank-engagement-baiting-posts-and-po/623313/ | Won't promote posts that ask for likes or reactions | Press quoting LinkedIn |
| S8 | LinkedIn User Agreement section 8.2 (effective 3 Nov 2025) | https://www.linkedin.com/legal/user-agreement | Bans bots and unauthorized automated methods; scraping | Official |
| S9 | Unbounce Conversion Benchmark Report 2024 | https://unbounce.com/conversion-benchmark-report/ | Landing page median 6.6% across industries; SaaS 3.8% | Vendor, large sample |
| S10 | LinkedIn Help, "Send messages on LinkedIn" | https://www.linkedin.com/help/linkedin/answer/a554575 | Free messages to 1st-degree only; InMail paid | Official |
| S11 | LinkedIn Help, "Invitation limit reached" | https://www.linkedin.com/help/linkedin/answer/a550555 | Free/Basic: personalized note on 5 invites per month; Premium unlimited; no character limit stated | Official |
| S11b | LinkedIn Help, invitation restrictions | https://www.linkedin.com/help/linkedin/answer/4800 | No weekly number published; restrictions usually lift within a week | Official |
| S12 | Canada, Electronic Commerce Protection Regulations SOR/2013-221 s.3(b) | https://laws-lois.justice.gc.ca/eng/regulations/SOR-2013-221/page-1.html | Messages sent in response to a request are exempt from CASL s.6 | Law |
| S13 | GDPR Art. 7 | https://gdpr-info.eu/art-7-gdpr/ | Demonstrable, distinguishable, withdrawable consent | Law |
| S14 | CASL (S.C. 2010, c. 23) ss.10-11 | https://laws-lois.justice.gc.ca/eng/acts/E-1.6/page-2.html | Express consent states purpose and requester; inquiry = implied consent 6 months; unsubscribe within 10 business days | Law |
| S16 | LinkedIn Pages: Lead Gen Form on a Page | https://marketing.linkedin.com/companypages | Page-level lead gen form exists; check availability for the user's page | Official marketing page |

---

## 2. Delivery-mode evidence, plainly

- **What changed in 2026.** LinkedIn rebuilt feed ranking (March 2026) and named "comment to agree" prompts as bait
  it shows less of [S1]. It did not name "comment KEYWORD to get X" posts. One vendor dataset shows those posts
  losing about half their reach from late July 2026 [S3]. Cause unknown.
- **How to read it.** Directional, not proven. Treat keyword gating as a test, judged by the user's own impressions
  index.
- **What held up.** Ending on a real question stayed near author average in both periods [S3]. Link in first
  comment showed a small drop (-11%) in the same dataset.
- **Question-close mechanics.** The post asks a genuine question tied to the asset ("Which step does your team skip?").
  You read answers, tag ICP, and draft an offer of the asset by DM (1st-degree) or after an accepted invite.
  Nobody had to type a code word, so the comment is a real conversation.

---

## 3. Requester log fields

| Field | Example | Note |
|---|---|---|
| magnet_slug | `weekly-check-q4` | Same as UTM campaign |
| mode | question / open / gated / keyword | For mode comparison |
| name, profile_url, headline | Public profile data | No scraping tools |
| comment_ts | ISO timestamp | Priority |
| degree | 1 / 2 / 3 | Routing |
| icp | A / B / C / competitor | SKILL section 6.2 |
| invite_sent_ts, note_used (y/n), accepted_ts | | Cap and note quota |
| delivered_ts | | Delivery time KPI |
| reply_class | interested / question / not now / negative / none | |
| offer | trial / audit / call / none | |
| outcome | call booked / trial started / won / lost | Weekly |
| consent_marketing | yes (date, source, wording version) / no | Default no |

Dedupe on profile URL across magnets, outreach lists and the do-not-contact list. One person, one thread.

---

## 4. Consent detail (not legal advice; counsel for edge cases)

- **Delivering the requested asset.** Under CASL, a message sent in response to a request is exempt from the
  consent requirement [S12]. Include sender identity and an unsubscribe anyway.
- **Implied consent window.** An inquiry gives implied consent for 6 months under CASL [S14]. A stricter and
  simpler house rule: no marketing email without express consent, one standard for all regions.
- **Express consent request** states the purpose and who is asking [S14]; GDPR needs a distinguishable request that
  can be proven and withdrawn as easily as given [S13]. Use an unticked box.
- **Unsubscribe** within 10 business days under CASL [S14]; honor same day as house practice.
- **A LinkedIn comment** carries no email address and no marketing consent.

Draft consent line (the user approves the final wording):
```
[ ] Yes, send me the <Brand> newsletter on <topic> (about every <cadence>). I can unsubscribe at any time.
<Brand legal entity>, <mailing address>, <contact page URL>
```
Record: timestamp, form URL, magnet slug, checkbox wording version.

---

## 5. Source material to magnet starter map

| Source procedure | Magnet | Bridge |
|---|---|---|
| Recurring weekly or monthly review | 15-minute check (checklist) | Trial or audit |
| Planning or mapping exercise | Map or planner (sheet) | Trial |
| A judgment call you make often | 1-page decision tree | Audit or call |
| Cleanup routine | Log + rules sheet | Audit or trial |
| Client reporting | Report table template | Trial |
| Budget or pricing math | Calculator | Audit |
| A real anonymized engagement | Teardown document | Audit call |

Closing-question ideas: "Which step does your team skip?", "How often do you re-check this?",
"X or Y: which wins for you?". Keyword (test mode only): one per asset per quarter.

---

## 6. KPI sheet layout

One row per magnet per week:

`week | magnet_slug | mode | format | impressions | impressions_index | requests | icp_A | icp_B | invites_sent | notes_used | accepted | delivered | median_delivery_h | replies | calls_booked | trials_started | qualified_opps | consented_subs | hours_spent | notes`

Derived: request rate, ICP share, accept rate, reply rate, conversion ((calls + trials) / delivered ICP),
hours per call. Monthly: retire the bottom third by conversion after 2+ runs (ESTIMATE). Mode test: 3 posts per
mode before changing the default.
