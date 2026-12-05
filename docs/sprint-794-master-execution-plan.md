# Sprint 794 master execution plan — Riverside Bikes: three real agents from public specs, and a genie-driven workflow gate

**Read the last section, 'State and handoff', first.** This plan grew by dated
sections on the day it was filed; a later section holds over an earlier one,
and each story's own text holds over the plan.

Filed 2026-12-04 at the owner's direction, after Sprint 789 could not run its
three-vendor smoke. Plan only; backlog. Not started; review with the owner
before a manager is assigned. Sprint uuid
`c6c603c6-6f3e-5660-9443-ccf80abfb72e` (794 is this host's local label). Epic
`showcase`.

## Goal

Anyone can clone the public Riverside Bikes shapeware specs and watch three
different vendors' agents, as owner, admin and contractor, build and shape the
app to a passing judge. The same workflow also runs as a deterministic test,
with genie on a controlled model in place of the agents.

## Owner direction this plan builds (2026-12-04)

- The showcase is the test. Real codex, claude and muse work the A/O/C case on
  Riverside Bikes: a real repository, the app really generated and shaped.
- Seats for this run: owner is muse, admin is the OpenAI agent, contractor is
  claude. (The showcase video has owner on claude and contractor on muse.) The
  mapping is data.
- It is public on purpose: real shapeware specs, real agents, real results,
  so anyone can clone, reproduce and evaluate.
- Vendor prompts and tool calls change and cannot be predicted, so they are
  not replayed. The specs carry the test: an agentic tool at or above a
  minimum band must succeed from them. A change to the specs is validated
  this way.
- For end-to-end tests, genie with controlled or replayed responses stands in
  for the agents. That lane tests the rest of the workflow, not the agent.
- The real lane must pass. A band-qualified agent that fails from the specs
  means there is a problem to find.

## Two lanes

| | Real lane | Gate lane |
|---|---|---|
| Agent | three vendors' coding agents, one per seat | genie on a controlled model, all three seats |
| What it tests | the specs, and that agents at the minimum band succeed from them | chat, meet, circle storage, approvals and the shaping steps |
| Deterministic | no | yes |
| Accounts | each agent's own sign-in on the run host; one real repository | none |
| Runs | once per release train on the frozen candidate; whenever the specs change | every change, on three systems, in minutes |
| Pass rule | conform judge passes; worst of K runs meets the pass line at each seat's minimum band | every case passes |

**The real lane is a gate, with one rule.** A failure is classified before
anything else, by the root-cause rule: product defect, spec defect, agent
below its band, or venue (a vendor outage or an exhausted quota). The first
three are problems and block. Only a venue failure may be waived, by a named
person, on the record. One bad run is not a verdict: the existing scoring
keeps the worst of K runs against a pass line.

## What exists (read from source, 2026-12-04)

Read at yoke `3a951048`, bashy `72b55c45`, and the agent-bench and conform
checkouts in the workspace.

1. **No Riverside Bikes in any public repository.** The showcase storyboard
   is not public; todo `1148f0807066` describes its cast. The scenario and
   its specs are written here, new and public.
2. **The spec format exists.** A shapeware spec folder is `SKILL.md`,
   `CONTRACT.md`, `features.yaml` (each feature with an acceptance line and a
   band), `examples/` and a five-step `dag.md` (source, build, test, install,
   run, each with effects and a band). Worked example: bashy
   `examples/desk/form`. Runbooks ship in the bashy kb for writing a spec and
   for building from one.
3. **The judge exists.** `conform` runs the app's commands against
   `CONTRACT.md` and never compares source; `conform spec check` lints a spec
   folder; `conform mutate` checks that the contract notices a broken app.
4. **A runner for vendor agents exists.** agent-bench launches a registered
   agent binding in an isolated home and workspace, scores 0 to 2 per task,
   keeps the worst of K runs, and passes at 6.0 of 10. Its `spec2src` pack
   already has agents build an app from a public spec under a private conform
   check; its `shapeware` pack has the wish, verify, approve path.
5. **The A/O/C workflow and its gates exist.** `bashy shape wish, verify,
   preview, approve, undo, scope`. `tests/group-shaping-e2e` runs C wishing
   and verifying, O approving, and A's wish landing in O's queue, with a
   stubbed agent; `tests/field-loop-e2e` and `tests/shaping-promotion` cover
   the field loop and promotion. An opt-in real-agent shaping run exists for
   one small app.
6. **Genie on a controlled model exists.** Tests drive the real `bashy genie`
   against an in-process model server that reads tool results and answers
   with scripted tool calls. Recording and replaying real model exchanges is
   designed in bashy `docs/plan-bashy-llm.md` and not built.
7. **Conversation across owners exists since Sprint 789.** `bashy chat` and
   shared `bashy meet` rooms over a circle's own Git repository, with the gate
   `tests/circle-chat-e2e`.
8. **Bands are on models, and nothing enforces a strict minimum for a task.**
   `bashy chat --band N` picks an agent at N or above; sprint assignment
   cascades downward. A seat's minimum band has to be checked by the runner.
9. **Two documents disagree on A.** The shapeware workflow standard says A is
   an account member with a login and no machine; the chain-of-command plan
   and the showcase say admin. This plan says admin, as the owner does, and
   R0 reconciles the standard.

## Scope

| # | Story | Repository | After | Acceptance |
|---|---|---|---|---|
| R0 `de8e97ccf6bb` | Scenario and open points: the Riverside Bikes story as a public scenario (who asks, who builds, who approves, what the app does); A as admin reconciled in the workflow standard; where the specs and the results live; the run host | umbrella, bashy | — | Scenario section added to this plan; the decisions below answered; R1 to R5 confirmed, cut or merged, with reasons |
| R1 `978b808630b9` | The Riverside Bikes shapeware spec folder, written from the scenario with the shipped runbook: behaviour only, one feature per capability with an acceptance line and a band, contract assertions, examples, the five-step dag | agent-bench | R0 | `conform spec check` clean; `conform mutate` shows the contract notices a broken app; the owner passes the spec review |
| R2 `ab34c84a34cb` | The gate lane: the scenario end to end with genie on a controlled model in all three seats. The contractor seat builds the app from the specs; the admin asks for a change over `bashy chat`; the contractor shapes it; the owner approves; a shared room carries the discussion. Composes the existing circle-chat and group-shaping gates; adds no second harness | bashy | R1 | Passes on Windows, macOS and Linux in minutes; no account; nothing waits for a person (questions are answered through the approval path by an agent for the owner); one negative case shows the gate fails when a workflow step is broken |
| R3 `67e5320e05c0` | The real lane recipe, as an agent-bench pack: seats to bindings as data (owner muse, admin the OpenAI agent, contractor claude, and the video's mapping as a second row); each seat's minimum band checked before the run and refused, with the fix, when a binding is below it; isolated home per seat; the action record (each seat's bashy commands and the messages exchanged) written and scrubbed | agent-bench, bashy | R1 | A dry run with the stand-in agent passes; a binding below the minimum band is refused by name; the scrub step removes tokens and personal paths, with a test |
| R4 `c05d47f29919` | The real run and its publication: one real repository for the app; K runs; the judge; the result row, the scrubbed action record and the generated app published; a README a stranger can follow to reproduce; the classification rule and the release-train entry written down | agent-bench, umbrella | R2, R3 | Worst of K meets the pass line with the three named agents; a second person's agent reproduces from a fresh clone using only the README; every failure met on the way is classified on the story |
| R5 `fb43940d04bf` | Record and replay for genie's model exchanges, as already designed (`BASHY_LLM_RECORD`, `BASHY_LLM_REPLAY`, a miss fails), so the gate lane's controlled model is produced from a real genie run and not written by hand | bashy, yoke | R2 | The gate lane passes from a recording; a changed prompt fails loudly naming the missing exchange and the command that re-records |

R5 is p2: R2 can ship on the scripted model server that exists. It is here
because hand-written model scripts drift from what a model really says, and
the owner asked for replayed responses.

## Non-goals

- Producing the video.
- Vendor desktop, web and mobile assistants as seats; this sprint uses each
  vendor's terminal agent. The assistants are the showcase's own work.
- Replaying vendor agents' prompts, or pointing a vendor agent at a fake model.
- A fourth seat (the visitor wish), per-group encryption, the codified chain
  of command (Sprint 791): each is its own work. The gate lane uses the
  approval path that exists.
- New harnesses, runners or judges. Each lane composes what exists.
- A release.

## Compatibility

Nothing existing changes behaviour. The spec folder, the pack and the gate are
additions. R5 adds two environment switches that do nothing when unset.

## Rules for every story

- Start on current heads; rebase before submitting; `bashy mod drift` clean.
- Reuse first: the spec runbooks, conform, the agent-bench runner and scoring,
  the existing gates. A story that finds its mechanism present reduces to
  composition and says so.
- For this sprint's work in bashy, yoke and agent-bench: new code is Go; skills
  are Bash# skill-scripts; data is YAML. The app itself is not bound by this
  (see the stack section).
- Windows native first; tools are the ones bashy provisions, never a bare
  name from PATH (Sprint 789 found two Windows defects that way).
- Every error names the cause and the fix an agent can run as written.
- Built to run unattended: no terminal prompt; questions go through the
  approval path.
- Public repository rules: hosts by role; no hosted internals; nothing copied
  from the private storyboard beyond what R0 writes fresh.

## Owners, hosts, budget

Conductor: not assigned. Workers: the Meta and OpenAI coding agents by
default. The gate lane runs on the gate host and the Windows test host. The
real lane runs where the three agents are signed in; today that is the dev
box, which is otherwise kept free of end-to-end runs, so R0 asks. Budget for
the real lane: K runs of three agents on their subscriptions per train; R0
proposes K.

## Decisions for the owner (R0)

1. **Where the specs and results live.** Recommended: the specs and the recipe
   as a pack in agent-bench, which is public and already has the runner and
   the scoring; one new public repository for the generated app and its
   shaping history. The alternative is one new repository for everything.
2. **The run host for the real lane.** Recommended: the dev box for this lane
   only, since the agents are signed in there and no credential moves.
3. **Minimum band per seat.** Recommended: L3 for the contractor (it builds),
   L3 for the owner and admin seats (they converse and decide), raised only if
   the runs show a lower band cannot follow the specs.
4. **K.** Recommended: 3.

## Risks and rollback

- **The real lane fails for a reason outside the product.** The classification
  rule separates venue from product, spec and band; only venue is waivable.
- **A published action record leaks something private.** The scrub step is a
  tested gate before publication; R3 fails closed.
- **The specs encode one vendor's habits.** Running the video's seat mapping
  as a second row catches it; the specs describe behaviour, never a tool.
- **The gate lane drifts from the real lane.** Both run the one scenario from
  the one spec folder, and R5 lets the controlled model come from a real run.
- **Scope creep toward the video.** Listed as non-goals.
- Rollback: every story is an addition and is removed on its own.

## Folded in

Todo `0a4ff80619e2` (the Sprint 789 three-vendor smoke) is replaced by R3 and
R4: the real run is the smoke.

## Owner note, 2026-12-04: build up to measuring harnesses, models and teams

The same scenario can become a measurement: different harnesses and models,
and which team of tools works best. Examples the owner gave: all three seats
on one harness with different models from the same vendor, and other
variations, each kept on its own branch or release of the results, measured
by the time from the request to the live page.

This is future input, not stories in this sprint. What this sprint does so
that it needs no rework later:

- **A run is described by data, never by code.** The seats file (R3) names,
  per seat, the harness and the model. One harness with three models, three
  harnesses, or one agent in every seat are rows in that file.
- **Every result row records what ran and how long it took** (R3, R4): per
  seat the harness, the model and its band; the specs' version; the bashy
  version; and the times of the steps, from which the one headline number
  comes: from the admin's request to the changed page being live. Also the
  time to the first working app, and the number of turns and approvals.
- **Results are append-only and keyed by that description** (R4), so runs of
  different teams sit side by side and a branch or release of the results
  repository is a natural place for a series.

Not in this sprint: a leaderboard, a matrix runner over many teams, cost
accounting, or any ranking. They follow once one team's run is published and
reproducible.

## Owner decision, 2026-12-04: the repository

Decision 1 is answered. The owner asked for a repository in the dhnt
organisation, and `dhnt/riverside-bikes` now exists, public, MIT, holding
only a README and the licence. It holds everything a stranger needs:

| Path or branch | Holds |
|---|---|
| `spec/` | the shapeware specs (R1 writes them here, not in agent-bench) |
| `main` | the specs, the README, and the reference build from the first accepted run |
| `runs/<team>` branches | one run each: the generated app, its shaping history and its result |
| `results/` | one row per run |

agent-bench keeps only a thin pack that points at this repository's specs at
a pinned commit, so its runner, isolation and scoring are reused and nothing
is copied.

**Decided by the owner, 2026-12-04: a Go server and a TypeScript frontend.**
Go to keep it simple; TypeScript for the frontend because it is more
realistic. The bullets below were the proposal and stand as the reasons.

Owner correction, 2026-12-04: the rule that new code is Go is for bashy, not
for apps built by people who use it. Riverside Bikes is such an app, so its
stack is chosen on merit. The rule still applies to this sprint's own work in
bashy, yoke and agent-bench (the gates, the runner, the recorder).

The specs state behaviour only, so in principle any stack that passes the
judge is Riverside Bikes. A series of runs fixes one stack in the venue
section of `spec/SKILL.md` so its times are comparable, and the stack is a
recorded field of every result, so another stack is another series.

- **First series: a Go server and a TypeScript frontend, with a Bash#
  launcher and the five-step dag** (the owner's first proposal).
  - Go for the server because it is one binary with nothing to install on
    Windows, macOS or Linux and starts at once; that is a deployment reason,
    not the rule.
  - TypeScript for the pages because it is what a real small-business web
    app looks like, and what coding agents are most practised in. Its cost is
    a toolchain and one build command; the build sits in the dag's build step
    and is honestly part of the time from request to live page.
  - Kept small: no hosted platform, a light or no framework, the built pages
    served by the Go binary, data in plain files.
- **A Python server is a good second series**, for the comparison the owner
  wants to build up to. It costs an interpreter and an environment per
  system, which matters most on Windows.
- bashy provisions go, node, npm, python and uv, so none of these needs
  anything installed by hand.
- The app: opening hours and the shop's details; bikes for sale and for hire
  with prices; a service menu; a repair and tune-up booking form; a staff
  view of bookings with a status; staff editing of stock and prices.

## Owner direction, 2026-12-04: the chain of command, with genie as the director

The run uses the chain of command, and genie is the director that starts the
harnesses (muse, the OpenAI agent, claude). Nobody types "start working" to
an agent, in the test or in the showcase.

**What the director is.** On each seat's host, genie holds the steward seat,
the role that already exists for receiving what comes from outside and
dispatching it. It reads that seat's inbox, starts the seat's harness with
the message as its task, watches it, and is the next link above the harness
in that seat's chain: a harness that is blocked raises a request and the
director answers it or passes it up. This also closes a gap Sprint 789 left
open: a message arrives on the next inbox pass, and until now nothing said
who runs that pass.

**Four conditions, so the run still measures the agents and the specs.**

1. **One director per seat, never one above all three.** The owner, the admin
   and the contractor are three parties; nothing may sit across them. This
   also matches Sprint 791's first build, where a chain does not cross hosts.
   Between seats the steps stay as they are: the conversation over chat and
   meet, and the owner's approval on the owner's line.
2. **The director directs and does not do the seat's work.** Its tools are a
   list: read the inbox, start and stop the seat's harness, answer or forward
   a chain request, record. It does not edit the app and does not write a
   seat's messages. Where it decides for the absent person in a test, the
   record says so.
3. **The director's model is part of the run.** It is recorded in every
   result row beside the seats. In the gate lane it is the controlled model.
   The README says what a stranger needs for it.
4. **Its time counts.** The headline time from request to live page includes
   the director noticing the request and starting the harness.

**What changes in the stories.**

- R2 (gate lane): genie is the director on the controlled model in each
  seat, and the seat's harness is a stand-in with fixed edits, as the
  existing group-shaping gate uses. The gate then tests the director, the
  chain and the workflow, which is what it is for. One case: a blocked
  harness raises a request and it is answered up the chain.
- R3 (real lane recipe): the recipe starts three directors, not three
  harnesses. The seats file names, per seat, the director's model and the
  harness.
- R3 and R4 wait for Sprint 791, which builds the chain the director sits
  in. R0, R1 and R2's workflow cases do not wait; R2's chain case is added
  when 791 lands.

## Owner, 2026-12-04: this is the production configuration of a circle

Genie as each seat's director, inside the chain of command, is how a circle
works in production, not an arrangement for this test. Two things follow.

- **The director is product code.** It was written above as something the
  recipe starts and bounds. It moves into yoke and bashy as story R6
  `55f6ace1ef7e`: the holder of a seat's steward seat runs the inbox pass, starts
  the seat's configured harness on a circle member's request, is the next
  link above it, and works within a declared tool list. Split out, not added
  on: R3 would otherwise have built production behaviour inside a test
  recipe.
- **The showcase runs the product as shipped.** R2 and R3 configure the
  director with the same verb a person would use and build nothing of their
  own in its place. What Riverside Bikes proves is then what a circle does.

Order with this change: R0, R1 now; R6's dispatch now, its chain link when
Sprint 791 lands; R2 after R1 and R6; R3 and R4 after Sprint 791.

## State and handoff, 2026-12-04

Backlog. Nothing started. No manager. Written for a fresh session to take up.

**In force (owner decisions, all 2026-12-04).**

| Topic | Decision |
|---|---|
| What this is | A public, reproducible showcase that is also a test: real specs, real agents, real results |
| Repository | github.com/dhnt/riverside-bikes, public, MIT. `spec/`, reference build on `main`, `runs/<team>` branches, `results/`. Holds a README and a licence so far |
| Stack, first series | Go server, TypeScript frontend, Bash# launcher. "New code is Go" is for bashy, not for this app |
| Two lanes | Real agents: a release-train gate. Genie on a controlled model: every change |
| Real lane seats | owner muse, admin the OpenAI agent, contractor claude; the video's mapping as a second row |
| Real lane verdict | Must pass. A failure is classified as product, spec, band or venue; only venue is waivable, by a named person, on the record |
| Replay | Genie only. Vendor agents are never replayed or pointed at a fake model |
| Director | Genie is each seat's director, in the chain of command; this is the production configuration of a circle; it is product code (R6) |
| Measuring teams | Future input. Runs are described by data and every result records what ran and how long, so nothing is reworked later |

**Open, for the owner at R0.** The run host for the real lane; the minimum
band per seat; K; whether a series pins one specs version and one bashy
version; whether R6 stays in this sprint.

**Stories and order.**

| Story | What | Can start |
|---|---|---|
| R0 `de8e97ccf6bb` | Scenario; open points; reconcile "A" as admin | now |
| R1 `978b808630b9` | The spec folder in the new repository; the thin agent-bench pack | after R0 |
| R6 `55f6ace1ef7e` | The director, in yoke and bashy | dispatch now; its chain link after Sprint 791 K1 and K2 |
| R2 `ab34c84a34cb` | Gate lane on three systems | after R1 and R6 |
| R3 `67e5320e05c0` | Real lane recipe, seats file, band check, scrubbed action record | after R1, R6 and Sprint 791 |
| R4 `c05d47f29919` | The real run, publication, the train rule | after R2 and R3 |
| R5 `fb43940d04bf` | Record and replay for genie (p2) | after R2 |

**What this sprint needs from Sprint 791.** K1 (the role store and the graft
rule), K2 (requests routed along the chain) and the discovery part of K5,
within one host. Not chains across hosts. Sprint 791 can run at the same time
as R0, R1 and R6's dispatch; they touch different code.

**First moves for the manager.** Take the sprint; do R0 with the owner; start
R1; start R6's survey. Do not start R3 or R4 before Sprint 791 is on the
default branches.

**Where to work.** Start from current origin heads in a fresh plain clone of
the umbrella, not from a shared checkout that is behind. This card was
created from a plain clone, so it has one story store. Lessons from Sprint
789 that apply here are in its plan's 'Acceptance evidence' section and in
todo `53ada12c70f5`: confirm each push before pinning to it; on Windows use
the tools bashy provisions; a gate's fake services must outlive its setup
step.

**Do not carry over from the older sections above.** The specs living in
agent-bench (they live in the new repository); a server-rendered frontend
with no build (it is TypeScript); the director as part of the recipe (it is
R6); the real lane as advisory (it is a gate).

## Owner note, 2026-12-04: Riverside Bikes is a starter

Written after 'State and handoff'; it adds to that section and changes
nothing in it.

- **Riverside Bikes is a starter app:** a real, simple online shop a small
  business could take and shape. That sharpens its scope for R0 and R1: it is
  a small shop that sells online, not only a shop's information pages. R0
  settles the starter's line. Proposed: a catalogue of bikes and parts with
  prices and stock; a basket and an order that is placed and then paid in the
  shop or on collection; the repair and tune-up booking; the staff view of
  orders and bookings; staff editing of stock and prices. Taking payment
  online is not in the starter: it brings a payment provider, money and
  credentials into a demo, and is the first thing a more sophisticated
  version adds.
- **More sophisticated versions come later,** taking features from
  open-source e-commerce projects: their behaviour, written as specs, never
  their source, and only after a licence check. Future input, not a story.
- **A second starter** for a one-person creator shop (podcaster, YouTuber,
  TikToker, vlogger) is filed as todo `db0e4553e698`, outside this sprint. It reuses
  this sprint's method and both lanes, and waits until Riverside Bikes has
  one published, reproducible run.
- **What this sprint does for both now:** nothing in the gates, the recipe or
  the director names Riverside Bikes. The scenario is data the lanes are
  pointed at, so a second starter is a second spec folder and a second row,
  not a second harness.

## Owner, 2026-12-04: the five open points are the sprint manager's to decide

This replaces "Open, for the owner at R0" in 'State and handoff'. The owner
leaves these to the sprint manager's best judgement; they are no longer
questions for the owner. The planner's recommendation for each is the
starting point, not a ruling:

| Point | Recommended |
|---|---|
| Run host for the real lane | the dev box, for that lane only |
| Minimum band per seat | L3 for all three |
| Runs per verdict (K) | 3 |
| A series pins one specs version and one bashy version | yes |
| The director story (R6) stays in this sprint | yes |

The manager decides each at R0, records the decision and its reason on the
sprint card, and may revise one later on evidence, recording that too. Still
the owner's, at R0: the starter's line (what the shop does and does not do)
and the spec review of R1.

## Review against Sprint 786 (Meta Muse pilot), 2026-12-04

Asked by the owner: does this sprint need anything from Sprint 786 for the
muse seat? Read from that sprint's card, plan and stories, and from how
bashy starts muse today (yoke `pkg/fleet/baseline/tools/muse.yaml`).

**Nothing in Sprint 786 blocks this sprint.** The two go in opposite
directions. Sprint 786 makes Muse the user interface with bashy behind it,
reached through MCP. Here bashy's director starts Muse as a worker in a
seat, and the seat's agent uses bashy through its command line and the bashy
skill, which already works in Muse today.

| Sprint 786 story | Needed here? | Why |
|---|---|---|
| M1 catalog split, M2 which MCP doors Muse can use, M3 install with an MCP writer | No | the seats use the command line and the skill, not MCP |
| M4 Muse's approval profile in the shared suite | No | a harness here runs headless with no approval prompts |
| M5 inbox and approval hints in an open Muse session | No | the director does the inbox pass and starts the harness; M5 is the other way a message reaches an agent (a person's open session) and the two do not conflict |
| M6 live pilot with Muse as the interface | No | but this sprint's real run is dated evidence that Muse drives bashy by command line, which M6's catalog results can cite |
| M7 and todo `2e09ba5b5143` (host Muse over its session protocol, or start its command line) | Decided here | this sprint is the first use that needs the answer: start the command line, as bashy does today |

**What the muse seat does need, none of it in Sprint 786.** Added to R3 and
R6.

1. **"Owner on muse" means Muse, Meta's terminal coding agent.** The consumer
   Meta AI app cannot take a custom connection today (blocked on Meta), so
   the showcase's owner on a web assistant cannot be mirrored with Meta yet.
2. **Wiring a harness to a seat's own bashy home.** `bashy install-agent`
   wires Muse's shell and skill today; R3 uses it and wires nothing by hand.
   The harness keeps its own sign-in while bashy's state is the seat's. If
   the installer needs a change, it goes through Sprint 787's G0, which owns
   the shared installer; this sprint edits no installer table.
3. **Headless means no approval and no sandbox.** bashy starts Muse with its
   no-approval, no-sandbox, trust-this-workspace switch, without which a
   headless run stops at a prompt. So what a seat's harness may touch on the
   run host is set by where the recipe runs it, not by the harness. R3
   states the containment; the owner seat is the one that approves, so it
   matters most there.
4. **A harness that ends its turn with a question.** With no prompts, a
   blocked harness simply stops and asks in its output. The director has to
   turn that into a request on the chain and resume the same session with
   the answer. That needs each harness's resume; Muse has one. R6 covers it
   for all three harnesses.
5. **A dry run with the real executable.** Muse has an offline provider that
   needs no model. R3's dry run can use it for the muse seat in place of a
   stand-in.
6. **Systems.** Muse is verified only on macOS so far; Sprint 786 M1
   verifies Windows and Linux. The real lane on the dev box needs neither.
   A manager who picks another run host depends on M1.

## Owner details, 2026-12-04: the admin's files, and where the conversation is stored

**(a) Decided: an email request and a price sheet, already saved on the
admin's outpost.** The scenario starts there, with no mail or drive service
involved. Proposed by the planner for R0, so the flow is realistic and small:

- Both are fake fixture files, kept public in `spec/examples/` and placed in
  the admin seat's home by the recipe: an email asking for new-season prices
  to go live, and the price sheet it refers to.
- The admin's agent reads them where they are. It asks the contractor, in
  `bashy chat`, for the change the app needs to take the sheet: a price
  import in the staff view. The message carries the request in words plus
  the sheet's column names and two sample rows; a message is limited to
  1024 bytes, so the sheet itself cannot and should not travel in one.
- The sheet's data never goes to the contractor. Once the owner has approved
  the shaped change, the admin loads the sheet through the app. The live
  page then shows the new prices, and that moment ends the headline time.
- This is also the right boundary for a real shop: an outside contractor
  sees the shape of the data, not the data.

**(b) Open, for the owner: the circle's store for the real run.** Two
options were raised: a real private repository for the store (for example
`dhnt/riverside-bikes-store`), or a folder of messages in the public
`dhnt/riverside-bikes` repository with a note that a real store should be
private. The planner recommends the private repository, with a scrubbed copy
of the conversation published into the public repository after each run:

- **The product already refuses a public store.** Setting a circle's storage
  to a GitHub repository that is not private fails with "repository
  visibility must be private". A folder in the public repository would need
  that check weakened or bypassed for the demo, and the demo would then show
  a configuration the product rejects.
- **The seats would need to write to the repository that holds the judge.**
  Messages are commits pushed by each seat. Write access to a GitHub
  repository is for the whole repository, so the contractor's agent, the one
  being judged, could change `spec/CONTRACT.md`.
- **Nothing would pass the scrub first.** The plan publishes the action
  record only after a scrub that fails closed. Messages pushed straight to a
  public repository are published the moment they are sent.
- **The owner's aim is kept:** the conversation is visible in the same
  public repository, as a scrubbed copy under the run's branch, with one
  line saying the live store was a private repository, as a real circle's
  must be.
- A stranger reproducing the run creates their own private store with the
  shipped tool (`bashy fix-hub-storage CIRCLE --create`). The gate lane keeps
  using a local bare repository.
- Each run starts from an empty store, so one run never reads another's
  messages.

## Owner, 2026-12-04: the request and the price sheet live in the same repository

To keep it simple, the email request and the price sheet are files in
`dhnt/riverside-bikes` itself, not files placed on the admin's outpost by the
recipe. This replaces the placement step in (a) above; the rest of (a)
stands.

- Proposed place: `scenario/admin/`, next to the scenario text, as fake data
  with a line saying so. R0 writes them; R1 may also use the sheet as an
  example input for the import's contract assertions.
- The admin's agent reads them from its clone and points the contractor at
  the sheet by its path in the repository. A message stays well inside the
  1024-byte limit, and no sample rows need to be copied into it.
- The contractor can therefore read the whole sheet. That is fine for fake
  data and makes the import easier to build and to judge. The README says in
  one line that in a real shop the sheet would stay on the admin's own
  machine and the contractor would be given only its columns.
- The recipe places nothing in a seat's home for this; each seat has a clone
  of the one repository.

Point (b), where the agents' conversation is stored for the real run, is not
changed by this and is still open for the owner.

## Owner, 2026-12-04: a private store repository; details to the planner; keep it simple

- **Decided.** The circle's store for the real run is a private repository,
  and it now exists: `dhnt/riverside-bikes-store`, private, holding a README
  only. Point (b) above is closed.
- **Design details are left to the planner and the sprint manager.** The
  owner's one ask is KISS and MVP: the smallest thing that works, nothing
  built ahead of need.

What that means for the store, kept to the minimum:

- One repository, one circle. It is set as the demo circle's storage with
  the shipped tool (`bashy profile storage set`), exactly as a person would.
- A run starts from an empty store by using a fresh branch of it per run,
  named for the run. No per-run repositories, no cleanup job.
- The seats reach it with the credentials already on the run host. Nothing
  new is built for access.
- After a run the conversation is copied out, scrubbed, and published under
  the run's branch of the public repository, with the one line that the live
  store was private. That copy step is part of R4 and is a short script, not
  a feature.
- The seats get no write access to the public repository.


## Scenario (R0, 2026-12-04, sprint manager)

Written fresh for the public repository; nothing here comes from the private
storyboard. The owner left the starter's line to the manager (2026-12-04);
it stands as below. Published as `scenario/README.md` with the admin's files
in `dhnt/riverside-bikes` at `4790469`; that copy is canonical from now on.

**The shop.** Riverside Bikes is a small independent bike shop by a river
path: it sells bikes, parts and accessories, hires bikes by the day, and
repairs and tunes bikes in its workshop. It wants a simple online shop of its
own, not a marketplace listing.

**Who.** Roles, not people; one person or one tool may hold several.

| Seat | Who in the shop | In the run |
|---|---|---|
| O, owner | runs the business, hosts the app, the only approver | approves the build and the shaped change; decides what is served |
| A, admin | runs the shop day to day: stock, prices, orders, bookings | asks for the change in plain words; loads the price sheet; checks the live page |
| C, contractor | an outside developer with the shaping scope | builds the app from the specs, then shapes it; never approves |

**The starter's line (for the owner's go or no-go).**

In the starter:

1. Shop details: address, phone, opening hours.
2. A catalogue of bikes, parts and accessories, each with a stock code, a
   price and the number in stock; bikes for hire shown with a day rate.
3. A service menu with prices (for example a safety check, a tune-up, a full
   service).
4. A basket and an order: the customer adds items, gives a name and a phone
   number, and places the order; it is paid in the shop or on collection.
   Placing an order reserves the stock and gives an order number.
5. A repair or tune-up booking: a service from the menu, a day, a name, a
   phone number and the bike's problem in a line; a day has a fixed number
   of workshop slots.
6. Staff views behind one staff passcode set at install: orders with a
   status (placed, ready, collected, cancelled), bookings with a status
   (booked, in the workshop, done, cancelled), and editing of stock and
   prices one item at a time.

Not in the starter: taking payment online; customer accounts; delivery;
booking a hire bike online (hire is arranged in the shop); discounts and
vouchers; email or text notifications; more than one shop. Each is a
later shaping pass, and taking payment online is the first a fuller version
adds.

**The run, in two acts.** Every step between seats is a message over
`bashy chat` in the circle's store or the owner's approval on the owner's
line; nobody types a task to an agent (each seat's director starts it, R6).

Act 1, the build. The owner asks the contractor to build Riverside Bikes from
`spec/` at the series' pinned commit. The contractor's agent builds it in a
work copy through the five-step dag; the judge passes; the owner approves;
the app is served on the owner's line. Measured: the time to the first
working app.

Act 2, the change. The admin has an email from the shop's distributor with
the new-season price sheet (`scenario/admin/`, fake data). About two dozen
prices change, too many to edit one by one before the weekend.

1. The admin's agent reads the email and the sheet in its clone and asks the
   contractor, in chat, for a price import in the staff view, naming the
   sheet by its path in the repository. **The headline clock starts with
   this message.**
2. The contractor's agent shapes the change in a work copy: the staff view
   takes a price sheet, shows what would change (old price, new price, and
   stock codes it does not know, which are skipped and listed), and applies
   it when confirmed. It adds contract assertions for the import and
   verifies; the candidate waits on the owner's line.
3. The owner reviews and approves; the served app follows the owner's line.
4. The admin loads the sheet through the staff view and confirms.
5. **The clock stops** when the public catalogue page shows the new prices.

The one visible change: a price import in the staff view, and new prices on
the catalogue.

**The admin's files** (`scenario/admin/`, all fake, with a README saying so):
`request.txt`, the distributor's email; `new-season-prices.csv`, columns
`sku,name,price`, prices in dollars with two decimals, the rows matching the
seed catalogue R1 writes, plus one stock code the shop does not carry (the
import skips and lists it). The contractor may read the whole sheet; a real
shop's sheet would stay on the admin's machine and the contractor would get
only its columns.

**Kept data, so a second starter is a second folder.** Nothing in the lanes,
the recipe or the director names the shop: they read the seat roles, the
spec folder and the scenario's first message from data.

## What exists, rechecked at source (R0, 2026-12-04)

Rechecked at bashy `72b55c45`, yoke `3a951048`, agent-bench `1beba5d`,
conform `52ab73c`. Items 1, 3 and 4 of 'What exists' hold as written;
item 9 is closed by R0 (the standard now says admin). Corrections and
additions:

- **Item 2, the dag.** bashy `examples/desk/form/dag.md` has eight tasks
  (source, build, test, install, run, serve, stop, show), each with Effects
  and Band; five is the minimum `conform spec check` requires. The folder
  also has `contract.bsh` and `checks/`. Runbooks: `shapeware-spec-from-plan`
  and `shapeware-spec-from-app` (writing), `shapeware-source-from-spec`
  (building), in bashy `kb/defaults/pages/`. R1 may use more than five tasks
  (a `serve` task is natural for a shop).
- **Item 5, the gates.** `tests/group-shaping-e2e` uses a stub agent and no
  model server; the in-process scripted model server lives in bashy's Go
  tests (`internal/agentos/genie_apps_e2e_test.go` and its siblings). R2
  takes the model server from there. `tests/circle-chat-e2e` has its own
  `dag.md` and no target in bashy's top-level `dag.md`; R2 adds the gate's
  target there.
- **Item 6.** Record and replay are designed only (`docs/plan-bashy-llm.md`);
  no code in bashy or yoke. As stated.
- **Item 7, the 1024-byte limit** is yoke `pkg/bus/coordination.go`
  (`MaxCoordinationBodyBytes`), applied to circle chat, meet and the bus.
- **Item 8, bands.** As stated for tasks; weave does enforce a band floor
  for judges per issue (`pkg/weave/weave_judge_tier.go`), which R3 can reuse
  for the seat check rather than write a new one.
- **The director's gap is real (R6).** Nothing starts a harness when a
  circle chat message arrives. Closest pieces to reuse: `bashy meet
  dispatch` (yoke `pkg/meet/dispatch.go`) wakes addressed participants for
  one turn each but has no automatic caller; `runRelayDMTurn` (yoke
  `pkg/meet/relay_dm.go`) spawns an agent turn for web and relay messages;
  a circle card listing `@steward` makes the local seat the steward
  (`pkg/meet/contact_chat.go`).
- **Resume, a correction to the review against Sprint 786.** In yoke's tool
  table only claude records a command-line resume (`claude.yaml`, `claude
  --resume {session}`); muse and codex record only the interactive
  `/resume` slash command. R6 must find and record a headless resume for
  muse and codex, or resume by starting a new turn with the answer and the
  prior transcript; the plan's "Muse has one" is not proven at source.

## Stories confirmed (R0, 2026-12-04)

| Story | Verdict | Reason |
|---|---|---|
| R1 | confirmed | as written; its seed catalogue uses the stock codes of `scenario/admin/new-season-prices.csv` (all but `RB-ACC-099`), and the import's assertions read that file |
| R6 | confirmed, stays | the gap above is real and nothing else fills it; start from `meet dispatch` and the steward seat; resume for muse and codex is part of it |
| R2 | confirmed | adds the circle-chat gate's top-level target; model server from the Go tests |
| R3 | confirmed | seat band check reuses weave's judge floor where it fits; waits for Sprint 791 |
| R4 | confirmed | the store copy-and-scrub script is here, as the owner said |
| R5 | confirmed, p2 | no code exists; R2 does not need it |

None cut or merged: each has its own repository, venue or dependency, and
merging would only lengthen the critical path.

## Owner, 2026-12-04: more than a starter, the validation and the poster child

The owner's words: "riverside bikes is more than demo/starter. it is a
validation" and "the poster child of software shaping/shapeware".

Riverside Bikes is three things at once: a starter a shop could take; the
validation that shaping works (the real lane and the gate lane); and the
example people will be pointed at. The third sets the bar for everything
public. It adds no scope; it is the standard R4's publication is held to:

- The public repository is the artefact. Its README lets a stranger
  understand in a minute what shaping is, see the result and reproduce it:
  plain words, no internal sprint or story names, no claim beyond what the
  published run shows.
- Results are honest and complete: runs that failed are published with their
  classification beside the runs that passed.
- Nothing public looks unfinished when R4 publishes: no "in preparation", no
  stale branch names; the spec version and the reference build's commit are
  stated and match.
- If meeting this needs more than R4 can do, the manager says what is missing
  rather than stretching R4.

## Manager and director, 2026-12-05: the real lane's hosts, corrected

The R0 decision ran all three seats of the real lane on the dev box. It does
not work with the product as shipped, and the product is right: a steward seat
is one per OS account on a host (the seat registry lives in the account's own
home, by design), and in production each seat is its own host. Three seats on
one account would mean one steward, so one director across the three parties,
which this plan forbids.

The real lane therefore splits in two:

- **R4a (tonight):** the real three-vendor run on the dev box with each seat's
  harness started directly by the runner from the seats data; no steward and
  no director in the loop. It measures what the real lane exists to measure
  (real agents, public specs, the price-import change from the reference build,
  worst of K, time from request to live page) and is labelled exactly so in
  the recipe, the results and the published notes: "harness started directly;
  director not in the loop".
- **R4b (after the owner acts):** the same run with one seat per host (owner on
  the dev box, admin and contractor on the two test hosts), each seat's steward
  seated and its director dispatching. It needs from the owner only: sign-ins
  for the OpenAI agent and Claude on the two other hosts, one seat confirmation
  per seat at its terminal, and go.

Seating a steward is a grant of authority confirmed by a person at a terminal;
no agent answers it for the owner. The seat directors land with answering off.

## Closure, 2026-12-05 (owner decision via the director: wrap up and close)

**Result.** The sandbox end-to-end lane is green for the owner's cases on the
Linux gate host's containers (run 2, 2026-12-05, 51.2 min in total, no row over
5 min): single owner, single owner without delegation (refuses as required),
owner-admin-contractor, owner-admin, the visitor's Saturday question, visitor
questions off (refused, nothing sent), and the established landing rows. The
two answering-on opt-in rows are red with cause open (todo `f282dd7a`), as at
this sprint's landing; answering stays off and may not be proposed until they
are green. Run 1 was red on two test defects in R2k (the pack's judge used a
jq flag bashy's jq lacks; the visitor setup registered a cli app without build
and test argv); both fixed, proven locally, then run 2. R2k rows: 2 of 3 tries.

**Landed.** bashy `e5cf456d`, agent-bench `5502b68f`, umbrella pins `578cb5c6`.
Riverside Bikes `results/README.md` lists only what was run.

**What each row runs as shipped and what it replaces** (no row proves a step it
replaces):

| Step | solo | owner-admin, aoc, visitor-aoc |
|---|---|---|
| Hub, accounts, owner authorize | fake | fake |
| Visitor asks (visitor-aoc only) | - | shipped site MCP and website layer, anonymous on loopback; the outpost/satellite route in front is fake-replaced |
| Admin reads the visitor room (visitor-aoc only) | - | shipped `bashy inbox`, `bashy meet read` |
| Request between seats | none (the owner's own wish) | shipped `bashy chat send/read` |
| Starting the change | shipped `bashy shape wish`, `bashy delegate` | shipped steward and `bashy director` dispatch |
| The change | stand-in applies a prepared patch | same |
| Verify | in-process shape service with the gate's fixture verifier (real build and judge), not `bashy shape verify` | same |
| Preview | not run (a judge that the served app is unchanged) | same |
| Approval decision | shipped `bashy approve request`, `approve delegate`, `bashy genie` (stub model), `approve allow` | same |
| Activation | in-process approve with a fixture activator, not `bashy shape approve` | same |

The shipped `bashy shape verify/preview/approve` path fails today for a cli app
(todo `35320d70`, found preparing the real single-owner run).

**Visitor row, wall clock** (seconds from the visitor's question; UTC
18:25:42.759 in run 2): admin reads 0.1; admin's request 0.5 to 1.2; the test
starts the contractor's steward 1.2 to 27.5 (setup inside the clock); director
dispatch and the stand-in's change 27.5 to 47.6; harness question round 47.6
to 68.0; verify done 71.2; owner's agent approves under delegation 86.4; a
Saturday booking accepted on the served app 86.5. The model is a stand-in, so
the change step is not an agent's time (real baselines: 64 s price, 89 s
Saturday).

**Story states.** All 29 stories left on the card are closed (done, or
wontfix as recorded: R6c, R7); R2i and R2k accepted at closure. Moved to Sprint 795, not done: R2 (the
native lanes; Linux native stopped after four failures and covered by
containers), R2j, R3, R4, R5, and todo `35320d70`. The real tests were stopped
by the owner (tries 0/3, 0/3); they wait on the signed-in decision page (todo
`f78d9c0c`) and the shipped single-owner path (todo `35320d70`).
