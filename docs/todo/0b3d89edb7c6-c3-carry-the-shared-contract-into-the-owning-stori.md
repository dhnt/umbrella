---
id: 0b3d89edb7c6
kind: task
title: C3 Carry the shared contract into the owning stories
seq: 3381
status: done
priority: p1
labels:
    - agentic-constructs
created: 2026-11-30T20:16:58.947875Z
assignee: claude-fable5.2
sprint: 764
sprint_id: 6a566c3d-f839-54d5-bea5-a57433ceb615
sprint_title: 'Agentic constructs: the design (contract, catalogue, measurement)'
closed: 2026-11-30T23:54:14.459293Z
closed_by: claude-fable5.2
---

## Outcome
The sprints that own the pieces build to one contract. Proposed amendments, approved by the owner, are recorded on the owning stories; this story writes no new implementation story.

## Amendments to propose
- Sprint 760 N3 (2675261f5add): the decision returns a typed result (choice to enum, yes/no to boolean, score to ordered level); exit 0, 1 and 6; one unsure rule shared with Sprint 762 D1 in place of a per-decision-point fallback; scripts, not only bashy's own decision points, can use it.
- Sprint 760 N5 (37a7e97b0ffd) and N7 (edf5c5eb477e): the decision span carries the version of the model or rule that decided; a run is replayable from its recorded decisions; promotion and rollback cover skill variants as well as models.
- Sprint 760 N6 (74e500777fa5): the skill resolution order (the outpost's own variant, the shared skill, a generated one).
- Sprint 762 D5 (d0c3bb084f5b): the design story is the home of the shared contract; a decision chooses inside the envelope and never widens it.
- nanopipe Sprint 761 K2: a converted skill declares a typed signature (typed inputs, typed result, @require, @ensure, @guard); what the check is for a prose-only skill with no parity oracle; K2 follows Sprint 763 S1 and S2, or is limited to conversions with no typed constructs.

## Acceptance
- Each amendment is shown to the owner as the story text before and after, and applied only where approved.
- nanopipe stories are changed by that sprint's conductor, not from here; this story hands them the approved text.
- Sequencing recorded on the cards: nanopipe 759 D3 before 760 N3; 763 S1 and S2 before 761 K2.

Depends on C1.

Spec: docs/agentic-constructs.md. Design only: no parser, evaluator or runtime change, no new verb, no committed start-site row.
Inspected at filing (2026-11-30): the Bash# docs and delta grammar, the Go delta table, the cards, stories and plans of Sprints 760, 762, 763 and nanopipe 759, 761, plus mixed-mode probes on bashy dev 345f01d. The evaluator source in sh/interp and the guard, confirm, approval and autopilot code were NOT read; inspect the current code for each construct before writing its row or ruling.
Public repo: hosts by role, nothing from the hosted control plane.
