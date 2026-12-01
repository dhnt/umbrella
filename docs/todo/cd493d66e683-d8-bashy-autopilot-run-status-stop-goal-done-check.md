---
id: cd493d66e683
kind: feature
title: 'D8: bashy autopilot run|status|stop - goal, done-check, budget, safe stop and resume brief'
seq: 3374
status: todo
priority: p2
labels:
    - bashy
    - autopilot
created: 2026-11-30T17:40:56.182453Z
sprint: 762
sprint_id: a440cdaf-aa82-59dc-900c-6d9f27a5821c
sprint_title: 'Agent self-decision-making and autonomy: agents decide what they can, work inside owner-set limits, and bring people only what is theirs'
---

After D6. bashy autopilot run takes a goal or a command, a level, an envelope and a done-check, and runs the worker in small steps until the done-check passes, judged by a command or by a different agent, never by the worker itself. Safe stop on leaving the envelope, spending the budget, repeated done-check failure or a stop request: no new side effects, work left on its own branch or workspace (never merged, pushed or deployed), a resume brief written, claims released, one plain-words item raised in the approval queue. stop is graceful first, forced only if ignored. status reports, from D2 records, questions sent to people, interventions, overrides and safe stops. Queues go to the existing bashy weave autopilot, which reads the same level; do not build a second queue runner. Acceptance (fake worker, finishes in minutes): done-check passes and the run ends clean; budget spent, envelope left, done-check never passing and stop request each end in the safe stop with a resume brief; a resumed run continues from the brief. Spec: docs/sprint-762-agent-self-decision-making.md, section "Autonomy and autopilot" (Sprint 762, backlog: owner review before start). Rules: bashy is all you need; reuse the shipped mechanisms, no second effect list and no policy engine; an agent never raises its own level; every guard keeps an explicit, logged override; no change to Bash or POSIX behaviour when no level is set; start every story on current heads (CLAUDE.md); root cause before any fix; inspect the current code and record "Code inspected" here before changing anything. Commit trailers Sprint: #762, Story: #<seq>, Story-ID: <id>, Agent: <your agent name>. Public repo: no host names, addresses, home paths, personal names, account ids or credentials.

MVP, 2026-11-30 (owner: descope). run and stop only. The done-check is a command. The safe stop and its resume brief stay, with all four causes (envelope left, budget spent, done-check never passing, stop request). Not in MVP: status, a different agent as the judge, continuing a run from its brief, and handing queues to bashy weave autopilot. Acceptance: the done-check passes and the run ends clean; each of the four causes ends in the safe stop with a resume brief.

D5 corrections, 2026-12-01 (docs/autonomy-design.md, section 10; for the conductor to confirm). (1) In the MVP a step that yields (exit 6) is the cause 'envelope left': the run ends in the safe stop and the one item raised names the pending operation. (2) 'Done-check never passing' is a maximum step count reached with the check still failing; the runner runs the check after each step under the same envelope. (3) The MVP budget is wall time and step count; tokens and dollars only where the worker reports them, after yoke/pkg/llmbudget is inspected. (4) A run sets one stable session id for all its steps, so a decision made in the queue matches the operation when it is run again. The safe-stop item uses the approval queue with a new source value, autopilot.
