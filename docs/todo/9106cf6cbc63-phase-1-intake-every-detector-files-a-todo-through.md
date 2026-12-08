---
id: 9106cf6cbc63
kind: feature
title: 'Phase 1 · Intake: every detector files a todo through one helper (pkg/issue.File: origin, reporter tier, signature-derived id, count on repeat, fenced text); sources: site_request bug/feature (visitors), shape_wish and Genie, bashy feedback request'
seq: 3805
status: done
priority: p1
created: 2026-12-08T06:22:13.180105Z
assignee: claude-opus5.5
sprint: 812
sprint_id: a19a788d-766f-5484-a02a-6c3d363a4f5a
sprint_title: 'Auto defect fixing and shaping from real use: dhnt''s own client and hub feed the field loop'
closed: 2026-12-08T13:23:37.113433Z
closed_by: claude-opus5.5
---

Plan: docs/sprint-812-master-execution-plan.md, Phase 1, Intake. The todo store is the queue; no new queue. yoke: pkg/issue File(Issue{Source, Kind bug|feature|runtime, Reporter, Tier visitor|member|owner, Signature or text, Ref}) writes or updates one todo in the owner's store (todo add --origin/--reporter/--id from Sprint 730 F2): the id is derived from the signature or the normalized text, a repeat bumps a count line, and the text is fenced with the shape fence helper. 'bashy feedback request TEXT [--kind bug|feature]' files one. bashy: site_request gains kind (question|bug|feature); bug and feature also call issue.File (opt-in and rate limit unchanged; a question keeps today's admin message). shape_wish and Genie out-of-scope wishes keep their path and also file the same todo. Routing is the triage story's job; Intake only files and calls the routing hook.
