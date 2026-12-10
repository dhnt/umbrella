# The autonomous feedback loop: what exists, what is disconnected

Evaluation and plan, 2026-12-09. Proposal only: nothing here is authorized
for build until the owner approves a sprint. Requirement: umbrella todo
`4fe66098` (triage before escalating). Related: todo `889d8e8d` (the case
that prompted it).

## The loop (owner outline, 2026-12-09)

Request queues (user requests, runtime errors, OTel signals) → triage,
prioritize, plan → sprint or todo list → story → analysis as a
question/answer list → answer and act, or escalate one level → repeat.

The analysis is recursive: a question that cannot be answered yet is split
into smaller ones until each has an answer, can be answered, or escalates.
Answers rest on facts found now (code, measurement, current practice,
cited), not on an agent's memory. Other agents or models are consulted when
the problem warrants it. The response is chosen by cost and timing: a
blocked user gets a workaround first, and the proper fix follows as its own
todo. A person sees only go/no-go or A/B/C in plain words.

The goal: bashy tools, all of them shapeable apps, improve themselves
without pulling a person in when there is no need.

## What exists (read from the code, 2026-12-09)

Every stage has working pieces. The loop breaks at the joins.

| Stage | Exists | Where |
|---|---|---|
| Intake | Failed commands and unknown flags are captured, redacted, to a local outbox keyed by signature | yoke `pkg/feedback/feedback.go` (`Capture`) |
| Intake | Filing by signature: a repeat raises "seen N times"; a `runtime` item is filed as a p0 bug | yoke `pkg/issue/intake.go` |
| Intake | Shaped-app incidents: a serving error starts a repair and files an issue in the app's list | yoke `pkg/webconsole/shaped_incident_capture.go` |
| Triage | New issues are routed; non-app ones raise a triage request on the approval chain | bashy `internal/agentos/issue_route.go`; yoke `pkg/ask/triage.go` |
| Triage | `bashy triage` (classify, dedupe, prioritize) and `team-triage` (owner rules: delegate, park, escalate) | bashy `examples/triage`, `examples/team-triage` |
| Backlog | `bashy todo`, `bashy sprint` | yoke `pkg/todo`, `pkg/weave` |
| Execution | `weave add --from-todo`, `weave autopilot` (claim, launch, verify, merge); apps: `shape auto` decides by autonomy level | yoke `pkg/weave`, `pkg/shape/autonomy.go` |
| Decision | `bashy approve` with delegation and owner rules; chain escalation; decisions written as records | yoke `pkg/ask/approval.go`, `climb.go`, `decision_record.go` |
| Decision | `ask-route`: rule → kb → model → manager → person, with a question-shape check | bashy `examples/ask-route` |
| Learning | `kb retro`; `graph learn` promotes execution observations; `ask-route` drafts candidate rules | yoke `pkg/kb`, `pkg/execlog`; `examples/ask-route` |
| Closing | A resolved `feedback:*` todo replies to its reporter | bashy `internal/agentos/issue_reply.go` |

## The disconnects

1. **A fixed bug that comes back stays closed.** A repeated signature on a
   closed todo only raises its count (`issue/intake.go`); nothing reopens it
   or tells anyone. This breaks "failures are loud" at the exact moment a fix
   has failed.
2. **Decisions are written but never read.** Approval and triage decisions
   become records, but `approve` and triage never look them up, and
   `ask-route` (the one piece that looks up rules and kb, and checks a
   question's shape) is not called by `bashy ask` or `bashy approve`. So the
   same question can reach a person twice. This is the core of todo
   `4fe66098`.
3. **Triage has no automatic consumer outside apps.** A non-app triage
   request climbs to a person; nothing turns a decided item into weave work.
   Only shaped apps have an unattended path (`shape auto`).
4. **Local defects leave the host but do not become local work.** Captured
   defects are sent to the hub only when a weave session delivers, and come
   back as todos only when `shape-feed --source hub-feedback` is run.
5. **Two triage paths disagree.** `bashy triage` files with `todo add`,
   skipping `issue.File`: no signature dedupe, no routing, no reply to the
   reporter.
6. **No telemetry or crash intake.** OTel anomalies and panics never reach
   the queue (`otelquery` is query-only; the top-level `recover` re-panics).
7. **The loop is not measured.** Nothing reports how often a person was
   asked, how often an answer was a repeat, or time from report to fix.

## Current practice (research, 2026-12-09)

- Restore service first, find the cause after: SRE incident practice
  separates mitigation (stop user impact: roll back, disable a flag) from
  resolution (fix the cause), and treats rollback-first as the default
  ([Google SRE workbook, incident response](https://sre.google/workbook/incident-response/);
  [Rootly lifecycle guide](https://rootly.com/incident-response/lifecycle-process)).
- Decision records as precedent: look up past decisions before acting and
  write each new one back, with its sources and confidence
  ([context-graph agent architecture](https://dmccreary.github.io/context-graph/chapters/16-ai-agent-architecture/);
  [Neo4j: ground decisions in precedent](https://neo4j.com/?p=435777)).
- Escalate by risk tier, not one global threshold; measure how often people
  override agents ([Curve Labs review, vendor opinion](https://www.curvelabs.org/research-backed-self-improvement-for-autonomous-ai-agents/2026-03-15-0201/confidence-calibrated-self-improvement-loops-for-autonomous-agents-a-research-review)).
- Self-improving loops grow over-confident as their own successes pile up,
  so keep the human gate on what to try next for high-stakes work
  ([arXiv 2607.27687](https://arxiv.org/pdf/2607.27687), title and abstract
  only). No authoritative standard was found; vendor pages are opinion.

## Plan: smallest links first

Each story reuses what exists; none adds a new verb unless review shows a
need. Ordered by value for cost.

| # | Story | Size | Closes |
|---|---|---|---|
| L1 | A recurring signature on a closed todo reopens it, marks "recurred after fix", raises priority one step and routes it again | small (yoke `issue`, bashy route) | 1 |
| L2 | Precedent before escalation: `bashy ask`/`approve` and triage look up decision records and kb rules first (wire `ask-route`'s lookup into Go `ask`), apply a matching decision with its citation, and refuse a question for a person that fails the shape check | medium | 2 |
| L3 | Every decision, a person's or an agent's, is written back as a rule candidate; repeated identical decisions are promoted automatically, a single one waits for review | small | 2 |
| L4 | One triage path: `bashy triage` files through `issue.File` | small | 5 |
| L5 | Local intake: captured defects are also filed locally by signature (already deduped), not only drained to the hub | small | 4 |
| L6 | Triage consumer outside apps: a triaged item within the host's autonomy level is queued for weave (`weave add --from-todo`); above it, the item escalates with an A/B/C card | medium | 3 |
| L7 | Workaround first: a runtime item that blocks a user is answered first with the cheapest mitigation (retry hint, fallback, flag off), and the proper fix is filed as a linked todo | medium | loop policy |
| L8 | Loop measures: per week, items in, decided by precedent, decided by agents, asked a person, repeats asked, time from report to fix | small | 7 |
| L9 | Telemetry and crash intake: a top-level panic and an OTel anomaly file through `issue.File` | medium | 6 |

L1, L4, L5 and L8 are independent small fixes. L2 and L3 are the
precedent core. L6 and L7 change who acts unattended, so they come after
L2 and L8, when there is evidence the decisions are good.

## Acceptance (sandbox e2e, fake agents and a fake owner)

- A fixed bug that recurs reopens its todo and reaches the triage seat.
- A question answered once (by a person or an agent) is answered from the
  record the second time, with the citation, and never reaches the person.
- A question for a person without options, a recommendation, a default, or
  in jargon is refused at the gate with the reason.
- A blocked user's runtime error produces a mitigation answer within the
  same request and a linked fix todo.
- The weekly measure shows each count above.

## Non-goals

- No new hosted service; the loop runs on the outpost with bashy tools.
- No change to who may approve money, credentials, deletion, access,
  deploys or security: those stay with people.
- No sweep of existing errors or tools (mass-change rule).
