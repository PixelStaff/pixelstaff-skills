# social-media-content: reference

Companion to [SKILL.md](SKILL.md). Sources first, then templates and diagnostics.
Sources were checked in October 2026. Platform policy pages are living documents: re-check them each quarter
and record the "last updated" date.

---

## 1. Sources

### 1.1 Platform algorithms and policies

| # | Source | URL | Used for |
|---|---|---|---|
| S1 | LinkedIn Professional Community Policies | https://www.linkedin.com/legal/professional-community-policies | No artificial engagement; no pre-agreed liking or resharing (pods) |
| S2 | LinkedIn User Agreement | https://www.linkedin.com/legal/user-agreement | Bots, automation and scraping ban |
| S3 | LinkedIn Engineering, "Engineering the next generation of LinkedIn's Feed" (2026-03-12) | https://www.linkedin.com/blog/engineering/feed/engineering-the-next-generation-of-linkedins-feed | LLM retrieval; generative recommender over 1,000+ past interactions; passive vs active signals |
| S7 | xAI/X recommendation algorithm (released January 2026) | https://github.com/xai-org/x-algorithm | Predicted actions incl. negatives; weighted sum; out-of-network multiplier; author-diversity decay; new-author boost |
| S8 | X head of product statement on links (April 2026) | X post, via press coverage | "Links were never deboosted". A statement, not documentation |
| S9 | Press report: X to downrank engagement bait (2026-03-20) | https://piunikaweb.com/2026/03/20/x-grok-downrank-engagement-bait-nikita-bier/ | Detection of direct engagement solicitation. Secondary |
| S21 | Instagram recommendation eligibility | https://help.instagram.com/613868662393739 | Suggestive or borderline content kept out of recommendations to non-followers |
| S23 | TikTok Community Guidelines, For You eligibility | https://www.tiktok.com/community-guidelines | Suggestive content not FYF-eligible; repeat offenders' accounts can become ineligible |

### 1.2 Benchmarks and practitioner research

| # | Source | URL | Key figures |
|---|---|---|---|
| S10 | Socialinsider, 2026 LinkedIn Benchmarks (2026-03-16) | https://www.socialinsider.io/social-media-benchmarks/linkedin | 1.3M company-page posts; ER by impressions by format |
| S11 | AuthoredUp, LinkedIn algorithm guide (updated 2026-08-11) | https://authoredup.com/blog/linkedin-algorithm | Personal reach multipliers by format; reply chains "up to 2.4x" (no sample). Use rank order only |
| S12 | Buffer, "How Often Should You Post on LinkedIn" (2025-08-28) | https://buffer.com/resources/how-often-to-post-on-linkedin/ | 2M+ posts, 94,000+ accounts; frequency vs impressions and ER |
| S13 | Ordinal, LinkedIn link penalty study (data to early 2026) | https://www.tryordinal.com/blog/linkedin-link-penatly-study | Link reach cost 26.5% to 36% across studies; vendor research |
| S14 | Just Connecting, Algorithm InSights 2025 | https://www.justconnecting.nl | Reach declines. Report not opened; do not quote numbers |
| S15 | YouTube Help: video chapters | https://support.google.com/youtube/answer/9884579 | First timestamp 00:00; at least 3; each at least 10 s |
| S16 | Tubefilter: Test & Compare expands to titles (2025-07-16) | https://www.tubefilter.com/2025/07/16/youtube-feature-test-and-compare-titles-thumbnails/ | Up to 3 variants; winner by watch-time share; rollout varies |
| S17 | Engadget: Shorts up to 3 minutes (effective 2024-10-15) | https://engadget.com/entertainment/youtube/youtube-shorts-can-now-run-up-to-three-minutes-160002081.html | Square or vertical uploads up to 3 min |
| S18 | Social Media Examiner: analyzing Shorts | https://www.socialmediaexaminer.com/how-to-analyze-your-youtube-shorts/ | "Viewed vs swiped away" location; no official benchmark |
| S19 | PPC Land: Shorts view counting change (2025-03-31) | https://ppc.land/youtube-changes-how-shorts-views-are-counted-from-march-31/ | Views = every start or replay; old basis = engaged views |
| S31 | Rival IQ / Quid, 2026 Social Media Industry Benchmark Report (2026-03-05) | https://www.quid.com/knowledge-hub/resource-library/blog/2026-social-media-industry-benchmark-report | ER = interactions / followers, medians; posts per week by platform |
| S32 | Sprout Social, response time / 2025 Index | https://sproutsocial.com/insights/social-media-response-time/ | 73% of consumers expect a reply within 24 h |

### 1.3 Law and disclosure

| # | Source | URL | Key rule |
|---|---|---|---|
| S28 | FTC Endorsement Guides (16 CFR 255, revised 2023) | https://www.ftc.gov/legal-library/browse/rules/guides-concerning-use-endorsements-testimonials-advertising | Disclose material connections |
| S29 | FTC Rule on Consumer Reviews and Testimonials (16 CFR 465, effective 2024-10-21) | search "16 CFR 465" on ftc.gov | Bans fake reviews and buying fake social indicators; civil penalties per violation |
| S30 | Ad Standards Canada, Influencer Marketing Disclosure Guidelines (Fall 2025) | https://adstandards.ca | Clear, prominent disclosure (#ad, #sponsored) |

---

## 2. LinkedIn templates

### 2.1 Document (carousel)

PDF, portrait 1080x1350 is common (ESTIMATE; check LinkedIn Help for supported sizes). 8-12 slides (ESTIMATE).

| Slide | Content |
|---|---|
| 1 | Hook: outcome or problem, 6-10 words, big type |
| 2 | Who it is for and what they get |
| 3-8 | One step per slide: headline, 1-2 lines, one visual (blurred screenshot, mini table) |
| 9 | Recap: the decision rule on one slide |
| 10 | Soft CTA: follow, or the related lead magnet |

Readable on a phone without zooming. No customer identifiers.

### 2.2 Text post skeleton

```
[Hook line: payoff or tension]
[Line 2: who it's for / why now]

[Point 1]
[Point 2]
[Point 3]

[Takeaway rule in one line]
[One question that invites a real answer, not a vote]
```

### 2.3 Link placement

| Account | Goal = clicks | Goal = reach |
|---|---|---|
| Personal profile | Link in body (little penalty reported for personal profiles [S13]) | No link; share it in comments only if asked |
| Company page | Link in body, accept lower reach | No link; use featured section or website field |

One vendor's qualitative ranking, least to most penalty: link added after comments start, then link in first
comment, then link in body with preview removed, then link in body with preview [S11]. Log placement as a test tag;
your data decides. Link in first comment also costs clicks.

---

## 3. X templates

### 3.1 Thread

```
1/ Hook: claim + payoff. Stands alone.
2/ Context: who this is for, the problem.
3-7/ One step per post. Screenshot or table where it helps.
8/ Recap: the rule.
9/ Soft CTA: follow / bookmark. Link here or in post 1 (test).
```

### 3.2 Reading the open-sourced ranking model [S7]

- Score = sum of (weight x predicted probability). Weights live in code and change; do not quote them.
- Positive actions to design for: reply, repost, quote, share, share via DM, copy link, dwell, profile click, follow.
- Negative actions to avoid: not interested, mute, block, report, scrolling past without dwell.
- Out-of-network multiplier below 1: followers matter; build them with a consistent topic.
- Author-diversity decay: one strong post beats three weak ones in a burst.
- New-author boost: small accounts get a shot, so make the first posts your best.

---

## 4. YouTube detail

### 4.1 Script template

```
TITLE (front-load the search phrase):
THUMBNAIL TEXT (<= 4 words, ESTIMATE):
TEST & COMPARE VARIANTS (2-3):
VIEWER: <one named reader>
PROMISE (one sentence):
HOOK (0-15s): [visual] / [voiceover]
CHAPTER 00:00 ... n: [screen] / [voiceover] / [on-screen text] / [takeaway]
PROOF: [approved numbers + source + OK y/n]
CTA (one):
DISCLAIMERS: anonymized; results vary; no implied partnership
SHORTS CUTS: [timestamp range] -> [hook line] -> [reframe note]
```

### 4.2 Packaging

1. Write 5 titles. Pick 2-3 for Test & Compare if the channel has it [S16].
2. Thumbnail: one face or one screen, 2-4 words, high contrast, readable when small.
3. Title, thumbnail and first 15 s promise the same thing.
4. Description: first 2 lines = what the viewer gets + the primary search phrase. Chapters per [S15].
   Links carry UTM tags.

### 4.3 Retention diagnostics

| Symptom | Likely cause | Fix |
|---|---|---|
| Low impressions CTR, good retention | Weak packaging | Test a new thumbnail or title |
| Good CTR, big drop in the first 30 s | Hook does not match the title | Re-cut the intro to match the promise |
| Steady mid-video decline | Pacing | More visual changes, cut repetition |
| Spike at a timestamp | Rewatch or skip-to | Make it the next video or a Short |
| Shorts: high swipe-away | First 2 s weak | Start on the result, with text on screen |
| Shorts: views up, engaged views flat | Counting change [S19], not growth | Report engaged views |

---

## 5. Analytics sheet columns

```
week | platform | account | post_id | publish_at | pillar | format | hook_type | test_tag |
link_placement | impressions | reactions | comments | reposts_shares | sends | saves | link_clicks |
profile_visits | followers_delta | video_views | engaged_views | avg_view_duration | avg_pct_viewed |
shorts_viewed_pct | yt_ctr | dms_started | calls_booked | trials | web_sessions | revenue |
policy_notice | eng_rate | comment_rate | click_rate | notes
```

Rates are per impression. Use medians per group. Log metric-definition changes in `notes`.

---

## 6. Quarterly check

1. Re-open every policy URL above. Record "last updated".
2. Diff against SKILL.md sections 3 and 7. Propose edits to the user.
3. Re-check items marked UNCONFIRMED.
4. List any policy notices received per platform.
