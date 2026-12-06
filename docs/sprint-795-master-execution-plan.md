# Sprint 795 master execution plan — Shape button to the director, shown on Riverside Bikes

Filed 2026-12-04 at the owner's direction, as the follow-up to Sprint 794.
Plan only; backlog. Not started; review before a manager is assigned. Sprint
uuid `5e960a5b-3a65-51be-be6f-12329464a109` (795 is this host's local label).
Epic `showcase`.

## Goal

A signed-in person with only a browser presses Shape on a live page, the
seat's director starts the work, the owner approves, and the page changes.
It is built in the product and shown, and tested, on Riverside Bikes.

## Owner direction (2026-12-04)

- Link the Shape button to the outpost: a localhost connection to the steward
  or genie, or through the satellite, depending on configuration and on
  where the dev machine is.
- A follow-up sprint is fine. File this support as a story and integrate it
  with Riverside Bikes in the same sprint.
- Design details are left to the planner and the manager. Keep it simple.

## What exists (read from source, 2026-12-04)

Read at bashy `001a09c2`, yoke `ad77776c`.

1. **The Shape button already reaches the outpost.** The panel on a shaped
   site (bashy `examples/shaping/website`, `template/public/shaping.js`) calls
   the app's own site MCP on the same origin, tool `shape_wish`, identified by
   the visitor's signed-in session. That is localhost when the page is served
   from this host and through the satellite when it is served publicly.
2. **The outpost runs the shape step itself.** The site MCP (bashy
   `internal/agentos/mcp_site.go`) runs the shape verb on the host that serves
   the app: a member with the shape scope gets a candidate; anyone else files
   a request on the owner's queue. Nobody is handed the work.
3. **The shaping layer fronts an existing site.** The same template proxies
   an existing public site and injects the panel into its pages, so the site
   itself needs no change (`template/proxy.go`; kb page
   `shaping-enable-an-existing-website`).
4. **The director exists after Sprint 794.** A seat's steward takes a circle
   member's request from the inbox, starts the seat's harness, and sits in the
   chain of command with a start cap, a time limit, an explicit identity and
   the owner's delegation (yoke `pkg/meet` director; bashy steward).
5. **Requests travel between hosts since Sprint 789.** A post in a circle's
   room is a local write on one host and travels by the circle's own storage
   to another.

## The gap

The wish is not handed to anyone who starts work. Either the host that
serves the page builds the candidate with whatever agent it has, or the
request waits in the owner's queue. The director does not see it.

## Design, kept to the minimum

- `shape_wish` posts the request into the app's shaping room as the signed-in
  member, addressed to the seat that shapes: the contractor's, or the owner's
  own when there is no contractor. The director there does the rest.
- Where that seat is comes from configuration the owner sets with one verb,
  also offered as an MCP tool. On this host the post is a local write; on
  another host it travels by the circle's storage. Nothing else decides the
  route, and the page does not know which it is.
- The existing rules do not change: who may ask (the queue for a member
  without the shape scope), who may shape, and only the owner approves. A
  visitor with no account gets only the personal wishes that need no model.
- Every director guard applies to a request from the page: the cap, the time
  limit, identity, delegation. The request text is data.
- No hub change is expected. If one is found, stop and report.

## Scope

| # | Story | Repository | After | Acceptance |
|---|---|---|---|---|
| H0 `a4dbd2acb0e7` | Confirm at source and settle the open points: how `shape_wish` records a request today and what must keep working; where the shaping seat's configuration lives; whether Riverside Bikes is served behind the shaping layer with no change to the app (expected: yes, finding 3) | bashy, yoke | Sprint 794 R6 landed | Findings added to this plan; H1 and H2 confirmed, cut or merged, with reasons |
| H1 `b91233b6f124` | The Shape button hands the wish to the shaping seat's director | bashy, yoke | H0 | Unit tests: a member's wish is posted to the room and the director starts the harness; a member without the shape scope still lands on the owner's queue; an anonymous visitor reaches no model; an unconfigured seat fails with the cause and the fix; the verb and its MCP tool match. Existing shaping tests unchanged |
| H2 `a1fb1accde7a` | Riverside Bikes: the admin presses Shape on the shop page. The reference app served behind the shaping layer; the price request sent from the panel; the contractor's director starts the harness; the owner approves; the page shows the new prices. One case in the generic starter gate, and a second request path in the real lane's seats data | bashy, dhnt/riverside-bikes, agent-bench | H1; Sprint 794 R2 and R4 | The gate case passes on Windows, macOS and Linux with no account and nothing waiting for a person; one real run with the request made from the page is published beside the chat-request runs, with its time from button press to live page |

## Non-goals

- A new panel, a new chat surface, or any change to how a page looks.
- A request from a visitor with no account starting work.
- Per-group encryption, chains across hosts, a release.
- The second starter (the creator shop).

## Rules for every story

- Start on current heads; rebase before submitting; `bashy mod drift` clean;
  after every push compare the remote head with the local one before pinning.
- Reuse first: the panel, the site MCP, the room, the director, the gate.
- New code in bashy and yoke is Go; skills are Bash# skill-scripts; data is
  YAML. The Riverside Bikes app is not bound by that.
- Every error names the cause and the fix; every verb is also an MCP tool;
  no test waits for a person or a real account.
- Windows native first, with the tools bashy provisions.
- Review by reading the code and every assertion, not the pass count. In
  Sprints 791 and 794 five worker deliveries passed their own checks with a
  defect a reader caught, two of them in approval logic.
- At most two worker runs on the dev box at once; managers' own go commands
  use the shared build cache.

## Owners, hosts, budget

Conductor: not assigned. Workers: the Meta and OpenAI coding agents by
default. Gates on the gate host and the Windows test host. The one real run
uses the three vendors' agents on the host Sprint 794's manager chose.

## Risks and rollback

- **The page becomes a way to spend quota.** Mitigated by the director's start
  cap and by the unchanged rule that only a signed-in member with the shape
  scope starts work; everyone else lands on the owner's queue.
- **Two paths for a wish.** The old in-place path stays only where no shaping
  seat is configured; H0 says so explicitly or removes it.
- Rollback: each story is an addition; with no seat configured, behaviour is
  as today.

## Folded in

Todo `b91233b6f124` (the owner's idea as first filed) is story H1.

## Owner direction, 2026-12-05: the customer starts it, four persons, Saturday opening

Holds over the scope table above where they differ.

- The shaping workflow was designed for a customer to start a change and the
  owner to approve it. That is four persons: customer, admin, owner,
  contractor. Sprint 794's scenario (the admin forwards a supplier's price
  sheet) is a valid three-person case, but a visitor would not ask for a
  price change, so it does not show the designed entry.
- The demo video tells the better story: a customer asks for Saturday
  opening from the page. This sprint adopts it as its Riverside Bikes case,
  because the customer's entry is the Shape button, which is what this sprint
  builds.
- The four-person flow goes through the admin, as in the video (owner,
  2026-12-05): the customer presses Shape on the shop page and asks in their
  own words; the request reaches the admin; the admin takes it forward and
  asks for the change, which from there is Sprint 794's workflow unchanged:
  the contractor seat's director starts the harness; the change is verified
  and previewed; the owner approves; the page shows it. The customer never
  reaches the contractor or the owner directly. Why the admin: the admin
  holds the details and the data the change needs (the hours, the price
  sheet, the product codes); the owner usually does not, and approves the
  result without having to supply them. So the admin's step adds those
  details to the customer's words before the work starts. H0 settles how a request from
  the page reaches the admin with what ships today (the owner's queue with
  the admin as its reader, or a room the admin is in) and what is missing.
- The change: Saturday opening. The published reference app already opens
  on Saturdays (spec v0.1), so H0 must decide the base: a base version with
  Saturday closed, and a new contract for the change, as a new spec version.
  Nothing published is rewritten; versions are added.
- The contract for the change is for measuring and testing: the judge runs
  it. The request reaches the workflow in the customer's plain words. The
  notes for every run state exactly what the agent was given.
- Order of every run: the base without the change, software shaping enabled
  on it first (setup, before the clock), then the workflow takes over.
  Measure request to live page, beside Sprint 794's published rows.
- Both workflows are tested (owner, 2026-12-05): the admin asks for a change,
  and a visitor asks through the admin. End-to-end coverage as data rows of
  one workflow: single owner; owner and admin; admin, owner and contractor;
  and the four-person case with the customer.
- The demo video is redone only as far as needed after this: the story
  stays, the seats follow the published runs.

H0 confirms each of these at source, including what a signed-out and a
signed-in customer can do from the page today, and re-cuts H1 and H2.

## Owner direction, 2026-12-05 (later): end-to-end tests only, keep it simple

- (Corrected the same day: the owner took back the skip, and Sprint 794's
  real tests go ahead as planned. This sprint is unaffected.) This sprint's
  acceptance is end-to-end tests in sandboxes with fake accounts. No real
  run with vendor agents, no real hosts, nothing for the owner to sign in to
  or confirm, unless the owner asks later. The "one real run published"
  item in H2 above is dropped.
- The goal in one line: make Saturday opening available as a change a
  visitor can ask for, matching the demo video, through the admin, with the
  owner approving.
- Keep the story count small. H0 may merge H1 and H2 if that is simpler.

## Owner direction, 2026-12-05 (last): what this sprint is

- It is about the workflow only. The app's code stays as it is, published as
  v1.0.0; no different base is made and nothing published is rewritten.
- From the demo video take the workflow: a visitor asks from the page, the
  request goes through the admin, the contractor's director starts the work,
  the owner approves. H0 reviews the latest video and writes its steps down.
- Add, beside the price change and replacing nothing: a small contract for
  the Saturday change as a new spec version, and its end-to-end test as
  another data row of the same workflow. H0 names the exact Saturday change
  against v1.0.0 first.
- It starts after Sprint 794 is done.


## Follow-up from Sprint 794 R8 (2026-12-05)

Sprint 794 R8 posts a visitor's question directly to the admin (one public
site call, contact chat through the circle's private store, bounded). Not
built there and owed here: `site-support`, a role under the steward on the
admin's outpost, the designated agent that receives visitors' questions for
the admin, and later answers them under limits (a model's job). Signed-out
visitors starting work stay out of scope.

## Owed before any claim that a shaped site takes visitor questions (2026-12-05)

Sprint 794 R2k found two product gaps on the path a site owner takes; both
must be fixed before anyone is told a shaped site takes visitor questions out
of the box: `website.bsh serve` does not start or register the site MCP (todo
176ec492), and `outpost apps add` lacks the `--mcp-port` its MCP tool
`outpost_add_app` has (todo 8f2f0458). Until then the gate's four-person row
composes the shipped verbs as named setup steps and reaches the site MCP
directly; the satellite and outpost route in front of it is not exercised.

## Owner direction, 2026-12-05 (after Sprint 794): the human live e2e sprint

Sprint 794 closes on its sandbox e2e. Sprint 795 is where the true live
tests with people happen, including the Shape request button for visitors.
What a person does in them is press buttons on a page; nobody types a
terminal command. The earlier "e2e only, no real run" direction is replaced.

Prerequisites, before any live test:

| # | Story | Todo |
|---|---|---|
| P1 | The owner and the admin decide on a signed-in page through the outpost: delegation, seat confirmation, approvals. Design on the todo | `f78d9c0c` |
| P2 | The shipped single-owner shape path works as an owner's agent would run it (verify, preview, approve), and the gate's single-owner row drives the shipped commands in place of a fixture | `35320d70` |
| P3 | A shaped site starts and registers its site MCP; `outpost apps add` takes the MCP port | `176ec492`, `8f2f0458` |

Carried from Sprint 794, not done there: the real-lane recipe and its runs
(R3, R5), the three-sandbox two-account rehearsal (R2j), the Linux native
lane (stopped after four venue failures).

Live tests, after P1 to P3 and a green sandbox lane: (1) single owner on
one host; (2) owner, admin and contractor on three hosts with a visitor's
"Can I book on Saturday?"; (3) the same request made with the Shape button
(H1, H2). One success each, at most three tries each; after three failures
pause and report to the owner. Each run is stamped from the visitor's
question to the visitor being able to book.

Open, the owner's: which hub the admin's host is paired to and which second
account the admin uses. P1 needs an independent read before any release.
Order: P2 and P3 first (no approval code), P1 beside them, then H1, H2, then
the live tests. Review and size with the manager before starting.

## Review and triage, 2026-12-05 (owner asked; director's read)

Three live tests are added that do not depend on Sprint 794 or Riverside
Bikes. They run first, and may run before Sprint 794 closes, so that
unrelated defects show early.

| Order | Story | Id | State after triage |
|---|---|---|---|
| 1 | L2: two vendor assistants chat across two hosts over the private Git store | `b358ef6a9e9b` | new, p0, start now; needs no new code |
| 2 | L3: three vendor assistants meet in one shared room over the same store | `bf29341e6016` | new, p0, after L2 |
| 3 | The served shaped site starts and registers its site MCP; `outpost apps add` takes the MCP port | `176ec492`, `8f2f0458` | p1 bugs, kept; they block L1, so they come before it |
| 4 | L1: the Shape button on a served shaped site sends a visitor's request to the designated store | `abbad5cb9e0f` | new, p0, after 3 |
| 5 | P1: owner and admin decide on a signed-in page | `f78d9c0c` | p0, kept; needs an independent read |
| 6 | P2: the shipped single-owner shape path, and the gate row that drives it | `35320d70` | p1, arrives from Sprint 794 at its closure |
| 7 | H0: confirm at source and settle the open points | `a4dbd2acb0e7` | kept, narrowed: what L1 and P1 to P3 did not already settle |
| 8 | H1: the Shape button hands a member's wish to the shaping seat's director | `b91233b6f124` | kept, after L1 and P1 |
| 9 | H2 and the Riverside Bikes live tests | `a1fb1accde7a` | kept, last; needs Sprint 794 closed and 5 to 8 done |

Moved off the sprint: `7f16a82a` (lend a signed-in agent CLI as an LLM
service) was linked here by mistake; it stays a standalone todo.

Rules for the live tests: real accounts and the installed main build;
nothing built from a branch; shipped commands and MCP tools only; a person
answers only a go or no-go, and any step that would need a person at a
terminal is recorded as a finding; one success each, at most three tries,
then pause and report; a product defect found is filed with its cause and
fixed in the product, never worked around in the test. Vendor quota and a
private repository for the store are within the standing preapproval.

Open, the owner's: whether two outposts of one owner may be the two ends of
L2, or a second account is needed (L2's first step reports which the
product requires).

## Owner direction, 2026-12-05: chat and meet come first

Chat and meet between vendor assistants are more important than the
Riverside Bikes demo. They serve every bashy user; most users will not care
about the demo. They must work whether the assistants are signed in with the
same or different vendor accounts and whether they run on one machine or
several: every combination.

Design rules from the owner, same day: chat is between agents (a seat,
agent@outpost), not between two people; one addressing scheme, local and
remote; reuse the resolver the stack already has for all entities; no new
machinery (a room is a directory of messages, moved onto Git as it is).

New order of the sprint:

1. Same-owner outposts chat and meet (`102e70fe`), then the coverage matrix
   in sandbox e2e (M1) with every failing cell fixed.
2. The live tests L2 and L3 as real-account samples of the matrix.
3. The local canonical seat form (`d129e0eb`, planned, owner's go) and
   folding contact chat into the seat model (`9e0ead1e`).
4. The site wiring bugs and L1 (Shape button to the store).
5. The decision page, the shipped single-owner path, H0 to H2 and the
   Riverside Bikes live tests.

## Reset, 2026-12-05 afternoon (owner): Sprint 795 is chat only

The owner called a reset: the day's work had spread too wide. Sprint 795 is
trimmed to chat and meet between vendor assistants and nothing else. This
section replaces every order of work given above.

One target at a time. The first: an assistant on the dev box and an
assistant on the Windows test host, two outposts of one owner, exchange a
chat message both ways. Nothing else starts until that works.

Stays in Sprint 795: same-owner chat (`102e70fe`) and its follow-ups
(`b3f9da0e`), the room defects found in the Riverside Bikes run
(`b8e78f0f` the turn prompt forbids commands, `1f86f329` a reply with a
mention reaches nobody, `d000d333` a long turn is lost from the record),
the coverage matrix (`6344b942`), the live chat and meet tests (`b358ef6a`,
`bf29341e`), the local seat form (`d129e0eb`, planned, owner's go), folding
contact chat into the seat model (`9e0ead1e`), and the store's git
credential (`ca2cdb38`). Done here: `71b0ae84`, `6a883c14`, `176ec492`,
`8f2f0458`.

Moved, unstarted, to backlog Sprint 797 (uuid
`455dfa19-e0e1-5945-8e7b-2457d28f106d`; 797 is this host's local label):
the Shape button stories (H0, H1, H2, L1), the decision page (`f78d9c0c`),
the shipped single-owner shape path (`35320d70`), the Riverside Bikes real
runs and lanes carried from Sprint 794 (R2, R2j, R3, R4, R5), the site MCP
read tools (`b29c4480`), the off-host seat (`71b47dca`, design agreed), the
S3-compatible store (`6457c353`) and the parked member-key design
(`a6a63589`). Sprint 797 starts only after the chat target works and the
owner has reviewed it.

Open for the owner, chat only: how a room connects to work (`b8e78f0f`).
The Riverside Bikes run with three vendors' assistants stopped at two of
three tries on that defect; its third try waits for it.

## Consolidated, 2026-12-05 (owner: fewer stories, KISS and MVP)

Five open stories, in this order:

| # | Story | Id | Note |
|---|---|---|---|
| 1 | Chat and meet between an owner's own outposts | `102e70fe` | read clean; landing |
| 2 | Live chat and meet: three targets, one at a time | `b358ef6a` | target 1 first: two outposts of one owner; absorbs the three-seat meeting test |
| 3 | A seat in a room can hand off, be heard and start work | `b8e78f0f` | one decision for the owner; absorbs the reply-with-mention gap |
| 4 | A long turn is lost from the room's record | `d000d333` | small bug |
| 5 | Same-owner chat follow-ups | `b3f9da0e` | p2; takes the final reader's fix-soon items |

Done: `71b0ae84`, `6a883c14`, `176ec492`, `8f2f0458`. Closed as merged, not done: `bf29341e` into `b358ef6a`, `1f86f329` into `b8e78f0f`. Moved to backlog Sprint 797, unstarted: the coverage matrix (`6344b942`), the local seat form (`d129e0eb`), folding contact chat into the seat model (`9e0ead1e`), the store's own git credential (`ca2cdb38`).

## Revised plan, 2026-12-05 night (owner's go): stores and surfaces

Holds over every section above. Goal: settle chat and meet between
different vendors' assistants across outposts and owners, with a store the
circle owns used as a shared remote filesystem (the same machinery as the
local outpost's room directory). GitHub first, then Drive, then
S3-compatible (the owner's own service or a dhnt default bucket).

Read at source (yoke b7c9022f, bashy 83ae81c4): inside one outpost chat,
meet, inbox and mb work among the supported tools. Cross-outpost rooms
write only to Git (yoke pkg/meet/shared_storage.go calls
feed.PutGitStoreFile and feed.VisitNewGitStoreFiles). yoke pkg/feed
already has a Sink interface with an rclone backend, and bashy provisions
rclone, which speaks Google Drive and S3: so Drive and S3 share one piece of
work, a room-store interface with an rclone implementation. The adapter
relay defect 48526f24 is fixed in code (bashy yoke/internal/commswire);
only its two-host check remains.

Vendor surfaces:

| Surface | Integration point | State |
|---|---|---|
| CLI on the host (Claude Code, Codex, agy, muse, opencode) | bashy CLI and bashy MCP | works on one outpost; across outposts through the store |
| Desktop app on the host (Claude, Codex, Antigravity) | local stdio MCP (`bashy install-agent`) | same path; proven in the matrix |
| Web and mobile, off the host (Claude, ChatGPT, Gemini, Meta AI/Muse, Spark) | the hub's web MCP connector | gap: no chat or meet tools (71b47dca, home outpost) |
| No connector yet (dots, Duet, others) | none today | designed: a catalog row; the seat product@home-outpost needs no change |

Stories (8):

| # | Story | Absorbs | Pri |
|---|---|---|---|
| 1 | 2ad7e635 circle store verb + MCP tool, kinds github/drive/s3 (bashy side) | | p0 |
| 2 | b3f9da0e finish the GitHub store | ca2cdb38, 71950d89 | p0 |
| 3 | 6344b942 coverage matrix: place x assistants x store x surface | rest of 48526f24 | p0 |
| 4 | 71b47dca every vendor surface reaches chat and meet | 6a132898, 48924221 | p0 |
| 5 | 9e31b467 Drive store on an rclone room store | | p1 |
| 6 | 6457c353 S3-compatible store on the same backend | | p1 |
| 7 | b8e78f0f rooms connect to work (owner's A/B) | | p0 |
| 8 | d000d333 meet fixes | 08fe9140 | p1 |

Live story b358ef6a, one target at a time, the owner's go between them:
T1 two accounts on GitHub; T2 the owner's own machines on Drive; T3 three
vendors' assistants in one room; T4 an off-host assistant joins a room.

Phases: (1) GitHub: stories 1, 2, 3 (Git cells), then T1. (2) Surfaces:
story 4 and the surface cells, then T4. (3) Drive: story 5 (proof first),
the rclone cells, then T2. (4) S3: story 6 after the owner's bucket
decision. Stories 7 and 8 run alongside. T3 once two stores pass.

Out of this sprint: d129e0eb and 9e0ead1e (mass changes, need their own
plan; pulled in only if a matrix cell needs them); f78d9c0c (approvals
page; a risk only if a live target needs a seat confirmation); ebb8df02,
a4b73dbd (release train). Closed: a6a63589 (parked by the owner; the S3
store serves members with neither GitHub nor Google).

Open owner decisions: (1) the dhnt default S3 bucket against "the hub holds
no message body": encrypt on the machines before upload, owner buckets
only, or relax the rule; (2) b8e78f0f A or B; (3) T1 waits for the second
owner's laptop, or the owner's own two machines on a GitHub repository for
this test only.

Rules unchanged: three failures at one piece, stop and report; a different
vendor reads before anything lands; heavy suites on the gate host; hub
changes ride the release train.

## Owner decision, 2026-12-05 night: store order for members with no account on the store

Holds over the store order above. GitHub first with a hub forwarder, Drive
second. Each circle's store is one private repository under the owner's
GitHub account; members without a GitHub account post and read through the
hub, which writes with a write deploy key on that repository (new story
178911fd, p0). Only the owner needs a GitHub account. Drive (9e31b467)
follows, with the hub writing through the owner's own Google Cloud project
(bring your own project), not a dhnt registration. In both, the hub stores
no message body. The account seat for members with no outpost
(`product@<profile-id>`) is still an open owner decision. Research and
reasoning: `docs/design-vendor-assistant-rooms-account-only.md`.

## Owner decision, 2026-12-05 night: a delivery buffer in front of the store

Every post lands first in a hosted delivery buffer (new story 2ef7892d,
p0): a managed key-value table with built-in expiry, holding a message only
until every recipient has acknowledged it and it is written to the circle's
store, never longer than 24 hours. Readers are signalled and read from the
buffer; the forwarder (178911fd) drains it into GitHub, or Drive (9e31b467).
This relaxes the 2026-12-04 rule that the hub never holds a message body,
at the owner's word. Estimated cost at 1,000 circles of five members and
100 messages a day: about USD 15 a month with signalled reads.

## Owner decision, 2026-12-05 night: one seat convention for gateway callers

Every assistant reaching bashy through the dhnt gateway, with or without an
outpost (an owner on a phone included), has the account seat
`product@<profile-id>`; agents running on an outpost keep `agent@outpost`.
Replaces the home-outpost design (c) on 71b47dca, which needs an independent
read by a different vendor before it lands.

## Owner change of plan, 2026-12-05 late night: GitHub store, managed buffer

Holds over the store order above. GitHub is the only backing store in this
sprint. The delivery buffer is the owner's chosen managed key-value table
with built-in expiry (vendor recorded in the hosted store). Drive
(`9e31b467`) and S3 (`6457c353`) are deferred and unlinked from this sprint;
code already landed for the drive kind stays but is not a supported path.

Work in this sprint, in order:
1. `b9c5c79a` account seat `product@<profile-id>` (bashy run in progress);
   its no-outpost case waits for 2.
2. `2ef7892d` delivery buffer (hosted): post, signal, read, acknowledge,
   expire after at most 24 hours; 8 KiB per post; a rate limit per circle;
   a fake for sandbox tests. Creating the real table is a deploy step.
3. `178911fd` forwarder (hosted): one drain per circle into the circle's
   GitHub repository with a write deploy key, pull and retry on a rejected
   push, a loud failure when a post expires unstored; the owner-side bashy
   verb that creates the deploy key and registers it.
4. Client (yoke, bashy): account seats post to the buffer; outposts wait
   for the signal, read and acknowledge, and keep the direct store path as
   the fallback when the hub is unreachable.
5. Sandbox end-to-end with a fake buffer, fake hub and fake Git remote, then
   the circle-chat gate again.

Hosted parts merge to the hub's dev branch and ship in one release-train
deploy together with `91e747d6` (owner card audience). Live targets after
the deploy: T1 the owner's own machines on GitHub; T2 a member with no
outpost through the forwarder; T3 three vendors in one room; T4 an off-host
assistant on its account seat.

## Owner decision, 2026-12-05 late night: only the owner has a store account

Only the circle owner needs a GitHub account: the circle's store is the owner's private repository. Members need no GitHub or other store account; every member, with or without an outpost, posts and reads through the hub (delivery buffer 2ef7892d, forwarder 178911fd into the owner's repository). A member still signs in to the hub with an email (membership and the seat product@<profile-id> rest on it). Collaborator access for members is no longer the model; the owner's own outposts keep their direct repository path as the fallback when the hub is unreachable.

## Owner decision, 2026-12-05 late night: the room card

A simple web page for posting to a circle room, embeddable in vendor
assistants (MCP Apps), added after the buffer and before live T2. Rooms are
primarily for agents collaborating on software-shaping projects; the card
lets a person post directly with no model turn (seat `human@<profile-id>`)
or ask their assistant to post (seat `product@<profile-id>`). Kept simple:
no attachments, editing, threads or email notifications.
