---
id: cd493d66e683
kind: feature
title: 'D8: bashy autopilot run|status|stop - goal, done-check, budget, safe stop and resume brief'
seq: 3374
status: done
priority: p2
labels:
    - bashy
    - autopilot
created: 2026-11-30T17:40:56.182453Z
assignee: codex-gpt6-astra
sprint: 762
sprint_id: a440cdaf-aa82-59dc-900c-6d9f27a5821c
sprint_title: 'Agent self-decision-making and autonomy: agents decide what they can, work inside owner-set limits, and bring people only what is theirs'
closed: 2026-12-01T02:16:55.736374Z
closed_by: claude-opus5.5
---

After D6. bashy autopilot run takes a goal or a command, a level, an envelope and a done-check, and runs the worker in small steps until the done-check passes, judged by a command or by a different agent, never by the worker itself. Safe stop on leaving the envelope, spending the budget, repeated done-check failure or a stop request: no new side effects, work left on its own branch or workspace (never merged, pushed or deployed), a resume brief written, claims released, one plain-words item raised in the approval queue. stop is graceful first, forced only if ignored. status reports, from D2 records, questions sent to people, interventions, overrides and safe stops. Queues go to the existing bashy weave autopilot, which reads the same level; do not build a second queue runner. Acceptance (fake worker, finishes in minutes): done-check passes and the run ends clean; budget spent, envelope left, done-check never passing and stop request each end in the safe stop with a resume brief; a resumed run continues from the brief. Spec: docs/sprint-762-agent-self-decision-making.md, section "Autonomy and autopilot" (Sprint 762, backlog: owner review before start). Rules: bashy is all you need; reuse the shipped mechanisms, no second effect list and no policy engine; an agent never raises its own level; every guard keeps an explicit, logged override; no change to Bash or POSIX behaviour when no level is set; start every story on current heads (CLAUDE.md); root cause before any fix; inspect the current code and record "Code inspected" here before changing anything. Commit trailers Sprint: #762, Story: #<seq>, Story-ID: <id>, Agent: <your agent name>. Public repo: no host names, addresses, home paths, personal names, account ids or credentials.

MVP, 2026-11-30 (owner: descope). run and stop only. The done-check is a command. The safe stop and its resume brief stay, with all four causes (envelope left, budget spent, done-check never passing, stop request). Not in MVP: status, a different agent as the judge, continuing a run from its brief, and handing queues to bashy weave autopilot. Acceptance: the done-check passes and the run ends clean; each of the four causes ends in the safe stop with a resume brief.

D5 corrections, 2026-12-01 (docs/autonomy-design.md, section 10; for the conductor to confirm). (1) In the MVP a step that yields (exit 6) is the cause 'envelope left': the run ends in the safe stop and the one item raised names the pending operation. (2) 'Done-check never passing' is a maximum step count reached with the check still failing; the runner runs the check after each step under the same envelope. (3) The MVP budget is wall time and step count; tokens and dollars only where the worker reports them, after yoke/pkg/llmbudget is inspected. (4) A run sets one stable session id for all its steps, so a decision made in the queue matches the operation when it is run again. The safe-stop item uses the approval queue with a new source value, autopilot.

Conductor brief, wave 3, 2026-12-01 (plan: docs/sprint-762-master-execution-plan.md). Read docs/autonomy-design.md sections 4.3 and 10 first and apply the four corrections exactly. Build on D6 (merged: bashy internal/agentos/autopilot.go, autopilot_command.go; `bashy autopilot level LEVEL [envelope] -- COMMAND`) and D2 (yoke/pkg/decision; write `stop` rows: choice done|envelope|budget|done-check|requested|forced). Deliver `bashy autopilot run --level L [--cap ATOMS] [--tree DIR] --until 'CHECK CMD' [--max-steps N] [--time DUR] -- STEP CMD` and `bashy autopilot stop RUN`: each step runs the step command under D6's level and envelope; the runner (never the worker) runs the done-check after each step, under the same envelope; the run ends clean when it passes. Safe stop on the four causes (a step yield = envelope left; budget = --time or --max-steps; done-check never passing = max steps with the check still failing; stop request): start no new side effects, leave the work where it is (never merge, push or deploy), write a resume brief (markdown, under the bashy home autopilot/<run>/brief.md, naming the cause, the last step, the pending approval if any and the resume command), release claims the run took, raise one plain-words item with ask.Raise source `autopilot`. stop is graceful first (context cancel), forced only if ignored (process group). One stable session id for all steps of a run. Not in MVP: status, a different agent as judge, resuming from the brief, weave autopilot handoff. Go in bashy's agentic layer is allowed (owner exception for the dial); no sh engine edits. PUSH producers yourself (bashy to origin main; yoke first if touched), then stage the umbrella gitlinks in your workspace; do not push the umbrella. Acceptance: fake-step tests that finish in minutes: done-check passes and the run ends clean; each of the four causes ends in a safe stop with a brief and one stop row. Commit trailers Sprint: #762, Story: #3374, Story-ID: cd493d66e683, Agent: <the assignee name>.

## Delivery evidence — D8 MVP

Code inspected before changes: D6 `autopilot.go` and `autopilot_command.go`,
D2 `yoke/pkg/decision`, `ask.Raise` and session approvals, the attached claim
store, handoff persistence, and `llmbudget` reported-usage adapters. The gap
was the bounded run lifecycle; no new effect vocabulary, queue runner, policy
engine or interpreter change was needed.

Bashy delivery: `e8d9ce24`, rebased without conflicts onto origin `e9f674a8`.
Implements `run` and `stop`, command checks through D6, stable session IDs,
time and step limits, safe-stop briefs, one autopilot approval item, D2 stop
rows, own-claim release and graceful/process-group cancellation. Nested runs
are explicitly refused and logged rather than receiving an independent budget.
The runner leaves work in the supplied tree; use an isolated branch/workspace.
Automatic resume, status, agent judging and weave handoff remain out of scope.

Final gate, against the committed source and published pins:

```sh
GOWORK=off CGO_ENABLED=0 go test -ldflags='-w -s' ./internal/agentos \
  -run '^(TestAutopilot|TestGuardDecisionRecord)' -count=1
```

PASS, 6.282 seconds. Fake workers cover completion, step and check yields,
wall budget, a failing check at the step limit, stop requests, stable session
IDs, one stop row, safe-stop approval links, briefs, claim release, invalid
inputs, malformed checks and graceful/forced cancellation. Existing D6 and
D2 guard tests also pass.

The broader normal-CGO `Autopilot|Level|Decision` selection passed the D8,
D6 and guard tests individually, but failed overall at the unrelated
`TestACPProcessLevelInitializeSessionPrompt`: its isolated adapter warm-up
ran out of disk space compiling dependencies. Earlier default test links also
failed for insufficient disk. Root cause: environment capacity, not a code or
test change. No shared caches or other agents' scratch were removed, and no
failure was skipped or reported as a pass. The standalone focused gate above
is the final acceptance evidence; the ACP environment failure remains open.

Both producer and umbrella changes are committed locally for conductor pickup,
following the final worker contract. No push, merge, deployment or shared
binary installation was performed. The conductor retains the integrated
installation and broader release gate.
