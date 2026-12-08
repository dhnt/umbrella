---
id: 2efcbf60f159
kind: feature
title: 'Phase 2 · D2 Transport and hub aggregation: the outbox drains to the user''s hub (POST /api/v1/feedback, GET /api/v1/admin/feedback for maintainers); fake hub first, hosted endpoint on the release train'
seq: 3800
status: done
priority: p2
created: 2026-12-08T06:19:08.666137Z
assignee: claude-opus5.5
sprint: 812
sprint_id: a19a788d-766f-5484-a02a-6c3d363a4f5a
sprint_title: 'Auto defect fixing and shaping from real use: dhnt''s own client and hub feed the field loop'
closed: 2026-12-08T09:47:46.481219Z
closed_by: claude-opus5.5
---

Plan: docs/sprint-812-master-execution-plan.md, story D2. Drain at an existing network moment (inbox, update or connect), never blocking, with a retry. The hub aggregates by signature: count, first and last seen, one sample. Build in yoke pkg/fleet/cloudboxfake first. The hosted change is merged to dev, verified on the gate host, and rides the train.
