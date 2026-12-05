---
id: f63c54cd2374
kind: task
title: 'R6-review2: second independent read of the seat director (dispatch and answering judged separately)'
seq: 3661
status: done
priority: p1
created: 2026-12-05T06:58:17.449907Z
assignee: muse-conductor
sprint: 794
sprint_id: c6c603c6-6f3e-5660-9443-ccf80abfb72e
sprint_title: 'Riverside Bikes: shaping with three real agents from public specs, and a genie-driven workflow gate'
closed: 2026-12-05T07:16:22.605826Z
closed_by: claude-opus5.5
---

READ-ONLY review by the same reviewer as R6-review (346e391f). Do not change code; do not commit; do not push.

In the workspace: cd yoke; /usr/bin/git fetch origin s794-r6-final; /usr/bin/git checkout --detach FETCH_HEAD (commit 9354e7ae, on yoke main c5cf6343 which carries Sprint 791's single caller resolver and the agent-only link matching). Read pkg/meet/director.go in full, its tests (director_policy_test.go: the pass-entry and request tables with the answering column), and what it calls in pkg/ask (Decide, CanDecideNeed, ForwardNeed, ActiveDelegation), pkg/team (RequestDecider, chain matching) and pkg/principal (the caller resolver), and the steward seat lookup it uses.

The director now has two switches: dispatch (start the seat's harness, with a start cap and a harness time limit) and answering (decide or answer a harness's request with the model; off by default).

Answer, separately:
1. DISPATCH: with answering OFF, is there any path by which a caller who is not the seat's live steward (another agent, a process with no agent identity, a person-kind principal, or the steward's name while the seat is vacant or held by another) causes a director record, a cursor move, a harness start, a forward, a climb, or a model call?
2. ANSWERING: with answering ON, is there any path by which such a caller, or the live steward with no owner's delegation covering the request, causes a decision, an answer, a forward, a director record, a climb or a model call?
Revisit each path from your first read (pass entry; recorded-holder trust; person-kind principal; resolver precedence) and say whether it is closed, with file:line.

Result: first two lines exactly 'DISPATCH: SAFE' or 'DISPATCH: UNSAFE', then 'ANSWERING: SAFE' or 'ANSWERING: UNSAFE'. Then the per-path detail. Keep it in the run (private); do not post details on the board.

## Manager, 2026-12-05: reviewer binding

The first reviewer's binding (agy-gemini4-carbon) was refused as busy, so this
read runs on its clone agy-gemini4-carbon-s654 (same model and binding, fresh
conversation). The first read's four paths are listed above in this story's
question; check each.

## Manager, 2026-12-05 (01:00 PST): reviewer changed

Per the director, this read runs on Meta's agent (muse-spark1.3), a different
vendor from the codex authors and not Claude, instead of waiting for the
Gemini binding. The first read's findings are given to the reviewer privately.
