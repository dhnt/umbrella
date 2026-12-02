---
id: 3f2fae7f4a6b
kind: spike
title: Define and validate a release workflow for one-person creator teams
seq: 3462
status: done
priority: p1
created: 2026-12-02T19:02:07.916221Z
weave: 8
assignee: codex-gpt6-sol
sprint: 773
sprint_id: e6c1073f-dfbd-51db-a602-da637e7f0b14
sprint_title: 'Chain of command and starter workflows: the unattended loop (runner, link provisioning, default triage and research experts)'
closed: 2026-12-02T22:25:51.328143Z
resolution: fixed
closed_by: codex-gpt6-sol-h
---

Research and workflow design only. Use a recurring solo video podcast as the first use case. One owner coordinates episode assets and makes release decisions. Test whether the same workflow transfers to a vlogger or newsletter publisher.

Market evidence: Edison Research reported 167 million monthly U.S. podcast consumers age 12+ in 2026 (https://ssrs.com/insights/the-infinite-dial-2026/). Buzzsprout reported 111,713 active shows in October 2026 (https://www.buzzsprout.com/stats). Audience and show counts convey scale, while the number of solo operators and their willingness to pay remain open.

Acceptance criteria:
- Document the current process from at least three solo operators, including two recurring podcasters and one adjacent creator. Identify the handoffs that cost the most time and the errors that cause rework.
- Produce a paper walkthrough using one sample episode. Cover intake, asset readiness, review, owner approval, and export of drafts and a checklist to the creator's existing tools. Script one plain-language workflow change requiring captions and sponsor disclosure. Show the proposed diff, verification, isolated preview, a blocked release, owner approval, and rollback. Assess whether the scenario can serve as the existing Sprint 772 demo for both OpenAI and Claude, including the workspace-approved reviewer override. Reference docs/plan-tessaro-marketplace-listings.md.
- Define the baseline and measures for a later pilot: hands-on minutes per release, manual handoffs, and missed requirements. Record the evidence that would favor this workflow over a vlog or newsletter release.

Scope ends at research, paper walkthrough, and pilot design. Coding, implementation, integrations, and live publishing are outside this story.

## Market research reference

Research reviewed December 2, 2026. A one-person team has one accountable operator and approver. Contractors, guests, and vendors can participate. Census establishments, accounts, active shows, practitioners, audience, and spending measure different things. Platform populations overlap, and reporting periods and geographies vary. The figures cannot be added into a total addressable market. The share of recurring creators operating solo and their willingness to pay for a configurable workflow remain unmeasured.

### U.S. operator-side scale

The 2024 Census recorded 32.0 million nonemployer establishments, including 27.6 million sole proprietorships. The selected industries below are ranked by establishments without paid employees. Each count covers the entire industry category. [Census national dataset](https://www2.census.gov/programs-surveys/nonemployer-statistics/datasets/2024/historical-datasets/nonemp24us.zip) · [Census methodology](https://www.census.gov/newsroom/press-releases/2026/2024-nonemployer-statistics.html)

| Rank | U.S. industry | Establishments | Examples |
|---:|---|---:|---|
| 1 | Retail trade | 2.18M | Handmade goods, resale, print-on-demand, digital downloads, specialty stores, subscription boxes |
| 2 | Services to buildings and dwellings | 1.91M | Cleaning, lawn care, landscaping, pressure washing, property maintenance |
| 3 | Personal care services | 1.54M | Hair styling, barbering, nail and beauty services |
| 4 | Management, scientific, and technical consulting | 1.19M | Fractional operations, marketing strategy, research, analytics, process design |
| 5 | Independent artists, writers, and performers | 1.12M | Writing, illustration, music, performance, voice acting, media production |
| 6 | Educational services | 925K | Tutoring, language instruction, test prep, courses, workshops |
| 7 | Real estate agents and brokers | 820K | Independent brokerage, listing coordination, buyer follow-up |
| 8 | Accounting, tax prep, bookkeeping, and payroll | 405K | Document collection, bookkeeping, monthly close, tax prep |
| 9 | Computer systems design and related services | 335K | Freelance development, automation, integrations, website maintenance |
| 10 | Specialized design services | 284K | Graphic design, branding, interiors, product design |
| 11 | Photographic services | 244K | Portraits, weddings, product or real estate photography, proofing and licensing |
| 12 | Advertising, PR, and related services | 221K | Social media management, copywriting, PR, campaign production |

Etsy offers the strongest direct evidence of one-person operation. Its 2025 filing reported 5.6 million active sellers and 86.5 million active buyers worldwide. Its seller census reported that 89% are businesses of one and sellers spend an average of 48% of business time on administrative tasks. Applying the survey share to the later seller count implies roughly 5 million solo seller accounts, a directional estimate that may include multiple shops run by the same person. [Etsy 2025 annual report](https://investors.etsy.com/sec-filings/all-sec-filings/content/0001370637-26-000019/etsy-20251231.htm)

### Creator markets and demand

| Use case | Operator signal | Audience or spending signal |
|---|---|---|
| Vlogger or video educator | 3M+ YouTube Partner Program creators globally, including teams | 84% of Americans age 12+ used YouTube monthly in 2026 across all formats. [YouTube](https://blog.youtube/news-and-events/youTube-partner-program-updates-2027-new-opportunities-earn/) · [Edison](https://ssrs.com/insights/the-infinite-dial-2026/) |
| Short-form influencer, reviewer, affiliate creator, or freelance UGC producer | 500K+ enrolled in YouTube Shopping globally as of July 2025, one slice of creator commerce | 51% of U.S. adults reported using Instagram and 37% TikTok in 2026. IAB projected $44B in U.S. creator ad spending for 2026 across formats. [YouTube](https://blog.youtube/news-and-events/earn-more-with-brand-partnerships/) · [Pew](https://www.pewresearch.org/internet/fact-sheet/social-media/) · [IAB](https://www.iab.com/insights/2025-Creator-economy-ad-spend-strategy-report/) |
| Audio or video podcaster | 111,713 active Buzzsprout shows in October 2026, including shows run by teams | 167M monthly U.S. podcast consumers age 12+ in 2026 and 1B+ monthly podcast viewers on YouTube globally. [Buzzsprout](https://www.buzzsprout.com/stats) · [Edison](https://ssrs.com/insights/the-infinite-dial-2026/) · [YouTube](https://blog.youtube/news-and-events/new-youtube-premium-features-podcast-fans/) |
| Livestreamer | 21M active Twitch streamers, with an unspecified counting window | 105M average monthly Twitch visitors in its 2023 global benchmark. [Twitch Developers](https://dev.twitch.tv/) · [Twitch Ads](https://www.twitch.tv/p/advertise) |
| Newsletter publisher or membership operator | 50K+ paid Substack publications and 300K+ Patreon creators | 5M+ paid Substack subscriptions and 10M+ fans paying monthly on Patreon. A reader can hold multiple subscriptions. [Stripe’s Substack case study](https://stripe.com/en-se/customers/substack) · [Patreon](https://www.patreon.com/about?l=en-gb) |
| Course creator or professional coach | 91K+ Udemy instructors at year-end 2025 and an estimated 123K professional coaches globally in 2025 | 84M+ learners reached on Udemy and $5.34B in estimated annual professional coaching revenue. [Udemy](https://www.sec.gov/Archives/edgar/data/1607939/000160793926000034/udmy-20251231.htm) · [ICF](https://coachingfederation.org/resources/research/global-coaching-study/) |
| Independent musician | 13.8K+ artists generated at least $100K in Spotify royalties in 2025, which can be shared among multiple rights holders | 788M monthly Spotify users across services in Q3 2026. [Spotify Loud & Clear](https://newsroom.spotify.com/2026-03-11/loud-and-clear-music-economics-highlights/) · [Spotify earnings](https://newsroom.spotify.com/2026-10-22/spotify-q3-2026-earnings/) |
| News influencer or local publisher | Solo-operator count unavailable. Formats include neighborhood news, beat reporting, sports analysis, and trade publications. | 21% of U.S. adults regularly got news from social media influencers in 2025. [Pew](https://www.pewresearch.org/journalism/fact-sheet/news-influencers-fact-sheet/) |
| Self-published author or audiobook creator | Solo-operator count unavailable. Formats include fiction series, how-to books, webcomics, and paid serials. | $69.4M in Amazon KDP Select author earnings in August 2026, a monthly payout. [Amazon KDP](https://kdp.amazon.com/en_US/select) |
| Freelance professional services | U.S. nonemployer consulting, design, and software counts appear above. | Upwork alone reported 785K active clients at year-end 2025. [Upwork](https://investors.upwork.com/news-releases/news-release-details/upwork-reports-fourth-quarter-and-full-year-2025-financial) |

Additional use cases with unresolved solo sizing include indie games, micro-SaaS, plugins, paid datasets, directories, job boards, stock assets, 3D-print patterns, event production, pet care, home repair, and virtual assistance. Common workflows include preparing releases, updating listings, managing bookings, and handing off client work.

### Tessaro workflow priority

This is a judgment ranking based on frequency, coordination burden, measurable outcomes, and fit with Sprint 772's existing software-shaping demo.

| Rank | Workflow | Reason |
|---:|---|---|
| 1 | Recurring video podcast release | One episode has a clear finish and linked media, notes, clips, captions, and sponsor obligations. Stale assets and missed approvals make good verification cases. |
| 2 | Vlog or educational video release | The workflow transfers to footage, captions, thumbnails, descriptions, and short-form variants. |
| 3 | Newsletter or membership issue | Source checks, sponsor placement, preview, and issue approval offer a simple text-only comparison. |
| 4 | Etsy or digital-product drop | Strongest evidence of solo operation. Listing readiness is a bounded workflow, with inventory and fulfillment introducing dependencies beyond the initial demo. |
| 5 | Sponsored influencer or UGC delivery | Briefs, deadlines, deliverables, and revisions are measurable. External client approval adds a dependency. |
| 6 | Consultant or freelancer client delivery | Strong operator and buyer evidence. Deliverables and approval practices vary widely by trade. |
| 7 | Course update or coaching cohort launch | Easy to preview and verify. Release frequency depends on the operator's teaching model. |
| 8 | Livestream recap and highlights | Post-stream clips and sponsor recaps can be reviewed as a batch. Live production adds real-time dependencies. |

The product hypothesis is that a solo creator values changing their own release workflow and checking that change before it takes effect. Riverside and Descript already offer clip and caption generation, and Riverside also offers show notes and social copy. The paper walkthrough should test the value of the configurable release process, using media outputs from the tools operators already use. [Riverside](https://support.riverside.com/hc/en-us/articles/13315511579037-AI-Tools-Overview) · [Descript](https://www.descript.com/tools/podcast-clips-generator)

Conductor triage (2026-12-02): moved from Sprint 772 to Sprint 773 as a use-case validation of the starter workflows (video-production, share-and-shape). Owner rule: sprint closure never depends on people, so 'document the current process from at least three solo operators' is satisfied from public sources (published creator workflows, tool documentation, forums) with the paper walkthrough on one sample episode; live interviews are optional after go-live. Validate by reshaping the existing starters (no new example), as done for the classroom case.

## Rescope (conductor, 2026-12-02; directive #2: use cases are reshaped copies of the ONE default workflow)

Deliver `docs/usecase-solo-creator-release.md` (umbrella; abstract in docs/README.md, a line in docs/INDEX.md):

1. Current process of solo podcasters/vloggers/newsletter writers from PUBLIC sources only (no interviews), cited.
   Name the costly hand-offs and rework causes.
2. The reshaped owner copy: a YAML diff against bashy's `default` starter (`bashy workflow show default` on bashy
   main b9611476+): steps for intake, asset readiness, review, owner approval, export of drafts and a checklist to the
   creator's existing tools. It must stay solo-first (owner holds every role) and grow by `bashy workflow link`.
3. Paper walkthrough of one sample episode, including the plain-language wish "require captions and sponsor
   disclosure" → proposed diff, check, preview, a blocked release, owner approval, undo.
4. Whether this scenario serves as the Sprint 772 demo for both OpenAI and Claude, with the reviewer override
   (docs/plan-tessaro-marketplace-listings.md).
5. Pilot baseline and measures (hands-on minutes per release, manual hand-offs, missed requirements).

Paper and research only. Public repo: no hostnames, ids or home paths. Trailers: `Sprint: #773`, `Story: #3462`,
`Story-ID: 3f2fae7f4a6b`, `Agent: <you>`.
