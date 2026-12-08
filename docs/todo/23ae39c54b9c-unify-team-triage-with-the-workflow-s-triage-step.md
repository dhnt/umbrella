---
id: 23ae39c54b9c
kind: refactor
title: 'Unify team-triage with the workflow''s triage step: one triage role (the chain''s triage seat is the workflow''s triage role holder), bashy triage gains a feedback source for filed issues, one epic (auto-issue-resolution)'
seq: 3825
status: done
priority: p2
created: 2026-12-08T07:36:52.916843Z
assignee: claude-opus5.5
sprint: 812
sprint_id: a19a788d-766f-5484-a02a-6c3d363a4f5a
sprint_title: 'Auto defect fixing and shaping from real use: dhnt''s own client and hub feed the field loop'
closed: 2026-12-08T09:37:39.817637Z
closed_by: claude-opus5.5
---

Found by the Sprint 812 manager on 2026-12-07 while merging team-triage. The default workflow already has bashy triage (examples/triage: gh or room queue → deduplicated, classified stories in the auto-issue-resolution epic; run by the workflow's triage role holder). Sprint 812 added team-triage (examples/team-triage: decides filed feedback items by the owner's rules from the chain's triage seat). Owner rule: fit the design into the workflow bashy already supports. Make them one: bashy triage --from feedback:APP runs team-triage's decisions; the triage role is the chain seat, linked so either name resolves to the same holder; one epic. Note: examples/triage declares has=python3; a rework to drop it is separate.
