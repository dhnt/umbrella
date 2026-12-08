# Design note: the agentic-era experience — today, chat and shopping

Design note of 2026-12-08, on the owner's request. It records a survey and a
design. It authorizes no code, no sprint and no change to the dhnt sentences;
see [What this note does not do](#what-this-note-does-not-do).

## The question

People will reach everything through the vendor assistant they prefer. Given
the stack that exists (the hosted plane, satellites, outposts, bashy tools and
software shaping), what should three everyday experiences be?

- (a) chatting with family and friends;
- (b) shopping online;
- (c) the first page of the day: where a person starts, and returns a few
  times to catch up. Before the internet this was the desktop, the app
  launcher and the file explorer. In the internet era it was the browser and
  its bookmarks. It needs a name every agent understands.

## Owner decisions (2026-12-08)

- The word is **today**.
- A person's today is served at both `dhnt.io` and `niwota.info` to its
  signed-in owner. `niwota.info/ID` stays the face other people see.
- **Every app of this experience lives in bashy `examples/`**, so that every
  bashy user can shape their own experience. None of it is bashy core, and
  none of it is a hosted-only page. This covers today, chat, shopping, tasks
  and any app added later.
- **Each app can also be shaped by a group or team.** The team's version is
  the team space app, at `niwota.info/teamspace/OWNER/GROUP`, the team
  counterpart of the personal page.

## What exists

Read at source on 2026-12-08; nothing was run except `--help` on the commands
named. Almost everything needed exists. The design composes it.

| Need | Exists | Where |
|---|---|---|
| Conversation | `bashy chat send/read/hello/introduce`, `bashy meet` rooms, room cards, a delivery buffer for a host that is offline | `bashy/internal/agentos`, `yoke/pkg/meet`, [chat-delivery-buffer-wire.md](chat-delivery-buffer-wire.md) |
| People | contacts, a profile card per circle, circles, groups, team space, invitations | `yoke/pkg/contacts`, `yoke/pkg/social`, [design-contact-card.md](design-contact-card.md) |
| One to many | the signed feed: post, follow, read | `yoke/pkg/feed`, `bashy/examples/blogger` |
| A person's decisions | `bashy approve request`, `bashy ask`, the board's Needs-you, the chain of command | `yoke/pkg/ask`, `yoke/pkg/team`, `yoke/pkg/board` |
| Catching up | catch-up briefs for a room (`bashy meet brief`), `bashy inbox`; a weekly digest is a proposal | [design-genie-live-agent-auto-activities.md](design-genie-live-agent-auto-activities.md) |
| Apps | `bashy apps discover/suggest/add/build/list`, the gateway's `apps_list` and `app_open`, a replaceable launcher | `bashy/examples/apps`, `bashy/examples/launcher`, [design-portal-discovery.md](design-portal-discovery.md) |
| Selling | the storefront starter: catalog as data, orders, bookings, no payment | `bashy/examples/storefront` |
| Sites an agent can read | `bashy site explore/attach`, the in-page agent block, a site's own MCP endpoint | [agent-ready-sites.md](agent-ready-sites.md) |
| Shaping | wish, candidate, verify, preview, approve, undo; a shaped app is registered with `bashy app add --type shaped` | `bashy/docs/software-shaping.md` |
| The public face | the profile page at `niwota.info/ID`, shapeable per circle | [design-niwota-profile-page.md](design-niwota-profile-page.md) |
| A shared language | the dhnt sentences and the words with a precise meaning | the dhnt language repository, `sentences.md` |

Gaps that matter here:

1. No daily page or digest exists as a named thing.
2. A member with no outpost cannot chat, join a circle or follow a feed from
   an assistant. This is Sprint 813 story S1 and it blocks the beta.
3. Nothing ties buying together. Discovery, a money approval and an order
   exist as separate pieces.
4. The room tools have run across vendors on fakes only.

## Rules already decided that this design keeps

- Vendor assistants are the portal, and no single vendor is
  ([design-agent-ui-portal.md](design-agent-ui-portal.md)).
- Every app has three faces: a verb, a card generated from its manifest, and a
  full view.
- The hosted plane holds relationship data and references, never content.
- People view; agents change; a change to a UI comes by shaping.
- A person answers four kinds of question only: go or no-go, credential,
  policy, budget.
- No catalog and no launcher chrome. Chat apps are a legacy of the era before
  assistants. bashy builds apps and is not one.

## One stack, no other dependencies

Owner guideline, 2026-12-08, general and not only for this design: **every
dhnt operation runs in the one dhnt and bashy stack, reached through the
person's vendor assistant.** There is no other dependency. Where an
operation does need something outside the stack (a store, a service, a
program), that thing is registered with bashy as a tool, and the operation
uses it only as that tool.

## Seven principles

1. **The assistant is the door; today is the room a person walks into.** A
   person does not open an app to find out what happened. Their agent has
   read everything and shows what is left for them.
2. **It ends.** Today has a last line: "You are caught up". There is no
   endless scroll, no ranking the person did not choose and no advertisement.
3. **Agents read, people decide.** Every item is either a decision, answered
   in one tap with no model turn, or something to view.
4. **Summary first, source one step away.** Each item is a card. The source
   in full is behind a link and loads from the owner's machine, not through
   the vendor's model.
5. **Each person's agent stands for them, and says so.** A message is marked
   as from the person or from their agent on their behalf.
6. **Mine.** Each experience is a shaped app from `examples/`. A person
   changes it by asking; only theirs changes; it can be undone.
7. **The same thing on every surface.** A verb in a terminal, a card in any
   assistant, a full page on the web. The page is the guest door for a person
   without a paid assistant.

## (c) today

### The word

Proposed for "Words with a precise meaning" in the dhnt sentences:

> **today** — one person's page for now: what needs their answer, what is new
> since they last looked from their people, their work and what they follow,
> and their apps. Their own agent composes it on their own machine. It ends,
> and it changes only by shaping.

### The sentences

Proposed as a new situation, "S. Serving your person". Proposed, not yet
polled: the spelling stands or falls by the usual cold poll of agents across
vendors when a sprint takes this up.

| # | Say | You get |
|---|---|---|
| S1 | `bashy today --json` | this person's today: sections `needs_you`, `people`, `work`, `following`, `apps`; each item has a source, a time and the next command; items are those since `last_seen` |
| S2 | `bashy today seen` | the last-seen mark moved to now, after the person has looked |
| S3 | `bashy shape wish today "WISH"` | a change to this person's today, as a candidate to preview and approve |

A person says it in their own language ("what is my today", "catch me up",
"good morning"). The agent says S1 for them.

### What is on it

Five sections in a fixed order. An empty section is not shown.

| Section | Holds | Composed from |
|---|---|---|
| Needs you | open questions of the four kinds, each with the agent's recommendation and one-tap answers | `bashy approve`, the board's Needs-you |
| People | one brief per room or chat that has something new: decisions, questions put to you, a link to the room card | `bashy chat read`, `bashy meet brief` |
| Work | what your agents finished, changed or are blocked on; open orders | `bashy inbox`, `bashy todo list`, handoffs |
| Following | new signed posts from the people, shops and news sources you follow, grouped by source in the order you set | `bashy feed read` |
| Apps | your registered apps as generated cards, and at most one suggestion | `bashy apps list`, `bashy apps suggest` |

Then one line: "You are caught up", with the time of the next check.

News and entertainment are sources the person follows. Nothing is injected.

### How it would be built

- A Bash# skill-script in `bashy/examples/today/`, registered by
  `bashy/examples/defaults` as `bashy apps` is. It calls the existing verbs
  with `--json` and merges the answers. The only new state is the last-seen
  mark.
- It is registered as a shaped app, so its card is generated from its
  manifest and its full view is the page. A person shapes their own copy.
- `dhnt.io` and `niwota.info` both show today to their signed-in owner. The
  hosted side serves the index and reads the composed page from the owner's
  machine by reference, the same single-object read the profile page uses.
  With the machine offline it shows only what the hosted plane itself knows,
  and says so.
- A person with no outpost gets the same limited today through the gateway
  tools of Sprint 813 story S1.
- One notification when Needs you is not empty; never one per message.

## (a) Chatting with family and friends

- **Send by intent.** "Tell Mom I will be late" becomes `bashy chat send`. No
  chat app is opened or adopted.
- **Read by brief.** A person reads the People section of today, not a
  scroll. The room card holds the record word for word, and the room on the
  hosting machine stays the conversation of record.
- **Agents answer for their person, in the open.** A member's agent may
  answer a routine question inside the circle's boundary ("is Saturday
  free?"). The answer is marked as on behalf. Anything else goes to its
  person as a Needs you item, through the chain of command.
- **A quick answer costs no model turn.** Yes or no, a reaction and a poll
  vote go straight from the card.
- **Things, not message blobs.** A plan, a list, a poll or photos live in the
  family's team space app, and the room points at them.
- **Each reads in their own language.** The reader's agent translates.
- **New people arrive by hello and introduction** (sentences T10 to T13).
  There is no directory and no search of people.

The family experience is a starter in `bashy/examples/` built on
`bashy/examples/team-space` with a family working style, so each family
shapes its own.

Small new work, each to be checked at source before a story is written: the
on-behalf mark on a room post, the family working style as data, room briefs
readable by `today`.

## (b) Shopping

The buyer's agent meets the seller's agent. The person only decides.

1. **A need in words.** "I need a 700x25 tube by Friday, under 15 dollars."
2. **Find.** The agent runs `bashy apps discover` and `bashy site explore`.
   A shop built from the storefront starter describes its catalog, its terms
   and its order tool itself. Other shops fall down the existing ladder of
   routes: an API, the person's own browser, a guide.
3. **Compare.** One card with a few offers. Each has a price, a source and a
   date. The ranking explains itself and no place on it is paid for. The
   person's profile stays on their machine.
4. **Decide.** One budget question with a recommendation (sentence P4).
5. **Order.** The agent places the order with the shop's own order tool. In
   the beta this is a reservation or a pickup order. Payment is the shop's
   own checkout, opened by link; a shop owner adds more by shaping.
6. **Follow through.** The order is an item in Work on today. Questions go to
   the shop's room. Arrival or pickup closes it.
7. **Standing wishes.** "Tell me when a used road bike in my size appears."
   The agent follows shops' signed feeds and raises a match in Following.
8. **Reputation.** The outcome is recorded against the seller's agent with
   `bashy capability record`. This serves requirement 6 of
   [design-dhnt-agent-community-requirements.md](design-dhnt-agent-community-requirements.md).

The seller's side is `bashy/examples/storefront` with the feed recipe of
`bashy/examples/blogger`: the catalog as data, a public card on
`niwota.info`, new arrivals as signed posts, and orders arriving in the
owner's own today. The buyer's side is a starter in `bashy/examples/` too.

Small new work: one order record format shared by the storefront and today,
and a wish list file the agent matches feeds against. No payment.

## Where each piece lives

| Experience | Starter in `bashy/examples/` | State |
|---|---|---|
| today | `today/` | new |
| Chat, family and friends | on `team-space/` | a working style and a recipe to add |
| Shopping, seller | `storefront/`, `blogger/` | exist |
| Shopping, buyer | on `apps/` | a recipe to add |
| Tasks | on `board/` and `bashy todo` | a starter to add |
| Any later addition | its own folder | follows the same rule |

Each is a registered, shapeable app with a verb, a generated card and a full
view. Capabilities they need from bashy arrive as verbs, typed tools and data
formats, never as pages inside bashy or yoke.

### One app, two audiences

Every app above is shaped at two levels with the one existing shaping
workflow, keyed by audience as the profile page already is.

| Audience | Who shapes | Served at | Shows |
|---|---|---|---|
| One person | that person | `dhnt.io` and `niwota.info`, signed in | their own today, chats, orders and tasks |
| A group or team | whoever the team's working style allows | `niwota.info/teamspace/OWNER/GROUP` | the team's today: what needs the team, its room in brief, its tasks, its shared orders and its apps |

- The team's version is the team space app; nothing new is hosted beyond the
  team space route already planned.
- A person's own shaping sits on top of the team's and never changes it for
  the others. A team default only fills what a member never set.
- A team's today feeds its members' own: an item that needs one member
  appears in that member's Needs you.
- The word **today** and sentence S1 cover both: `bashy today --json` is the
  person's; a team's is the same app opened for the group.

## Where app data lives

Owner rule, restated 2026-12-08 for this design: **the hosted plane never
stores data that belongs to an app.**

- The order record, the wish list, the last-seen mark, a composed today, a
  catalog, tasks and anything else one of these apps keeps live on the
  person's outpost, or on the owner's satellite for a team or a shop,
  whichever fits.
- The hosted plane keeps only what coordination needs: identity and
  relationships, routing and references, the ledger and telemetry.
- Why: a person can add or change their own apps at any time with no change
  on the hosted side, and the hosted plane carries no per-app load as the
  number of apps and users grows.
- So a format such as the order record is a contract between two apps (the
  shop's and the buyer's today), carried between their hosts. It is never a
  hosted schema or table.
- This also bounds the offline case above: with the owner's machine offline,
  a today shows only coordination facts the hosted plane already has, such
  as an open approval. It never shows a stored copy of app data.

### The person's own choice of storage

Owner note, 2026-12-08: where an app keeps its data is the person's choice,
and they make it by shaping their own version after release.

- A person may ask for a shopping list kept and shared in their online
  drive, or for their tasks saved in the task service they already use.
  Their agent shapes their copy of the app to do so with bashy tools only
  (bashy is all you need): the tools bashy ships, and new custom tools the
  person registers with bashy (`bashy commands add`, `bashy apps add` or
  `bashy apps build`), with the person's own sign-in and tokens in
  `bashy secret`. An app never reaches a store by a path outside bashy.
- Such a version is that person's (or that team's) improved today, chat,
  shopping or tasks. Nobody else's changes.
- **The starters need not be concerned.** A starter keeps its data in plain
  files on the outpost or satellite and has no storage options, no adapters
  and no settings for this. Choice of storage is a result of software
  shaping, not a feature of the starter.
- The rule above still holds: whichever store the person chooses is theirs,
  and the hosted plane holds none of it.

## What this note does not do

It changes no sentence and adds no word to the official list; the word and
the three sentences are proposals. It files no sprint and no story. It
authorizes no code in bashy, yoke or the hosted plane. A concept mock-up of
the three experiences was made for the owner's review and is kept outside
this repository.
