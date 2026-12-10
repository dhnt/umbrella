---
id: a4b21a3a776f
kind: bug
title: 'L4: bashy triage files through issue.File (dedupe, routing, reply to the reporter)'
seq: 3953
status: done
priority: p2
labels:
    - feedback-loop
created: 2026-12-10T10:05:05.523459Z
assignee: claude-opus5.5-s825
sprint: 825
sprint_id: db8acbb8-acb0-53fe-9987-9e5bcd1f71c0
sprint_title: 'Feedback loop links: recurrence reopens, precedent before asking, one intake path, loop measures'
closed: 2026-12-10T10:52:48.412657Z
closed_by: claude-opus5.5-s825
---

Plan: docs/sprint-825-master-execution-plan.md (L4). Design: disconnect 5.

Problem: bashy examples/triage/triage.bsh files each item with `bashy todo add --no-sprint --origin triage`, so it skips issue.File: no signature dedupe across sources, no routing, and the reporter is never answered when the item closes (issue_reply only handles feedback:* origins).

Change: file through the existing path, `bashy feedback request --kind KIND --signature SOURCE_URL ...` (yoke pkg/feedback cmd.go, which calls issue.File), keeping the classification, priority and epic label triage already computes. Keep the Source line in the body.

Acceptance:
- the triage skill's own tests updated; the same GitHub issue triaged twice files one todo with count 2;
- a triaged item raises a triage request (routing);
- items that triage refuses today are still refused.
