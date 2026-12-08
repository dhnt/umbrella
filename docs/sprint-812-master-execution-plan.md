# Sprint 812 master execution plan: auto defect fixing and shaping from real use

Sprint uuid `a19a788d-766f-5484-a02a-6c3d363a4f5a` (812 is this host's local
label). Manager: claude-opus5.5, at the owner's word on 2026-12-07 ("file new
sprint and close the gap for auto defect fixing/shaping").

## Owner direction (2026-12-07)

- End-to-end tests and workflow validations use sandboxes and fake accounts.
  Real-account and human-in-the-loop checks run after go-live, and what they
  find comes back as defects.
- Live users get automatic bug feedback and automatic shaping. This is built-in
  support for every shapeware-enabled site or app, and dhnt is one.
- Automatic defect fixing and shaping moves the work of staging hypothetical use
  cases to later, when real users do real work.
- **A dedicated epic** (the default workflow's existing `auto-issue-resolution` epic, which `bashy triage` already files into; this plan first called it `autofix`), with a designated sprint manager** who
  triages and prioritizes the feedback queue (feature requests and bug fixes).
- **Automatic runtime-error reports are p0** and are fixed immediately after
  they are reported.
- **Any user can file a bug or a feature request, public visitors included.**
  The example is the demo video's request for Saturday opening hours on
  Riverside Bikes.

## Goal

A failure that a real user hits in the dhnt product reaches dhnt's maintainers
as a redacted, deduplicated defect. It then starts the existing shaping workflow
on its own, bounded and able to be switched off. The product here is the bashy
client and the hosted hub.

## What exists (read at source on 2026-12-07)

- **The field loop (Sprint 730, report `docs/sprint-730-report.md`).** A
  runtime error in a shapeware app's console heals through the incident path.
  An issue feed (`shape-feed`, a GitHub label or a JSON file) files a todo with
  a source-derived id, then a wish. Every unattended source passes one guard:
  - the host's bound wins over `shaped.json`;
  - a wall-time bound;
  - an off switch;
  - a single decision log (`bashy shape auto off|on|status|log`);
  - verified changes activate automatically, and the owner can undo.

  A user's own shapeware apps are therefore covered. Their visitors can also
  wish through the Genie button.
- **Left out of Sprint 730 on purpose:** capturing failures from terminal runs,
  outside the console.
- **The client today:**
  - a failed verb prints a `bashy-recommend-v1` correction envelope (yoke
    `pkg/recommend`);
  - an unknown flag is recorded only to the local `~/.bashy/wishes/flags.jsonl`
    (yoke `pkg/flagwish`).

  Nothing leaves the machine.
- **The hub today.** `/report` is a content-abuse form for the public feed, not
  defect feedback. The hub has no endpoint that receives client defects, and no
  record of its own server errors as defects.
- **Visitor requests exist only as messages.** The public site MCP tool
  `site_request` (bashy `internal/agentos/mcp_site.go`; opt-in per site with
  `visitor_questions`, rate-limited per visitor) delivers a visitor's question
  to the site's first admin as one room message. It never reaches a queue, a
  todo or shaping. Members and owners wish through `shape_wish` and the Genie
  button.
- **bashy's own repository is shapeware-enabled** (`shapeware/index.bsh`,
  surface `shape`). It is a valid target for a shaping wish.

## Gap

1. **Runtime errors.** The dhnt product does not report its own failures from
   real use, and nothing turns them into shaping: client capture, transport
   and aggregation, and a feed into the field loop.
2. **Requests from any user.** A bug or feature request, from a visitor, a
   member or an owner, has no common queue. A visitor's request is a chat
   message only.
3. **Triage.** No one owns the queue. There is no designated manager, no
   priority rule and no path from the queue into an epic's sprints.

## Architecture (agreed with the owner, 2026-12-07)

**An issue is a todo with a source.** The only new concept is a detector;
everything after it is a workflow bashy already has.

1. **Detect.** Every source files the same thing through one helper
   (`pkg/issue.File`): a todo in the existing store. It carries `--origin`,
   `--reporter` and `--id` (Sprint 730 F2). The id is derived from a signature
   or the normalized text, so a repeat raises a count instead of adding an
   item. Text is fenced. The todo store is the queue: an owner's app files
   into the owner's store, and the dhnt product into its repository's store
   (Phase 2, through the hub). The sources are:
   - client runtime failures (D1);
   - the hub's server errors (Phase 2);
   - shapeware console incidents (Sprint 730);
   - user requests: `site_request` from visitors, Genie and `shape_wish` from
     members, and `bashy feedback request`.
2. **Route.** A small YAML policy plus the chain of command (`bashy team`,
   `approve request`).
   - A runtime error in something with a known owner shapes at once, as p0,
     under the `shape auto` guard, and only notifies the chain.
   - Everything else raises a chain request of kind `triage`. The first seat
     whose `decides` includes `triage` takes it: `admin:autofix`, held by a
     person or an agent the owner seats. That seat delegates or escalates, and
     a request left undecided climbs on the chain's deadlines.
   - `triage` is a tag a role decides, not a new kind of seat.
   - An agent in that seat runs one skill-script by the policy and escalates
     only the exceptions.
3. **Resolve.** Two existing paths. An app or shapeware issue goes through
   shaping (wish, candidate, verify, activate or offer, undo). A product code
   issue becomes a story in the `autofix` sprint (weave, review, merge, release
   train). The todo closes with its evidence, and the reporter is told through
   the channel it came in on: the inbox for members and owners, and the site
   request's reply record for visitors.
4. **Learn.** A closed issue leaves a known-issue note or a candidate kb page.
   After go-live, the release train's real-use checks come back in as detector
   input.

## Built-in shapeware support, and the Riverside Bikes demo (owner, 2026-12-07)

**Every shaped app gets this with no change to the app.** The issue path lives in the shapeware layer bashy already serves in front of every shaped app: the website shaping layer, the site MCP (`site_request`, `shape_wish`), the Genie and Shape panel, and console incidents. It is switched per app with the existing `site.json` and `shaped.json` settings: `visitor_questions` for visitor intake, and the Sprint 730 `shape auto` guard. Riverside Bikes, a starter app, gets all of it with no change to its own code.

**bashy is a tool for building apps, not an app (owner, 2026-12-07).** Sprint 812 delivers primitives an app builder uses, not app features:
- verbs: `bashy feedback`, `bashy approve request --kind triage`, `bashy team`;
- MCP tools in the shapeware layer: `site_request`, `shape_wish`;
- one skill-script the admin seat runs;
- data formats: the issue todo, and the owner's rules file.

An app turns them on through its settings and gains them with no code of its own. Bashy builds no app pages or app-specific flows.

**Generality (owner, 2026-12-07): the demo is one use case, not the design.** The issue workflow (intake, triage through the chain, shaping, policy-checked approval, reply, learn) must work the same for any shapeable app.
- **No app-specific code.** Nothing in bashy or yoke names Riverside Bikes, opening hours, prices or any other domain term. The owner's rules are generic. A rule matches on request kind, reporter tier, source and labels, and may bound a numeric field the request declares (a limit with a unit). Riverside's Saturday and 5-percent rules are fixture data only.
- **The admin's delegation is generic.** It names a role and a shaping target, never a feature.
- **Two unrelated apps in the proof.** The workflow is proven on Riverside Bikes, the demo, and on `form`, the Sprint 730 field-loop app, with no change to either app.

**The demo video's story** (four people, Saturday opening; todos d42aa8d5 and a1fb1acc; Sprint 794 R2k built it as the `recipe-visitor-aoc` row in bashy `tests/starter-gate-e2e`), mapped to this sprint:

| Demo step | Today | With Sprint 812 |
|---|---|---|
| A visitor asks "Can I book on Saturday?" | `site_request` sends a message to the admin's visitor-questions room | The same message, plus Intake files a feature todo in the app owner's store (fenced, tier visitor) |
| The admin hands it to the contractor (Saturday 09:00–17:00) | The admin reads the room and messages the contractor by hand | A `triage` chain request reaches the admin's seat. The admin, a person or an agent, delegates by role to the contractor with the detail, and that becomes a shaping wish on the todo |
| The contractor's agent shapes, and the change is verified | Shaping workflow | Unchanged |
| The owner approves, automatically under delegation | A delegated agent decides; nothing checks its rule | The owner's rules as YAML (folded in from todo 36f57254), checked by code: extra opening hours are allowed by rule; a 5 percent price request is allowed; a 20 percent one goes to the owner. The decision records the rule that allowed it |
| The visitor can book on Saturday | The visitor is never told | The todo closes with its evidence, and the visitor's request record gets the reply |
| The time from question to bookable, stated in the video | Measured by hand from step timings | Recorded on the todo from filing to close |

The admin's Shape button (todo a1fb1acc, H2) files through `shape_wish` into the same Intake at member tier.

**Proof uses the demo's own gate.** The Phase 1 proof extends `tests/starter-gate-e2e` `recipe-visitor-aoc` rather than a new harness:
- the four seats are fake accounts with stand-in agents;
- it asserts the todo, the triage request, the delegation, the policy-checked approval, the reply to the visitor and the recorded time;
- `recipe-visitor-aoc-questions-off` must still refuse;
- a policy negative: a 20 percent price request reaches the owner instead of being approved.

**The existing workflow's triage step.** The default solo-first workflow already has a `triage` step (`bashy triage --from gh:REPO|room:CHANNEL`, examples/triage). It reads an outside queue, deduplicates, classifies and files stories into the `auto-issue-resolution` epic, and is run by whoever holds the workflow's `triage` role (`bashy workflow link NAME triage AGENT`). Sprint 812's `team-triage` acts on items that are already filed, from the chain's triage seat. The two are one workflow and should read as one: follow-up story "unify triage" (Phase 1 close-out or Phase 2).

**Where the owner's approval is checked (manager, 2026-12-08).** The rules are checked once, at triage, and the same code checks a delegated allow:
1. The seat's `approve allow` on the triage request passes only if a rule allows it, and the decision records the rule id.
2. An allowed item is shaped and activated under the app's own autonomy setting and the Sprint 730 guard.
3. An item outside the rules is escalated to the owner and never shaped.

There is no second rules check at activation, and no numeric-field path on intake: numeric limits stay unit-tested in yoke `pkg/ask`.

## Stories

**Phase 1: local, no hosted change.** Owners' own apps and hosts, end to end.

| Story | Scope |
|---|---|
| D1 `3516bac13231` (accepted) | Client capture: `pkg/feedback`, with allowlist redaction, a signature, a count, an off switch and the `feedback` verb. |
| Intake `9106cf6cbc63` | `pkg/issue.File` and `bashy feedback request`. `site_request` gains a bug or feature kind; Genie and `shape_wish` file the same todo. |
| Route and triage `41970930b095` | The `triage` request kind; a YAML policy; the admin's `team-triage.bsh` (delegate, park, raise or escalate); p0 runtime errors shape at once; the reporter is told on close. |
| Owner rules `36f57254d9e9` | Folded in. The rules are generic (kind, tier, source, labels, and a bounded numeric field with a unit); app examples are fixture data only. The owner's automatic-approval rules as YAML, checked by code at approval time (extra opening hours; a price change within a limit), and the decision records the rule. Requests outside the rules go to the owner. It reuses the approval chain and delegation as they are. The same file carries the triage defaults. |
| Proof `9b134b044799` | It extends `starter-gate-e2e` `recipe-visitor-aoc` (the demo's four-person Saturday story) with the 812 assertions above, plus the questions-off and 20-percent negatives. A shapeware console incident files p0 and shapes at once, and a repeat raises the count. The same run then repeats on `form` (field-loop-e2e's app), with its own fixture rules: a visitor bug, triage, a fix, approval and the reply, with no change to bashy or the app between the two. |

**Phase 2: crosses the hub, rides the release train.** dhnt's own defects
reach its maintainers.

| Story | Scope |
|---|---|
| D2 `2efcbf60f159` | The outbox drains to the hub; the hub aggregates by signature. Fake hub first, then hosted. |
| D3 `fb4986ef4ce2` | `shape-feed` source `hub-feedback`, into the product repository's store; ends at a verified candidate. |
| D4 `c25079be2d18` | The hub's own server errors as a detector, with the same schema. |

Order: Phase 1 runs Intake and Route in parallel (yoke first, then bashy),
then the Proof. Phase 2 starts once Phase 1 is accepted. Merge yoke first, then
the bashy cascade (every nested module), then the umbrella gitlinks.

## Phase 2 wire contract (fixed 2026-12-08 so D2, D3 and D4 run in parallel)

Records are yoke `pkg/feedback.Record` (schema `dhnt-defect-v1`): signature, verb, flags, code, class, cause (redacted), os, arch, version, count, first_seen and last_seen. Field names are as in its JSON tags.

- `POST /api/v1/feedback`
  - Auth: the caller's existing account token (the same bearer the client already sends).
  - Body: `{"records":[Record...]}`, at most 100 records and 256 KiB.
  - Reply: `{"accepted":N}`.
  - The hub re-checks redaction length limits and refuses any record whose schema is unknown.
  - It is idempotent per (account, signature, last_seen).
- **Aggregation** is by signature across accounts: the summed count, the earliest first_seen and latest last_seen, distinct reporting accounts (count only, never the identities), and one sample record (the latest). The source is `client`, or `hub` for D4.
- `GET /api/v1/admin/feedback?since=RFC3339&limit=N`
  - Auth: the maintainer scope (the existing superadmin role).
  - Reply: `{"items":[{"signature","source","verb","class","code","version","os","arch","count","accounts","first_seen","last_seen","sample":Record}]}`, newest last_seen first.
- **Client drain** happens at an existing network moment (`bashy inbox`, `bashy update`, `outpost connect`). It is best-effort, never blocks, and backs off exponentially. Records stay in the outbox until accepted, and `bashy feedback status` shows the pending count. The off switch stops capture and drain.
- **Maintainer feed:** `shape-feed --source hub-feedback` reads the admin GET and files one todo per signature through `pkg/issue.File` (signature-derived id; the count updates) into the product repository's store, ending at a verified candidate.

## Decisions (made by the manager under the owner's direction; the owner may override)

- **On by default, with an off switch.** The owner asked for automatic feedback.
  Records are redacted at capture, before they are written, and the off switch
  is one verb. The first record written prints one line saying so, with the
  off command.
- **The destination is the user's own hub**, which already holds their
  account. Records go nowhere else.
- **Product repositories end at a verified candidate.** For the dhnt product's
  own source, an automatic merge to main is out of scope. The Sprint 730
  auto-activation rule stays as it is for a user's shapeware apps.

- **Priority rule.** Runtime errors are p0 and start at once. The admin
  triages user requests: a reproducible bug is p1 and a feature is p2, unless
  the owner sets otherwise.
- **Triage is a chain-of-command seat, not a new service.** The owner chooses
  who holds `admin:autofix`, a person or an agent. Escalation and delegation
  are the Sprint 791 chain's own, and an empty seat falls through to the
  steward and above.
- **Visitor text is untrusted.** It is fenced (the Sprint 730 fence helper),
  rate-limited, and never runs as an instruction.

## Non-goals

- No real-account or human-in-the-loop acceptance (owner, 2026-12-07).
- No staged hypothetical scenarios beyond the one sandbox e2e. Real use drives
  later fixes.
- No hosted deploy from this sprint. Hosted changes ride the release train.
- Nothing new for a user's own shapeware apps; Sprint 730 already covers them.

## Rules

As in the umbrella CLAUDE.md: current heads, root cause before any fix, targeted
tests on the dev box, the e2e on the gate host, hosts by role, and no hosted
internals in this repository.

## Outcome, 2026-12-08 (ended by claude-opus5.5)

All stories accepted. The issue workflow is built-in shapeware support for any shaped app, built from primitives bashy already had.

- **Detect.** `bashy feedback` capture (allowlist redaction, signature and count, off switch) and `pkg/issue.File` (a deduplicated todo in the app's own issue list, `bashy todo --app APP`).
- **Route.** A `triage` request kind in the chain of command, the `admin:autofix` seat, and the owner's rules as YAML. The rules are checked by code at triage (`bashy approve rules`), and the decision records the rule id. Runtime errors are p0 and start shaping at once.
- **Resolve.** Shaping through the existing workflow (`shape wish --todo`), then `todo --app APP resolve`, which replies to the reporter (visitors through `site_request_status`).
- **Triage scripts.** `bashy team-triage` decides; `bashy triage --from feedback:APP` unifies it with the workflow's triage step.
- **Phase 2.** The client drains its outbox to the hub. The hub aggregates by signature and records its own errors (`POST /api/v1/feedback`, `GET /api/v1/admin/feedback`; hosted `dev` 99c5c31, rides the release train). The maintainer feed is `shape-feed --source hub-feedback`.
- **Evidence.**
  - field-loop-e2e PASS on the gate host: the `form` case end to end, filing to close in 26.6s, plus the Sprint 730 checks.
  - Hosted tests on the gate host, base against head: no new failures.
  - Package and unit tests throughout.
  - The starter-gate container lane (the Riverside demo rows) failed three times on venue reasons; the owner accepted on the field-loop evidence and moved the venue fix to Sprint 813 S7.
- **Gaps found by the gate runs and fixed generically:**
  - the shaping request text;
  - the app issue list;
  - `shape --todo` resolution in that list;
  - tracking order;
  - feedback origins in tracking;
  - owner-session calls in the harness;
  - `feedback request` flags for aggregate sources.
- **Follow-up.** Live checks with real users after go-live (todo 3442ae69).
