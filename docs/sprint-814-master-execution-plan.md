# Sprint 814 master execution plan: today, the agentic-era starter apps

Status: active from 2026-12-08, rescoped with the owner (see Rescope). Manager:
claude-opus5.5 (also Sprint 813). **Wave 1 ships in the Sprint 813 release train
(bashy rc.48, hosted v0.18.93)**, before the final tag and the full gate runs. Design of record:
[design-agentic-ux-today.md](design-agentic-ux-today.md).

## Rescope (owner, 2026-12-08)

Owner direction: today is the landing page of the agentic dhnt user
experience (DUX), the counterpart of a web portal or a desktop app launcher.
It is **the main entry when a person is signed in at dhnt.io or niwota.info**,
and **the starter view when a person in a vendor assistant asks it to connect
to dhnt.io**. The DUX is coherent whatever the vendor assistant or its version
(desktop, browser, terminal): differences are allowed only where a surface
lacks support. Where an assistant cannot show an app inline (dots and Duet
today, and every terminal), the agent uses the alternative bashy provides: the
full view in a bashy window on the person's machine, `bashy form` for answers,
or a terminal render. bashy ships a kb page and a Bash# skill-script that tell
any agent which to use.

Wave 1, delivered before the rc.48 tag: T1, T2, T6, T7, T8 and the new T9.
Wave 2 moves to Sprint 815 (backlog): T3 (chat by intent, on-behalf mark),
T4 (shopping), T5 (tasks starter). Reason: they extend today's sections but
are not needed for the landing page; keeping them out keeps the release train
to one more day.

### The today contract (T1 owns it; T2, T7 and T9 build against it)

`bashy today --json` prints one object: `{"schema":"dhnt.today/v1",
"owner":ID, "generated_at":TIME, "last_seen":TIME, "sections":[{"id":
"needs_you"|"people"|"work"|"following"|"apps", "title":TEXT, "items":[{"id",
"source", "time", "title", "summary", "next":COMMAND, "answers":[{"label",
"command"}]}]}], "caught_up":TEXT, "limited":BOOL, "limited_reason":TEXT}`.
Empty sections are omitted; order is fixed. `answers` exist only on
needs_you items and run with no model turn. The fixture
`examples/today/testdata/today.json` is the shared example every story tests
against.

### Surfaces (T9)

| Surface | Detected from | Shows today as |
|---|---|---|
| Assistant that shows MCP App cards (catalog `cards: "yes"`: ChatGPT and Claude, desktop and web) | the client name at initialize, looked up in the vendor catalog | inline card `ui://bashy/today` (local MCP) or `ui://dhnt/today` (gateway) |
| Assistant without cards (dots, Duet, and others until verified) on a machine with bashy | same | the full view opened in a bashy window on the person's machine (the app console's page), answers by `bashy form` |
| Assistant without cards and without an outpost | same | the signed-in page at dhnt.io, linked from the reply; the reply also carries the sections as text |
| Terminal (TUI agents, a person in a shell) | no MCP client, or a terminal surface | `bashy today` text render: the same sections and order, numbered answers |
| Web, signed in | dhnt.io and niwota.info root | the same page (T7) |

The content (sections, items, order, answers) is identical on every row.
Adding a vendor's card support is one catalog edit.

**Same experience whatever the tool (owner, 2026-12-08).** A person who starts
the day with today in a terminal agent should get a very close experience in
that vendor's desktop app, and in another vendor's tool (Claude versus Codex).
Acceptance for T9 and T8:

1. bashy renders today, never the model: the card, the window page and the
   terminal output all come from bashy, and the tool reply, the kb page and
   the skill-script tell the agent to show it as-is, not paraphrased.
2. One layout: the terminal render mirrors the card (title, the same sections
   in the same order, the same item lines, numbered answers in place of
   buttons, the caught-up line). The card and the window share one HTML view,
   and `bashy today --open` opens that view from a terminal.
3. T8 compares the outputs for fake Claude, Codex, ChatGPT, dots and Duet
   clients and a terminal: the same items, order and wording.

**Surface gaps and their workarounds (owner, 2026-12-08).** Each surface
lacks something; bashy covers the gap with an alternative technique, and a kb
page plus a Bash# skill-script tell any agent which one to use. This applies
to every dhnt view, not only today: today, a chat or meet room, a form.
Example from the owner: an out-of-band chat window is easy in dots or Duet in
the browser but hard inside Codex CLI or Claude Code, so there the agent runs
`bashy meet serve ROOM` and opens a local browser tab with the same chat/meet
interface. The kb page keeps a register (view x surface -> technique). A gap
with no known technique is filed as a todo labelled surface-gap and discussed
with the owner before anything is built for it.

**Browser first, KISS (owner, 2026-12-08).** Spend little on implementation;
only account for the surfaces' differences. Support browser-based access
first, the majority of people: assistants that show bashy web apps inline
(ChatGPT, Claude: the today card) and Duet or dots in the browser (a link to
the signed-in today at dhnt.io, T7). Terminal support comes later; the
`bashy today` text render that exists is enough for now.

**First surfaces (owner, 2026-12-08): browser-based UIs in the vendors'
desktop apps, and the vendors' native mobile apps.** Rule: the inline card
where the app shows cards; otherwise a link to the signed-in today at dhnt.io.
Mobile apps take the link (opened in the phone's browser) until a vendor's
mobile cards are verified; that is one catalog edit. The dhnt.io page and the
card are responsive and work on a phone (one column, tap-sized answers).

**Release scope (owner, 2026-12-08, after a survey of the Claude and Codex
desktop apps).** This release supports today only on vendor assistant surfaces
that natively render inline web apps: the catalog's `cards: "yes"` (ChatGPT
and Claude, web and desktop). Every other surface gets the same sections as
plain text with a note that the inline view is not supported there yet.
Extending today to other surfaces (Duet and dots, mobile apps, Codex desktop
once its inline rendering is reliable, terminals) is planned later, as a
sprint of its own; the kb page's register lists them as later.

## Goal

A person asks their vendor assistant for their today and gets one finite page
of what needs them and what is new. It is built from starter apps in bashy
`examples/` that they, or their team, can shape.

## Owner direction (2026-12-08)

- The word is **today**; the verb spelling is confirmed by the usual cold
  poll of agents across vendors.
- Every app (today, chat, shopping, tasks, later additions) is a starter in
  bashy `examples/`, shapeable by a person and by a group or team. The
  team's version is the team space app at `niwota.info/teamspace/OWNER/GROUP`.
- A person's today is served at both `dhnt.io` and `niwota.info`.
- The hosted plane never stores app data. It lives on the outpost or the
  satellite.
- A person's choice of another store (an online drive, a task service) is
  made by shaping after release, with tools registered in bashy. The starters
  carry no storage options.
- Every operation runs in the one dhnt/bashy stack through the vendor
  assistant; an outside dependency is a registered bashy tool.

## MVP

Compose what exists. One new command (`bashy today`), one new data format
(the order record), and wiring. Anything a story finds already present is
only wired and tested.

## Stories

| | Story | Priority | Repositories | Depends on |
|---|---|---|---|---|
| T1 `6c3145db` | today starter: the poll, the five sections from existing verbs, `today seen` | p0 | bashy | none |
| T2 `d2c0b17f` | today is a shaped app for a person and for a team | p0 | bashy | T1 |
| T3 `a8c57f10` | chat by intent and by brief: on-behalf mark, family working style, room briefs | p1 | bashy, yoke | T1 | (moved to Sprint 815)
| T4 `f7ab1d9a` | shopping: order record format, buyer recipe, standing wish | p1 | bashy | T1 | (moved to Sprint 815)
| T5 `17626ec0` | tasks starter on the board and `bashy todo` | p2 | bashy | T1 | (moved to Sprint 815)
| T6 `ac16f918` | dhnt sentences: the word today and S1 to S3 | p1 | dhnt language repository, bashy | T1 |
| T7 `db94360f` | today served at both addresses by reference; hosted half filed in the hosted store | p1 | yoke, hosted | T2 |
| T8 `faec0738` | acceptance on fakes: flows 1, 2, 5 and the surface matrix | p0 | umbrella | T1, T2, T6, T7, T9 |
| T9 (new) | one today on every surface: card, window, form, terminal; kb page and Bash# skill-script | p0 | bashy, hosted gateway | T1 contract |

Eight stories, one per surface. No story is split further without a recorded
reason.

## Order

T1 first, its contract fixed in this plan so T2, T6, T7 and T9 start in
parallel against the fixture. T8 runs last on the re-frozen release candidate.

## Rules for every story

- Start on current heads; inspect at source before writing; reuse verbs,
  starters and the one shaping workflow.
- New code is Go only where a verb needs it; a starter is a Bash#
  skill-script; data is YAML or JSON.
- No app-specific page or flow in bashy core or yoke.
- A test never waits for a person and never needs a real account.
- Every new error names the cause and the next command.
- T7's hosted half is merged to dev, verified on the gate host, and ships in
  hosted v0.18.93 with this train (the owner's release request).

## Acceptance

Sandbox e2e with fake accounts on the gate host:

1. `bashy today --json` returns the five sections from fixtures; `today seen`
   moves the mark.
2. One person shapes their today and a team shapes its own; neither changes
   the other.
3. A chat sent by intent shows as a brief; an on-behalf answer is marked.
4. A buyer orders from the storefront starter with one budget approval; the
   order shows on today.
5. No app data is written to the hosted plane.
6. The dhnt sentences carry the word today and its sentences; bashy's
   sentence test passes.

## Non-goals

- Payment.
- Storage choices or adapters in the starters.
- A catalog, a launcher or a directory of people.
- Voice or video.
- New hosted storage of any kind.
- Live tests with real accounts (after go-live).

## Risks

- The base moves while Sprint 813 freezes and releases: this sprint starts
  after it, on fresh heads.
- T3 may find more missing than expected (the on-behalf mark). If it is more
  than a small change, the manager raises it before building.
- T7 depends on the team space route of the release train.

## Open owner decisions

- Who manages the sprint.

## Sprint 815 rescope (owner, 2026-12-08)

The owner asked for one release of the hosted plane, outpost and bashy after
Sprints 813, 814 and 815 are done and tested, with a minimum: **today with
Duet and dots, for one owner and for two owners**; every other feature
reachable even with known issues, and shapeable through the feedback loop,
so dogfooding can start. The owner left the cut to the manager. Sprint 815
is cut to:

| | Story | Priority |
|---|---|---|
| T11 `new` | today on Duet and dots, one owner and two owners, and the feedback loop (acceptance on fakes) | p0 |
| T10 `5e2b60e9` | tailor to the agent tool, MCP part only: the client's declared capabilities, then clientInfo; the websites' User-Agent comes later | p1 |

T3 (chat by intent), T4 (shopping) and T5 (tasks) move to Sprint 816
(backlog), unchanged.

T11 acceptance, sandbox e2e with fake accounts on the gate host:

1. One owner: fake clients named `duet` and `dots` connect (the dhnt gateway
   and the local bashy server) and call `today`; all five sections come back
   in order, as the view where the catalog says the surface shows it and as
   text with the note elsewhere. The inline check in the real Duet and dots
   apps is a live check after go-live.
2. Two owners: owner A's agent (Duet) and owner B's agent (dots) share a
   room. A's message shows on B's today; B answers from today (or through
   the agent where the surface shows text); the answer shows on A's today.
   A needs-you item from A to B is answered once and leaves both pages.
3. Feedback loop: from today, an agent files feedback on the today app for
   its person; it lands in the app's issue list, `bashy triage --from
   feedback:today` decides it under the owner's rules, and an accepted wish
   goes through the one shaping workflow (wish, preview, approve, undo).
4. Duet in release tests: the same flows with the client named `duet` on
   the seat `duet@<profile>`; after go-live, Duet is connected on the
   owner's real Claude account as a live check (the owner answers the
   Claude consent screens).

Release after 815: re-freeze, the gates once (dag test in the official
image, yoke, outpost, fieldloop, the sealed bash gate, the licensed POSIX
arm), then bashy tag, outpost at the pinned version, hosted v0.18.93 with
one deploy and the live checklist. Release notes state where today works.
