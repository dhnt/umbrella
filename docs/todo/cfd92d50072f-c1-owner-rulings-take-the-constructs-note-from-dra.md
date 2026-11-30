---
id: cfd92d50072f
kind: requirement
title: 'C1 Owner rulings: take the constructs note from draft to v1'
seq: 3379
status: done
priority: p0
labels:
    - agentic-constructs
created: 2026-11-30T20:16:58.36162Z
assignee: claude-fable5.2
sprint: 764
sprint_id: 6a566c3d-f839-54d5-bea5-a57433ceb615
sprint_title: 'Agentic constructs: the design (contract, catalogue, measurement)'
closed: 2026-11-30T21:28:25.077173Z
closed_by: claude-fable5.2
---

## Outcome
docs/agentic-constructs.md is v1: every open question has an owner ruling recorded in the note, with the date.

## Questions to rule on
1. The README claim that the interpreter never calls a model: reword it, or keep it true by lowering every construct to a model route.
2. Where the confidence threshold lives: on the construct, in the envelope, or global.
3. What run and stop mean for a program of live constructs that does not terminate.
4. Who arbitrates when two goals disagree and no construct encloses both.
5. Section 9, the constructs as the core: where the line sits between the fixed base (the Bash 5.3 engine, the POSIX utilities, whatever the generator itself runs on) and the commands written on the fly.
6. The unit of agency: confirm nested agency (construct, program, organisation) as the model.
7. The shared contract in section 5, rule by rule: accept, change or drop.

## Acceptance
- Each question has a ruling or an explicit "not decided, because" with what would decide it.
- The note's status line says v1 and names the rulings; the draft marker is gone.
- No ruling is inferred: each is the owner's own answer, asked in plain words.

Spec: docs/agentic-constructs.md. Design only: no parser, evaluator or runtime change, no new verb, no committed start-site row.
Inspected at filing (2026-11-30): the Bash# docs and delta grammar, the Go delta table, the cards, stories and plans of Sprints 760, 762, 763 and nanopipe 759, 761, plus mixed-mode probes on bashy dev 345f01d. The evaluator source in sh/interp and the guard, confirm, approval and autopilot code were NOT read; inspect the current code for each construct before writing its row or ruling.
Public repo: hosts by role, nothing from the hosted control plane.
