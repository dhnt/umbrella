# Research: complement the social networks, and one source with many submissions

Research and plan, 2026-12-11. Spec for the backlog sprint "Social creators:
bridge to the agentic home". Planning only. Nothing here starts work before
the owner reviews the sprint. Builds on `research-creator-production-hub.md`
(platform API limits, the production record, boundaries) and does not restate
it.

## The question

How should dhnt and bashy serve creators and influencers in the US and their
followers? Creators publish on TikTok, Instagram, Facebook, LinkedIn,
YouTube and US-hosted community blog portals, some of which are not in
English. Language is not the focus. Creators work from a laptop or outpost
and a phone. Most followers are on phones.

The stance: bashy does **not** rebuild or replace a social network. It
complements every network, and it gives the creator and their following a
gradual, optional path into an agentic experience built on software shaping.

## Archetypes

The archetypes were sampled from public profiles on 2026-12-11. Handles are
not recorded here.

- **Community-portal blogger.** Writes personal essays on a US-hosted
  community blog portal, a few posts a month, and replies to comments by
  hand. Readers ask in comments for links the post mentioned. The writer
  checks read counts and has no monetization. The portal has no API.
- **Short-video creator** (TikTok, Reels, Shorts). Attention-led. A
  link-in-bio is the only outbound path.
- **Photo and lifestyle creator** (Instagram, Facebook). Posts and stories.
  Uses a Page or a professional account.
- **Professional creator** (LinkedIn). Personal brand, articles, services.

## What ships today (checked at source)

| Need | Piece | Where |
|---|---|---|
| Owned home: works, offers, follow, requests, agent JSON, facets | `artisan` starter: `/artisan.json` (`dhnt.artisan/v1`), view `options`, Today rows | `bashy/examples/artisan` |
| Personal brand | `professional` starter | `bashy/examples/professional` |
| Fan community | `club` starter, with `club-notify` as a webhook hook | `bashy/examples/club`, `bashy/examples/club-notify` |
| Public card, signed feed, follow/read/reach | `blogger` skill-script over the `profile`, `feed` and `contacts` verbs | `bashy/examples/blogger/blogger.bsh`, `yoke/pkg/{social,feed,contacts}` |
| A person's daily summary | `today` | `bashy/examples/today` |
| Network facts: reach, official route, access level, terms | app records (`bashy-app-records-v1`) | `bashy/examples/apps/starters.yaml` |
| Video publishing with the creator's own OAuth | `google youtube-upload`, `showcase` | kb `publish-a-video-to-youtube-and-link-it-from-an-app` |
| Hand a link or console to a phone | `bashy share qr`, `bashy app pair` (PWA) | `yoke/pkg/webconsole/pair_cmd.go` |
| Member vs guest shaping; fork-and-upstream copies | shapeware plan R8, R9; Sprint 840 G4 | `plan-shapeware-facets-surfaces-runtime.md` |
| One tree over laptop disk, other hosts and Drive | `trove` mount table | `bashy/examples/trove` |

**Not shipped:**
- a verb that posts to TikTok, Instagram, Facebook or LinkedIn;
- metrics pulls;
- payment;
- a directory search over cards;
- any metadata about a person's apps on their card. Card lookup today is by
  id or email only (`/api/v1/profiles/{id}`, `?email=`).

## Access policy: official API first, then the browser add-on

Owner, 2026-12-11. Few sites offer or maintain an official API, so dhnt and
bashy reach social network data, and any other site's data, by two routes
in this order:

1. **The official API**, where one exists and the person can get access,
   with the person's own credentials (as `google youtube-upload` does).
2. **Otherwise, the bashy browser add-on** in the person's own logged-in
   browser (`bashy browser --mode live`, the live hub and extension in
   `yoke/pkg/browser/live`). This is the route `founder-bootcamp` already
   uses for funding, patent and company sites. The person logs in, and the
   agent navigates, reads and fills. The person handles CAPTCHAs and
   uploads, and clicks the final submit or post. The working lessons are
   in the kb page `social-follow-sessions-agent-prepares-the-page-human-clicks`.

What the add-on route covers:
- reading the person's own posts, their own metrics and the comments on
  their own posts;
- filling a post or a form from an approved draft;
- copying the resulting post URL back into the submission record.

It acts only as that person, in their own session, and only with their go.
It never does bulk collection of other people's data, and never engagement
automation (see Boundaries).

**Sites whose terms forbid automation (owner, 2026-12-11).** Some networks'
terms forbid automated access, including Meta, LinkedIn and TikTok, and
breaking those terms can cost the creator their account. For such a site,
the add-on does not fill or read the page. Instead, the network record
documents the restriction, citing its terms, and the route is the
side-by-side data sheet:
- the original site opens next to a prepared sheet
  (`bashy browser copysheet`, which ships today), with one Copy button per
  field;
- the person copies each value as is, pastes it and submits;
- the agent records the post URL that the person gives back.

The person does all the typing and submitting, which keeps within the
site's policy.

Each target record names its route: `api`, `browser`, `sheet` or `email`,
and states its basis in the site's terms. A record whose official route
needs app review uses `browser` until that access is granted, or `sheet`
if the terms forbid automation.

## Network integration matrix

The routes come from `apps/starters.yaml` (verified 2026-12-03, due for
recheck by 2027-01-02).

| Network | Where the home link goes | Official route (record) | Until then: browser add-on, or the sheet where terms forbid automation (story 1 verifies each) |
|---|---|---|---|
| YouTube | channel links, description | `api`, access `account`: Data API with the creator's own project (`youtube-upload` ships) | n/a |
| Instagram | bio link | `api`, access `account`: Instagram API with Instagram Login, professional accounts | add-on fills the post, the person posts |
| Facebook | Page about, post | `api`, access `review`: Graph API after app review | add-on |
| LinkedIn | profile featured, post | `api`, access `review`: permissions vary by product | add-on |
| TikTok | bio link | `api`, access `review`: Display API; posting needs an audit (unconfirmed) | add-on |
| Community blog portal | post footer, profile | none known | add-on fills the post, the person posts |

Records still to add: community blog portals (generic), Threads, Bluesky,
Substack. Each new network is one record. No network ever needs a new verb.

## General pattern for any network

Three pieces, none of them specific to a network:

1. **Network record (data).** One entry per network: where the link goes,
   the official route and its access level (`account`, `review`, `none`),
   whether the creator's own metrics are available, and the terms that limit
   automation.
2. **One bridge link.** One bare link to the creator's home serves a person
   on a phone and an agent alike. An optional `?from=<network>` lets the
   creator's Today count arrivals per network. The count is the creator's
   own analytics and tracks nobody across sites.
3. **One fan-out step.** One work becomes a draft for every network record.
   Each draft goes out through the official route when the record allows it
   and the creator gives an explicit go. Otherwise the browser add-on fills
   the post in the creator's own browser and the creator clicks post.

Software shaping gives each side something the networks cannot:

- **Followers shape their own view of the creator.** They can filter by
  topic, get a weekly digest, translate, get reminders of sessions, or put
  offers next to their own calendar. No follower can reshape a TikTok or
  Instagram feed.
- **Follower wishes become the creator's roadmap.** A phone guest's wish
  reaches the creator as a request through the existing wish-as-request path.
  The creator shapes the home to answer it and approves, and every follower
  gets the change. Engagement comes through the product, not through likes.
- **Each person keeps their own data and their own assistant.** Followers
  arrive with whichever vendor assistant they already use. The creator's
  audience list belongs to the creator.

## The ladder: networks stay the front door

**Creator** (laptop or outpost, plus a phone):
- The networks stay the attention layer. bashy hosts no feed algorithm, no
  video CDN and no public social graph of its own.
- The owned home is artisan, professional or club, running on the creator's
  outpost. One bare link goes in the bio.
- On the laptop, one work becomes per-network drafts. Comment replies are
  drafted only; the creator sends them.
- The creator's Today shows new followers and requests, drafts awaiting a
  go, and reader questions.

**Follower rungs.** Each rung is optional and none is forced:

0. **Viewer on the network**: sees the link.
1. **Phone guest**: opens the home with no install. Follows, asks or
   requests. A wish becomes a request to the creator. This is the intended
   limited shaping for a guest.
2. **Agent follower**: tells their own vendor assistant (Claude, Gemini,
   ChatGPT) to follow the creator. The assistant reads the agent document
   and the signed feed and brings new works into the follower's day. A bare
   link is enough.
3. **Member with an outpost**: takes their own copy of the creator's app,
   with full shaping and the creator's data as upstream (R9: clone and run,
   then pull).

## The underlying workflow: one source, many submissions

The creator's fan-out is one case of a workflow that many web apps from
before AI serve badly. A person keeps one body of material and submits a
tailored version of it to many destinations. Each destination has its own
form, rules and deadline. Then the person tracks every submission to its
outcome.

| Case | Source of truth | Targets | Outcome tracked |
|---|---|---|---|
| Creator | works, bio, media | social networks, blog portals | posted, link, own metrics |
| Founder funding | pitch, deck, financials, bios | grant programs, accelerators, investors | submitted, interview, decision |
| High-school student | essays, activities, transcript, recommendations | colleges, scholarships | submitted, decision, aid |
| Job seeker | résumé, stories, portfolio | postings, recruiters | applied, interview, offer |
| Open-ended | … | calls for papers, RFPs, listings, vendor portals | … |

Five steps, the same in every case. Each step is data plus agent work, and
the person decides at each go:

1. **Source of truth.** A folder the person owns, on their outpost or on a
   third-party service they own such as Google Drive, mounted by `trove`
   (`dir:`, `dir:PATH@host`, `drive:`).
2. **Targets as data.** One record per destination holds its requirements
   (fields, word limits, attachments), the deadline, the route (`api`,
   `email`, or `browser`, where the add-on fills the portal in the person's
   own browser and the person submits) and the terms.
   A network record is one target kind. Adding a destination means adding a
   record.
3. **Fan out.** One draft per target, made from a pinned source revision.
   When the source changes, every affected draft is marked stale (the rule
   from `usecase-solo-creator-release.md`).
4. **Go and submit.** The person gives an explicit go per submission. Agents
   never type the person's credentials into third-party portals.
5. **Track.** One submission record per target holds the status, the receipt
   (the existing `dhnt.order/v1` shape), follow-ups and the outcome. Today
   shows what is due, what is stale and what is awaiting a reply.

Shaping makes this better than the portals in two ways:
- The person shapes their own tracker, and adds a target kind by wish.
- A target pack can be shared and cloned as upstream data. Examples: a
  counselor's college list, a club's scholarship list, a founder network's
  funder list.

## A cross-network directory graph on dhnt.io

Today a follower's agent cannot ask "what has this creator published, on
which networks, and what can I shape from it?" without first knowing the
outpost address. It learns nothing while the creator's laptop sleeps.

The hub's role is directory and relationship data, and the missing feature
fits that role. The hub holds a graph of what each person chooses to
publish. Its nodes are people and their cards, their handles on each
network, their apps and works, and the posts on each network that link to a
work. Its edges are follows, claimed handles and work-to-post links. The
bytes stay where they are now.

1. **A published index on the card.** The owner's outpost pushes the index;
   the hub never pulls it. For each app it lists the id, starter kind,
   title, `schema`, the agent-document URL on the outpost or satellite, the
   view `options` and facets offered to visitors, topics and `updated`. It
   For a published app (R10 in `plan-shapeware-facets-surfaces-runtime.md`)
   it adds domain, region or locality, institution, audience, license and
   display-only `terms`. It
   also lists a bounded set of recent works, each with title, kind, topics,
   date and `posts[]` as `{network, url}`. Step 5 of the workflow writes
   `posts[]` back. The index is opt-in and uses the card's existing
   visibility and audience variants. It carries metadata only: no content
   bodies, no follower lists, no private fields.
2. **A query API (public wire contract).** Search public cards by name, id,
   network handle, topic, app kind, or `updated` since. Handles are
   self-claimed. A handle counts as verified when the creator puts the card
   link in their network bio, and their own agent checks the bio through the
   official API or the browser add-on in the creator's own browser. The hub
   itself never reads a network.
3. **CLI first.** Publish and search are verbs with `--json`, so they work
   as MCP tools for any vendor's assistant. Artisan and the submissions app
   republish the index when works or posts change.
4. **Viewer-side shaping uses it.** A follower's assistant or own copy
   builds its personal view from the index (schema, options, topics, posts
   per network) and fetches full content from the agent document only when
   the outpost is reachable. One index, one view per person.

**Security** (a hub compromise must not reach an outpost):
- The index is inert data, signed with the owner's feed signing key, and the
  reader verifies the signature.
- Nothing in it executes, and the hub never calls an outpost.
- A forged index can mislead a reader, but it cannot run anything on a
  machine.

The hub side is built in the hosted plane and referenced here only through
the public wire contract. It ships with a release train, not with this
sprint.

## Boundaries

- No automated likes, follows, comments or DMs. No scraping, no follower
  export from a network (followers opt in themselves), and no synthetic
  likeness.
- Drafts by default. Posting happens only through official routes with the
  person's own credentials and an explicit go.
- Content bytes stay on the person's own machines and services. The hub
  holds directory and relationship data only.
- Never tell followers to leave a network. The home adds to it.

## Backlog sprint: stories

1. **This document** (spec). Acceptance: the scrub gate passes, and every
   "ships" claim names a command or file.
2. **One link for people and agents** (rungs 1–2). On a phone, the artisan
   home shows follow and ask first, with a "follow with your assistant" hint
   that points to `/artisan.json` and `/llms.txt`.
   - Acceptance: a contract assertion that a bare URL leads an agent to the
     agent document, plus a check on the mobile surface.
   - It closes as verification only if this already holds.
3. **Artisan works reach followers' assistants** (rung 2). New works go to
   the signed feed through the existing `feed` verb, as `blogger post` does.
   A follower who followed sees them in Today.
   - Acceptance: a cli_test that runs from publish through follow and read
     to a Today row.
   - Acceptance: one follower-shaping fixture, a topic filter, which leaves
     the creator's data and other followers' views unchanged.
4. **One source, many submissions, built generically.** First check what
   `workflow`, `trove` and the `apps orders` receipts already cover, and
   extend those. A new shapeable app covers only what is missing. Working
   name: "submissions"; agents settle the verb names. It has no per-domain
   code: target kinds are data packs, and every step is a CLI verb with
   `--json`.
   - Checkpoint: the reuse check comes back as a short written finding
     for the owner to review before any new app is built.
   - Acceptance: a conform contract and a cli_test through all five steps
     with a fake target.
   - Acceptance: no network calls in the tests, and every submission waits
     on an explicit go.
5. **Two target packs, as data.**
   - The social networks pack (TikTok, Instagram, Facebook, LinkedIn,
     YouTube and a community blog portal), with `artisan share WORK` running
     the generic fan-out over it. It writes per-network drafts, each with a
     link back to the home. Each draft is delivered by the record's route.
     Where a network has a usable official API, that route is used (today
     only YouTube's). Everywhere else the browser add-on fills the post in
     the creator's own browser and the creator clicks post. The resulting
     post URL is recorded.
   - The funding pack, a dogfood for the owner's applications. The public
     repo holds no private funder data.
   - Acceptance: `--json` output, a test per network record, and no network
     calls in the tests.
   - College and job packs are follow-up stories.
6. **The cross-network directory: wire contract, client and verbs.** A
   `docs/` wire contract for the card index and the search query, the client
   in yoke `pkg/social`, bashy publish and search verbs, and artisan and
   submissions republishing on change, with the signature check on read.
   - Acceptance: tests against a fake hub.
   - Acceptance: a follower's view is built from the index alone while the
     outpost is offline.
   - Acceptance: an index with a bad signature is refused.
   - Acceptance: private fields never appear in a search.
   - The hub implementation is a separate hosted-plane story.

**Non-goals:**
- payment;
- metrics pull (gap 2 of the creator-hub note stays there);
- a follower PWA, phone notifications or SMS;
- audience import;
- posting APIs for TikTok, Instagram, Facebook or LinkedIn;
- one-step creator onboarding (recommended for a later sprint).

**Recorded gap, no build planned:** the home is unreachable while the
creator's laptop sleeps. The existing remedy is a satellite or a shaping
host. Story 6 softens the gap for discovery, because the index stays
readable on the hub.
