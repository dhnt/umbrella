---
id: 9b134b044799
kind: test
title: 'Phase 1 · Proof: sandbox e2e with fakes: a visitor asks Riverside Bikes for Saturday hours, it becomes a todo and a triage request, the admin agent delegates it to shaping, a verified candidate results and the todo closes with the reporter told; a client runtime error is filed p0 and shapes at once; repeats count; the off switch stops capture'
seq: 3803
status: done
priority: p1
created: 2026-12-08T06:19:09.675491Z
assignee: claude-opus5.5
sprint: 812
sprint_id: a19a788d-766f-5484-a02a-6c3d363a4f5a
sprint_title: 'Auto defect fixing and shaping from real use: dhnt''s own client and hub feed the field loop'
closed: 2026-12-08T13:23:42.694144Z
closed_by: claude-opus5.5
---

Plan: docs/sprint-812-master-execution-plan.md, Phase 1, Proof. Fake accounts only; no person in the loop. Reuse tests/field-loop-e2e and agent-bench visitor-aoc. Assert records and todos carry none of the fixture's email, path or host. field-loop-e2e and circle-chat-e2e stay green by name.

## Re-scoped 2026-12-07 (owner: cover the Riverside Bikes demo video)

The proof extends bashy tests/starter-gate-e2e recipe-visitor-aoc, the demo's four-person Saturday story (visitor, admin, contractor, owner), instead of field-loop-e2e. It asserts the todo filed from the visitor's site_request, the triage request reaching the admin's seat, the delegation to the contractor, the policy-checked approval (Saturday hours allowed by rule), the reply to the visitor, and the time from question to bookable recorded on the todo. Negatives: questions-off still refuses, and a 20 percent price request goes to the owner. Fake accounts only.

## Generality, 2026-12-07 (owner)

The demo is one use case. The same proof also runs on form, the Sprint 730 field-loop app, with its own fixture rules: a visitor bug, triage, a fix, approval and the reply. No app-specific code is allowed in bashy or yoke; rules and examples are fixture data.
