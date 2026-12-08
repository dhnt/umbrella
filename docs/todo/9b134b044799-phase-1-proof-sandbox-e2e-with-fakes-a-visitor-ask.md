---
id: 9b134b044799
kind: test
title: 'Phase 1 · Proof: sandbox e2e with fakes: a visitor asks Riverside Bikes for Saturday hours, it becomes a todo and a triage request, the admin agent delegates it to shaping, a verified candidate results and the todo closes with the reporter told; a client runtime error is filed p0 and shapes at once; repeats count; the off switch stops capture'
seq: 3803
status: todo
priority: p1
created: 2026-12-08T06:19:09.675491Z
sprint: 812
sprint_id: a19a788d-766f-5484-a02a-6c3d363a4f5a
sprint_title: 'Auto defect fixing and shaping from real use: dhnt''s own client and hub feed the field loop'
---

Plan: docs/sprint-812-master-execution-plan.md, Phase 1, Proof. Fake accounts only; no person in the loop. Reuse tests/field-loop-e2e and agent-bench visitor-aoc. Assert records and todos carry none of the fixture's email, path or host. field-loop-e2e and circle-chat-e2e stay green by name.
