---
id: 41970930b095
kind: feature
title: 'D6 Feedback queue and the autofix triage manager: one queue (origin feedback; bug or feature; reporter tier); runtime errors p0 and auto-started; user requests triaged by a designated scheduled manager seat into the autofix epic''s sprint or the backlog'
seq: 3804
status: todo
priority: p1
created: 2026-12-08T06:22:12.83945Z
sprint: 812
sprint_id: a19a788d-766f-5484-a02a-6c3d363a4f5a
sprint_title: 'Auto defect fixing and shaping from real use: dhnt''s own client and hub feed the field loop'
---

Plan: docs/sprint-812-master-execution-plan.md, story D6. Reuse the todo store, bashy schedule and the chain of command. Priority rule: runtime error p0 (starts at once, the manager is only told); reproducible bug p1; feature p2 unless the owner sets otherwise. The manager deduplicates, sets the priority, pulls the item into the epic's current sprint (todo edit --sprint) or parks it, and records each decision on the item. In tests an agent answers on the owner's behalf. The owner can override.
