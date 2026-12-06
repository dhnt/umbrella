---
id: d000d333a402
kind: bug
title: 'Meet fixes: a long turn''s full text is kept and recoverable; a relative context path is resolved at open'
seq: 3729
status: done
priority: p1
labels:
    - meet
    - chat
created: 2026-12-05T21:19:10.752107Z
assignee: muse-wonder
sprint: 795
sprint_id: 5e960a5b-3a65-51be-be6f-12329464a109
sprint_title: Shape button to the director, shown on Riverside Bikes
closed: 2026-12-06T02:11:38.384657Z
closed_by: claude-opus5.5
---

Seen 2026-12-05 on bashy 60dfe6a, Sprint 795 Riverside Bikes run, room 49: muse-spark1.3's dispatched turn (25 s) produced 33 lines / 23 KiB; the transcript and the turn file both hold only "[bashy: 33 lines / 23 KiB elided · sha256:4418… · full: bashy out 441888d1 · keep: --view=canonical]", and `bashy out 441888d1` answers "reduce: no spilled output for 441888d1". Cause (to confirm in yoke pkg/meet runTurn): the agent launch's output reduction applies to meet turns, and the spill is not kept. Effect: the room loses a seat's words; nobody can read what the seat said. Expected: a meet turn records the agent's full reply (the transcript is the record), or the elision points at a spill that exists. Reproduction: dispatch a turn to an agent whose reply exceeds the reader budget (40960 bytes default, or many lines).

## Triage, 2026-12-05 night (owner's go on the revised plan)

Story 8 of the revised plan. Absorbs 08fe9140 (meet open stores a relative --context path unresolved).
