---
id: a96682f815c8
kind: doc
title: 'C2 Construct catalogue: one table, one row per construct'
seq: 3380
status: done
priority: p1
labels:
    - agentic-constructs
created: 2026-11-30T20:16:58.655192Z
assignee: claude-fable5.2
sprint: 764
sprint_id: 6a566c3d-f839-54d5-bea5-a57433ceb615
sprint_title: 'Agentic constructs: the design (contract, catalogue, measurement)'
closed: 2026-11-30T21:53:33.35151Z
closed_by: claude-fable5.2
---

## Outcome
One source table for the agentic constructs, on the model of the Go delta table (bashsharp/godelta/go-delta.tsv, rendered as docs and as bashy explain go): a row per construct, rendered once for people and once for tools.

## Each row holds
- the software-age construct it replaces and what it says instead;
- its active behaviour: what starts it, when it is done, what it decides alone, what it keeps;
- a candidate start shape and its collision class, measured with the existing start-site tooling in bashsharp-tests (Class R: stock Bash rejects it; Class E: stock Bash accepts it and it needs an escape), never argued;
- what it lowers to among shipped mechanisms (guard, confirm, approval, autopilot, model routes);
- its envelope and its recorded outcome or safe stop;
- how it degrades with no model and the level at observe;
- status (shipped, planned in story X, not planned) and the owning story.

## Acceptance
- Rows for: goal, typed decision, work-until-done, context, skill, level and envelope, ask.
- Every row passes or fails each of the five admissibility tests on paper, with the reason; a failing row stays in the table marked as such.
- The zero-grammar form of the decision (if bashy decide; exit 0, 1 and 6) is recorded as the first candidate slice.
- Shapes are candidates only: nothing is added to the committed start-site table.

Depends on C1 for the contract rules it cites.

Spec: docs/agentic-constructs.md. Design only: no parser, evaluator or runtime change, no new verb, no committed start-site row.
Inspected at filing (2026-11-30): the Bash# docs and delta grammar, the Go delta table, the cards, stories and plans of Sprints 760, 762, 763 and nanopipe 759, 761, plus mixed-mode probes on bashy dev 345f01d. The evaluator source in sh/interp and the guard, confirm, approval and autopilot code were NOT read; inspect the current code for each construct before writing its row or ruling.
Public repo: hosts by role, nothing from the hosted control plane.
