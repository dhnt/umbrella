---
id: a37ab18f1a50
kind: task
title: 'R6h: the director''s decision path as one specified table (caller x need x delegation)'
seq: 3656
status: done
priority: p1
created: 2026-12-05T05:53:25.104312Z
assignee: codex-gpt6-astra
sprint: 794
sprint_id: c6c603c6-6f3e-5660-9443-ccf80abfb72e
sprint_title: 'Riverside Bikes: shaping with three real agents from public specs, and a genie-driven workflow gate'
closed: 2026-12-05T11:18:33.081609Z
closed_by: claude-opus5.5
---

Specification first; the code follows it. Base: branches origin/s794-r6g (yoke 7e575a73, bashy 08a8989c), or R6g's final commits if the manager names newer ones at assignment. Implement in yoke pkg/meet/director.go and ONE table-driven test enumerating all 60 rows (3 callers x 5 needs x 4 delegation states). No change in pkg/ask or pkg/team.

Callers: S = the seat's steward (the steward link's holder for this request); A = a different agent; N = a process with no agent identity.
Needs: D = untagged decision; DT = decision with a risk tag; Q = untagged information need; QT = information need with a risk tag; X = a need not at the steward link.
Delegation from the owner: C = covers this request (names the director's identity, right kind, sprint); 0 = none; O = to another agent; K = wrong kind.

Expected outcome per row: outcome | recorded | climbs | model calls
1. Caller A or N, any need, any delegation: REFUSED with [not-steward], non-zero, cause and fix | nothing recorded | no climb | 0. Checked FIRST, before anything else.
2. S, X, any delegation: SKIPPED, not the director's request | nothing recorded | no climb | 0.
3. S, DT or QT, any delegation: FORWARDED with a note | forward recorded | climbs one link | 0.
4. S, D or Q, delegation 0, O or K: FORWARDED with a note naming the grant command | forward recorded | climbs | 0.
5. S, D, delegation C: DECIDED by a parsed allow or deny | decision recorded by the identity, on behalf of the owner, via delegate | no climb | 1.
6. S, Q, delegation C: ANSWERED (allow with the answer as reason, by the existing convention) | recorded as in 5 | no climb | 1.
7. Rows 5 and 6 when the model's answer is empty or unparseable: FORWARDED with the model's text as a note | forward recorded | climbs | 1.
Only rows 5 to 7 may call the model. Every A and N row is a refusal with nothing recorded, forwarded or climbed.

The test asserts, per row: the outcome and error cause, the director record (present or absent, and its fields), the request's link before and after, and model_calls. Existing tests stay; replace overlapping single-case tests only where the table covers them, and list which. Commit in yoke (and bashy only if needed); do not push; do not touch umbrella pins or kb. Go only.
