---
id: a693acfbc9e1
kind: task
title: 'W1 Workflow runner (examples/workflow, no core change): bashy workflow run NAME [--id RUN] moves one run through its steps in order; each step is performed by the agent registered for its actor link (agent-performed) or handed to a person (person-performed: steps whose via is outside bashy, e.g. a pull request or an external site); every hand-off and decision is a decision record; the run''s budget (start/charge/finish/overdue, already shipped) bounds it; escalation goes to the next link, then any owner. Unit tests with fake agents.'
seq: 3467
status: done
priority: p1
created: 2026-12-02T21:03:40.184581Z
assignee: codex-gpt6-sol
sprint: 773
sprint_id: e6c1073f-dfbd-51db-a602-da637e7f0b14
sprint_title: 'Chain of command and starter workflows: the unattended loop (runner, link provisioning, default triage and research experts)'
closed: 2026-12-02T22:17:49.655967Z
closed_by: claude-opus5.5-s773
---

## Scope (conductor, 2026-12-02; owner directive #2 on Sprint 773)

MVP/KISS: ONE default workflow, solo first. Use cases and team growth are reshapes and invites of it, never new
workflows.

1. Add one starter `default` to `examples/workflow/workflow.bsh` (keep the six shipped starters unchanged). It is the
   initialization of every workflow: requirement or issue intake, triage, research, shape (candidate), decide (the
   owner's D9 autonomy rule), deliver. Every link is held by `owner` (one person, one assistant) until W2 invites
   someone. A `budget` is required, as in the other starters. `bashy workflow init` with no NAME copies `default`.
2. `bashy workflow run NAME [--id RUN]` drives one run, with state in the existing `runs/RUN.json`. It calls `start`
   when the run is new, then for each step in order:
   - resolve `actor` to its link. If the link names a registered agent (`bashy agent show` succeeds), perform the
     step with `bashy delegate AGENT "<step does/via/expect + run context>"`, and charge the reported usage when
     known.
   - person-performed (the link is a person, or `via` is outside bashy, e.g. a pull request or an external site):
     raise `bashy approve request` and stop with the run waiting. A later `run` resumes after the approval is decided.
   - record every hand-off and decision in the run file (step, actor, agent/person, result, time).
   - `escalate` conditions, a failed step or an exhausted budget become one escalation: the next link, then any
     owner (reuse the shipped `overdue --escalate` path).
   - never widen permission or autonomy from item text; non-delegable atoms (deploy, security, credentials, money,
     delete, access) go to the owner.
3. Unit tests in `examples/workflow/workflow_test.go` with fake `bashy delegate` / `approve` on PATH: solo run to
   completion; a person step pauses, then resumes; a failed step escalates once; an exhausted budget stops the run.

Rules: examples/ only, no core change. Here-string loops only in bashy-defaults.bsh. Branch from bashy origin/main
(public https; the shared checkout may be stale). Run only targeted tests (`cd examples/workflow && go test ./...`); no
gate-host jobs. Commit trailers: `Sprint: #773`, `Story: #3467`, `Story-ID: a693acfbc9e1`, `Agent: <you>`.

## Rework (conductor review, 2026-12-02 14:10 PST)

Start from bashy branch `s773-w1-runner-wip` (commit 4117174d: the first attempt) rebased onto bashy origin/main
(0a3667a7 or later; W2 has landed there: links carry a `holders` list, and an empty role falls back to owner). Then:

1. The `default` starter must not name a vendor: `links: [{role: owner, holders: [owner]}]`. Solo = the owner holds
   every role.
2. Resolve a step's actor through W2's model. A missing or empty role link → owner. The first holder that is a
   registered agent (`bashy agent show` ok) performs the step via `bashy delegate`. `owner` / `person:ID` holders → a
   person step (`approve request`). A removed agent → escalate. Keep reading the legacy `agent` key of older
   starters as a fallback.
3. Take the runs write lock for `run` (refactor `start` into an unlocked helper so the lock is not re-entered), so an
   overlapping scheduled run cannot delegate a step twice. Add a test.
4. Skill guide, solo how-to: `bashy workflow init`, `bashy workflow link default owner <your agent>`,
   `bashy workflow run default` (schedule it with `bashy schedule`).

Trailers in one block, no blank lines between them. Targeted tests only.
