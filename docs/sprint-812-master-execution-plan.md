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
- **A dedicated epic, `autofix`, with a designated sprint manager** who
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

## One queue, two lanes

- **The queue's triage point is the chain of command** (`bashy team`, Sprint
  791). A host role, `admin:autofix`, is grafted under the steward and held by
  whoever the owner configures, a person or an agent. Every report is raised
  as a chain request (`bashy approve request`, routed by the chain), so it
  reaches that admin first.
- **The admin delegates or escalates.** To delegate, the admin pulls the item
  into the `autofix` epic's sprint and hands it to its conductor or an agent.
  To escalate, it passes the item up. An undecided report climbs on the
  chain's existing deadlines (steward, then assistant, then owner), so nothing
  waits on a vacant seat. There is no new daemon and no new routing.
- **Runtime errors: p0, start at once.** A captured runtime error (the
  client's, the hub's, or a shapeware app's console incident) is filed p0 and
  starts shaping immediately under the existing guard (bounds, off switch,
  decision log). The chain request that reaches the admin is a notice, so
  nothing waits for an answer. It escalates only if the automatic attempt
  fails or runs out of bounds.
- **User requests: triaged by the admin.** A bug or feature request from any
  user, public visitors included, is raised as a chain request carrying the
  fenced request text, the reporter's tier (visitor, member or owner) and its
  source. The admin deduplicates it, sets the priority (reproducible bug p1,
  feature p2, unless the owner sets otherwise), and delegates or escalates. A
  request pulled into a sprint is shaped through the normal workflow.

## Stories

| # | Story | Repo | Size | Reuses |
|---|---|---|---|---|
| D1 | **Client capture.** Three things write one defect record each to a local outbox: a failed bashy verb (non-zero exit with its correction envelope), a panic, and a flag wish. The record is redacted: verb path, flag names, error code and class, the cause text after redaction, OS and architecture, and bashy version, with no argument values, paths, hosts, emails or tokens. A signature (verb, code, version) deduplicates repeats and counts them. Verbs: `bashy feedback ls`, `show`, `off`, `on`. Capture never changes the command's exit status or output. | yoke (`pkg/feedback`), bashy (hook where the envelope is printed) | M | `pkg/recommend`, `pkg/flagwish` |
| D2 | **Transport and hub aggregation.** The outbox drains to the user's hub at an existing network moment (inbox, update or connect), never blocking, with a retry. Wire: `POST /api/v1/feedback` (the caller's token; records only) and `GET /api/v1/admin/feedback` (maintainers: signature, count, first and last seen, sample record). Built in the fake hub (`pkg/fleet/cloudboxfake`) first. The hosted endpoint is merged to dev, verified on the gate host, and rides the release train. | yoke, hosted | M | fake hub, hub token auth |
| D3 | **Maintainer feed.** `shape-feed` gains a source `hub-feedback`. It reads the aggregated reports with a maintainer token, files one todo per signature (id derived from the signature, so a re-read creates no duplicate, with the count updated), and calls `shape wish` on the product's shapeware under the existing guard. For the product's own source repository, the run ends at a verified candidate offered to the maintainers. Auto-merge into a product branch is not part of this sprint (see decisions). | bashy (`examples/shape-feed`), yoke | S-M | Sprint 730 F2/F3 |
| D4 | **The hub as a source.** The hub's own unhandled server errors (5xx and panics in its handlers) write records with the same schema, already redacted, into the same store D2 aggregates. Hosted only, release train. | hosted | S | D2 store |
| D6 | **The queue and its admin in the chain of command.** One queue in the todo store (origin `feedback`, kind bug or feature, reporter tier, source ref, signature or request id). A host role, `admin:autofix`, is grafted under the steward (`bashy team add admin:autofix --reports-to steward --scope host`), held by a configured person or agent, and decides `feedback` requests. Each queued item raises one chain request to it. A runtime error's request is a p0 notice; its shaping has already started. The admin delegates (pulls the item into the `autofix` epic's sprint with `todo edit --sprint` and assigns it) or escalates, and each decision is recorded on the item. An undecided request climbs on the chain's deadlines. In tests a fake agent holds the seat and answers on the owner's behalf. | yoke (team request kind, todo), bashy skill-script | M | `bashy team`, `bashy approve request`, timed climb, the todo store |
| D7 | **User-initiated requests from every tier, visitors included.** `site_request` keeps its per-site opt-in and rate limit, and gains a kind (question, bug or feature). Today it messages the site's first admin. Instead, a bug or feature becomes a queued item and a chain request to `admin:autofix`, as fenced, untrusted text; a plain question keeps today's message. Members and owners file through `shape_wish` and the Genie button, and on the CLI through `bashy feedback request "..."`, into the same queue. Proof row with fakes: a visitor asks Riverside Bikes for Saturday hours; the request reaches the admin seat; the admin delegates it; shaping produces a verified change (agent-bench `visitor-aoc`). | bashy (mcp_site, feedback verb), agent-bench | M | `site_request`, the Genie wish form, `shape_wish`, `bashy team` |
| D5 | **Proof.** A sandbox e2e with fakes on the gate host, extending `tests/field-loop-e2e`. Besides the runtime-error path, it covers a visitor's request reaching the queue and being triaged. A fake user's bashy fails a verb, which yields one redacted record (asserted free of the fixture's email, path and host). It reaches the fake hub, and a second failure raises the count, not the record total. The `hub-feedback` feed files one todo and one wish that the fake agent verifies. `bashy feedback off` stops capture. A fake hub 5xx yields a record with the same schema. field-loop-e2e and circle-chat-e2e stay green by name. | bashy tests | M | field-loop-e2e harness |

Order:
1. D1 (running), then D2 and D3 in parallel (both against the fake hub).
2. D6 after D3. D7 can start once D6 defines the queue fields.
3. D5 last; it also covers D6 and D7.
4. D4 runs alongside D2 on the hosted side. Merge yoke first, then the bashy cascade
(every nested module), then the umbrella gitlinks.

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
