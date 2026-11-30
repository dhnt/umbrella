---
id: fd5cc15a59d9
kind: spike
title: 'C4 Measurement plan: show a construct helps before it is admitted'
seq: 3382
status: done
priority: p2
labels:
    - agentic-constructs
created: 2026-11-30T20:16:59.242743Z
assignee: claude-fable5.2
sprint: 764
sprint_id: 6a566c3d-f839-54d5-bea5-a57433ceb615
sprint_title: 'Agentic constructs: the design (contract, catalogue, measurement)'
closed: 2026-11-30T23:57:24.927085Z
closed_by: claude-fable5.2
---

## Outcome
A short plan that says how each construct is measured, so admission rests on results and not on fit.

## Why
The published agent experiment (bashsharp/docs/claims.md, agent-bench) had plain Bash at 59/60 and the guard and fence arms at 13/60 and 12/60, traced to a configuration problem and not to the language. A construct can make agents worse until shown otherwise.

## Acceptance
- For each construct in the C2 catalogue: the task set, the arms compared (with and without the construct, same binary), the metric, and the bar for admission.
- The typed decision reuses the metrics of nanopipe Sprint 759 (accuracy, calibration, flips under option permutation, abstain rate) and adds what the language cares about: runs that change outcome between two executions of the same script.
- Reuses agent-bench and the existing runners; no new harness unless the plan shows a fact no existing one can establish.
- Venue and any spend are named for the owner's decision; nothing is run in this story.

Depends on C2.

Spec: docs/agentic-constructs.md. Design only: no parser, evaluator or runtime change, no new verb, no committed start-site row.
Inspected at filing (2026-11-30): the Bash# docs and delta grammar, the Go delta table, the cards, stories and plans of Sprints 760, 762, 763 and nanopipe 759, 761, plus mixed-mode probes on bashy dev 345f01d. The evaluator source in sh/interp and the guard, confirm, approval and autopilot code were NOT read; inspect the current code for each construct before writing its row or ruling.
Public repo: hosts by role, nothing from the hosted control plane.
