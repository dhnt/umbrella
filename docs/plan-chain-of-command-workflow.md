# Plan: the chain-of-command workflow, default experts, and a shapeable workflow

Status: REVIEWED with the owner (2026-12-02; rulings below). Delivered so far: `bashy workflow` starters, the owner's model rules, and per-run budgets with a cost catalog. Remaining work is backlog Sprint 773 (W1 runner, W2 link provisioning, W3 triage expert, W4 research expert, W5+W7 auto-issue-resolution end to end, W6 workflow as a shapeable app); it starts after the owner's go.
Follows Sprint 767 (vendor assistants, group shaping, owner autonomy level D9).

## Goal

A small business runs its operation unattended with AI help. The owner gives business requirements and go/no-go
decisions; a contractor is an occasional escalation for deep technical work. Out of the box, issues and requests
flow through a default workflow to a live change without setup; the owner or contractor reshapes that workflow to
fit any business.

## Principles (owner, 2026-12-02)

1. **Rod, not fish.** The engine knows nothing about triage, research or operations. It provides one generic
   mechanism: a chain of command whose links are registered agents.
2. **Experts are registrations.** Any expert is a named agent (`bashy agent add NAME --model ... --description ...
   --permission auto|ask|review|deny`, removed with `bashy agent rm`) provisioned into a link.
3. **Defaults make it work on day one.** bashy ships default experts as ordinary skill-scripts in `examples/`,
   registered by `bashy-defaults` like the other default commands, and a default workflow that uses them. All of it
   can be removed or replaced.
4. **The workflow is a shapeable app.** Links, queues, target epic, escalation and the autonomy rule are plain data
   (YAML) with a shapeware spec. The owner (wish) or contractor (shape) changes it through the normal shaping loop:
   candidate, checks, owner approval or the owner's `auto` rule, undo.
5. **The workflow app lives in `examples/`, not the core (owner, 2026-12-02).** The runner, the workflow data, the
   provisioning verbs and the default experts are an example app (`examples/workflow/`, Bash# skill-scripts plus YAML),
   registered by `bashy-defaults`. The core gains nothing; the example composes existing verbs.
6. **Personas, not people (owner, 2026-12-02).** Owner, admin, member and contractor (A/O/C) are roles. One person may
   hold all of them and one agentic tool may act every link; every workflow works equally well that way. Several
   people and assistants from different vendors are a supported feature, never a requirement.
   No role has a fixed count: many visitors, several co-owners, a team of admins, as many contractors as an issue
   takes; a decision by a role with several people follows the owners' own rule (any one owner by default), which
   is part of the shapeable workflow.
7. **The person sits at the end of the chain** and is asked only for go/no-go and non-delegable decisions (deploy,
   security, credentials, money, delete, access). Sprint closure never waits on a person; live use after go-live feeds
   back through shaping.

## What exists (reuse, do not rebuild)

| Need | Existing piece |
|---|---|
| Register or remove an expert | `bashy agent add` / `rm` / `list` / `show` |
| Approvals, delegate, non-delegable tags | `bashy approve` (request, allow, deny, wait), `approve delegate` |
| Who to ask, answers become rules | `ask-route`, decision records (Sprint 762) |
| Owner's unattended go-live rule | `bashy shape autonomy` (D9: observe, approve, auto; widening needs the owner) |
| Issue sources | `gh` (GitHub issues), Klatch rooms/channels, `bashy todo`, the field loop (incidents, feeds) |
| Search and research | the `search` service door and its providers; git repo search |
| Issue to spec to candidate | shapeware runbooks (`shapeware-issue-to-spec`), `bashy shape wish/verify/approve/undo` |
| Stories and epics | `bashy sprint` / `bashy todo` |
| Scheduling | `bashy schedule` |

## Gap (the only new mechanism, in `examples/`)

Provisioning a registered agent into a link of a workflow, and running a request through the links: each link
receives the item, acts within its permission mode, and either completes, hands to the next link, or escalates.
Both are part of the example app; no core change. If the example finds a missing core verb, that verb is filed as
its own small story first (a generic verb, never workflow-specific).

## Stories (proposed)

- **W1 Workflow data and runner.** A workflow is YAML: ordered links (agent name, what it handles, permission mode,
  timeout, escalation target), inputs (queues), outputs (epic, shaping), and the autonomy rule. A runner (Bash#
  skill-script in `examples/workflow/` composing existing verbs, scheduled by `bashy schedule`) moves each item through the links and records
  every hand-off as a decision record. No per-role code.
- **W2 Provisioning verbs (example commands, not core).** Add or remove an agent at a link of a named workflow (thin verbs over `agent add/rm` and
  the workflow data); list the chain; show where an item is.
- **W3 Default triage expert.** Skill-script in `examples/`: reads an issue queue (GitHub issues of a repo, or a Klatch
  channel such as `issues/`), classifies bug / issue / feature, de-duplicates, sets priority, files a story in the
  default epic `auto-issue-resolution`.
- **W4 Default research expert.** Skill-script in `examples/`: for a triaged item, web search and git repo search
  through the existing `search` door, writes a solution sketch back onto the item for the next link.
- **W5 Starter workflows = the Sprint 767 journeys (owner, 2026-12-02).** The workflows that ship in
  `examples/workflow/` are the ones Sprint 767 already proves in its fleet e2e and the showcase demo storyboard,
  written as workflow data so each runs out of the box and can be reshaped:
  1. **group-shaping** (V8, D9): a member's assistant wishes, the candidate is previewed, the owner's chain approves or
     the owner's `auto` rule puts it live, undo; outsiders refused.
  2. **meeting** (V6, V11, V12): members on different assistants meet in one room (Klatch fast path), run a
     brainstorm, answer a form, open a viewer.
  3. **hand-off** (V14, V15): a Shape request picks the member's own assistant or the site owner's agent, opens it
     beside the page, the claimer returns a candidate for approval.
  4. **share-and-shape** (V17, demo storyboard): from the owner's requirement, a research agent (registered, default
     web and repo search) finds the relevant material; each item's owner approves sharing it with the circle by
     time-boxed reference; the group brainstorms and shapes the app together; the owner approves; undo. No source is
     hard-coded.
  5. **auto-issue-resolution** (new): triage from GitHub issues or a Klatch `issues/` channel into the epic, research
     attaches a solution, then the group-shaping workflow takes over.
  Each starter names its links as registered agents (defaults provided), so an owner swaps agents without editing code.
- **W6 Workflow as a shapeable app.** The workflow YAML gets a shapeware spec and contract (rules first), so a wish
  ("send feature requests to me before research") produces a candidate workflow that is checked and approved like
  any app change, with undo.
- **W7 Sandbox e2e (fakes, minutes, gate host).** Reuse the Sprint 767 fleet scenario legs (V8 MVP + no-human,
  V12 meeting, V14 hand-off) but driven through the starter workflows, so the same assertions prove the workflow app.
  Every leg also runs single-person: one person holding every role on one agentic tool, same assertions.
  Then the new legs: A fake GitHub issue and a Klatch `issues/` post enter; triage files
  stories into the epic; research attaches a sketch; shaping produces a candidate; under `auto` it goes live with no
  human step and the owner is notified; one non-delegable case reaches the owner for go/no-go; one owner wish reshapes
  the workflow and the next item follows the new chain; an agent removed with `agent rm` drops out of its link.

## Non-goals

- No core change: the workflow app, runner, provisioning and default experts are all in `examples/`.
- No built-in specialist engine code; no fixed role list.
- No hosted (cloudbox) change unless a gap is filed first; the workflow runs on the owner's outpost.
- No live vendor or human acceptance as a sprint gate.

## Risks

- Untrusted issue text reaching an agent with wide permissions: links run in their registered permission mode; issue
  text never widens a level or envelope (autonomy design, section 4.2); non-delegable atoms always reach the owner.
- Cost: research and build links spend model budget; each link carries a budget and the workflow a total cap.
- Loops between links: a hop limit and a per-item time budget, then escalation.

## Verification

Unit tests per story; W7 is the sprint e2e on the gate host in the official image.

## Delivered so far

`bashy workflow` (bashy `examples/workflow/`, commit `0358b89a`): the five starters as recipes (`list`, `show`,
`init` for the owner's shapeable copy), registered by bashy-defaults. The runner and provisioning (W1, W2) remain.

## Validation: a classroom case (2026-12-02)

A competition class was mapped onto the starters as two owner workflows, reshaped from the existing starters with no
new example: a weekly rhythm (teacher posts the week's requirement, the class meets and rates pitches, students
submit by pull request, team leads review, a teacher merges, the session is recorded) and a team deliverable flow
(research and originality check, prototype app, report PDF, video through video-production, team-lead integration,
the teacher's go for the external registration and upload). Personas: teachers = co-owners (any one decides), team
leads = admin and contractor, students = contractors; several teams. Both validated against the starter schema and
were listed and shown by `bashy workflow`. Gaps for W1/W2, none blocking:

1. **Schedule and deadlines** are not first-class: steps carried an ad hoc `due`; the runner needs a cadence (weekly)
   and per-step deadlines it can enforce and escalate on.
2. **One workflow, several instances** (one per team): `init` copies a starter under its own name only; add
   `init STARTER --as NAME` (or an instance parameter such as the team).
3. **The decision rule for a multi-person role** was an ad hoc `decide` key; make it a documented field.
4. **Non-gateway steps** (branch and pull request, a repository script, an external site) are expressible because
   `via` is free text; the runner must treat such steps as agent-performed or person-performed, not as gateway calls.

### Owner decisions on the gaps (2026-12-02)

1. **Every workflow is time-bounded.** A `timebox` bounds the run; a step may carry `due`. Overdue is a decision
   escalated up the chain (next link, then any owner), never silent. The runner (W1) enforces it.
2. **Instances:** skipped for now. Independent copies, each managed on its own, are enough.
3. **Co-owners have equal authority:** any one of them gives the final decision. No quorum field.
4. **Points of contact, a rod:** a step reaching an outside system names a `contact`. The workflow's `contacts` hold
   `route` (a registered bashy command, a service-door provider or a gateway connector), `credentials` by secret name
   only (resolved at run time with `bashy secret exec`, never written into the workflow), non-secret `config`, and the
   `holder`. Like a human team's point of contact: swap the contact, not the workflow. Registering or changing a
   contact's credentials is an owner's decision.

Delivered in `bashy workflow` (bashy `656dd817`): every starter has `timebox` and `overdue`; video-production and
auto-issue-resolution declare contacts (channel, issue-queue); tests enforce timeboxes, secret-name credentials and
declared contacts.

### Simplified (owner, 2026-12-02, later)

- **No contacts section.** A step that reaches an outside system names a registered command, provider or connector in
  `via`; credentials are bound at that registration by secret name; the step's `actor` is the point of contact, the
  admin by default, the owner when there is no admin. The owner keeps go/no-go and credential changes.
- **The only missing piece is enforcing the time bound** (story dd7676af, Sprint 767): `bashy workflow start / done /
  finish / overdue --escalate`, one escalation per overdue item to the next link then any owner, scheduled with
  `bashy schedule`.
- **MVP (owner, 2026-12-02):** only a time bound per workflow run (one issue), so nothing loops indefinitely:
  `start`, `finish`, `overdue --escalate`. Per-step deadlines, step tracking, instances, and the rest of W1/W2 are
  deferred.
- **Budget, not only time (owner, 2026-12-02):** each run has `budget: {time, tokens, dollars, ...any named
  dimension}`; time counts from start, other dimensions are charged to the run (`bashy workflow charge RUN
  KEY=AMOUNT`); exhausting any one escalates once up the chain. Starters carry budgets (bashy `4a7e7999`).
