# PixelStaff free skills

PixelStaff offers free AI agent teams and skills for agentic marketing, for use in your own AI agent.
Browse them all at [pixelstaff.ai/skills](https://pixelstaff.ai/skills/).

Free agent skills for agentic marketing, from [PixelStaff](https://pixelstaff.ai). Each folder is a skill your
agent reads: a `SKILL.md` plus any reference files. They work in Claude Code, Claude, Cursor, Codex and OpenBot.

## Install

Claude Code, one skill:

```sh
mkdir -p ~/.claude/skills && cd ~/.claude/skills
curl -sL https://pixelstaff.ai/downloads/<slug>.zip -o s.zip && unzip -o s.zip && rm s.zip
```

Or clone everything:

```sh
git clone https://github.com/PixelStaff/pixelstaff-skills
cp -r pixelstaff-skills/skills/* ~/.claude/skills/
```

Some skills can also use a hosted PixelStaff connector (MCP) for live data. Hosted connectors are in testing or coming soon and are not on sale yet, so there is nothing to install. Most skills here work without one: give your agent the files you export or paste. Amazon Ads cannot be connected yet. Check [pixelstaff.ai](https://pixelstaff.ai) for a connector's status before you rely on it.

## Skills

| Skill | What it does | Hosted MCP (in testing or coming soon, not on sale) |
|---|---|---|
| [Amazon bid and placement review](skills/amazon-bid-placement-review/SKILL.md) | Review bids, top-of-search and product page multipliers, budgets and bidding strategy for one campaign or keyword group. Five signals before any move. | retail-media |
| [Amazon product research (go / no-go)](skills/amazon-product-research/SKILL.md) | Go/no-go on a new Amazon product: gates, demand, competition, break-even ACoS and target landed cost, review mining, and a sourcing-ready spec. | - |
| [Amazon search term review](skills/amazon-search-term-review/SKILL.md) | Weekly Sponsored Products search term review: harvest winners to exact, negate waste, using break-even ACoS, keyword groups and organic rank. | retail-media |
| [Cold email playbook](skills/cold-email/SKILL.md) | B2B cold email end to end: ICP and tiers, verified lists, domains and warmup, SPF/DKIM/DMARC, copy, sequences, A/B tests, compliance by region. | - |
| [Invoicing and bookkeeping discipline](skills/invoicing-bookkeeping/SKILL.md) | Correct invoice drafts, AR aging and dunning, recurring billing checks, transaction categorization, payout tie-outs and a 5-day month-end close. | - |
| [LinkedIn lead magnets](skills/linkedin-lead-magnets/SKILL.md) | Turn your know-how into a LinkedIn lead magnet, pick a delivery mode that keeps reach, deliver by DM and convert requesters to calls or trials. | - |
| [LinkedIn outreach (SDR)](skills/linkedin-outreach/SKILL.md) | LinkedIn prospecting for any B2B offer: profile, ICP tiers, safe invite caps, notes, first DMs, follow-ups, comments and weekly KPIs. | - |
| [Meeting notes to client pages](skills/meeting-notes/SKILL.md) | Turn recordings, transcripts or recap emails into dated notes on the right client page: decisions, action items with owners and due dates, no duplicates. | - |
| [Email newsletter playbook](skills/newsletter/SKILL.md) | Plan, write and grow an email newsletter on any ESP: editions, subject lines, welcome sequence, deliverability and compliance. | - |
| [Outbound reply management](skills/reply-management/SKILL.md) | Triage cold email and LinkedIn replies: classify, handle objections, draft answers, set dated follow-ups, revive quiet threads, suppress opt-outs. | gmail |
| [Report builder: chat + shareable HTML](skills/report-builder/SKILL.md) | Turn any table of data into a chat markdown report plus one offline HTML file with KPI cards, sortable tables and SVG charts. No installs needed. | - |
| [Social media content playbook](skills/social-media-content/SKILL.md) | Plan, draft and measure organic social: pillars, calendar, hooks, formats and cadence for LinkedIn, X, YouTube, Instagram and TikTok. | - |
| [Target.com search results check](skills/target-serp-check/SKILL.md) | Clean-browser Target.com SERP snapshot: organic vs sponsored slots, share of shelf, badges and competitors, with a week-over-week diff. | - |
| [Video shorts maker](skills/video-shorts/SKILL.md) | Script, voice, animate, caption and render original vertical shorts for TikTok, Reels and YouTube Shorts with Remotion or ffmpeg. | - |

Skills and full agent teams (Amazon, retail media, social, SEO, sales, finance and more) are free. Only the hosted
connectors have paid plans, and those are not on sale yet. See [pixelstaff.ai](https://pixelstaff.ai).

## License

MIT. Skills are templates: edit them, fork them, write your own.
