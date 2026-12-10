---
id: 93bbbb52f6c0
kind: feature
title: 'L5: defects captured on this host are filed locally, not only sent to the hub'
seq: 3954
status: done
priority: p2
labels:
    - feedback-loop
created: 2026-12-10T10:05:06.255498Z
assignee: claude-opus5.5-s825
sprint: 825
sprint_id: db8acbb8-acb0-53fe-9987-9e5bcd1f71c0
sprint_title: 'Feedback loop links: recurrence reopens, precedent before asking, one intake path, loop measures'
closed: 2026-12-10T11:01:44.338496Z
closed_by: claude-opus5.5-s825
---

Plan: docs/sprint-825-master-execution-plan.md (L5). Design: disconnect 4.

Problem: yoke pkg/feedback Capture writes failed commands and unknown flags to a local outbox; DrainInBackground sends it to the hub and is called only from weave session delivery (pkg/weave/session_deliver.go). The host's own backlog sees these only if someone runs `shape-feed --source hub-feedback`.

Change: when the outbox is drained (and at least once a day when no weave session runs), also file each record locally through issue.File, keyed by its signature (already deduplicated), into the reporter's store as `feedback request` does. Respect `bashy feedback off`. Move the drain onto a path that runs without weave (the one-minute today push job or the next `bashy inbox`), whichever is already scheduled; no new timer.

Acceptance:
- a captured unknown-flag failure appears as a local todo with origin feedback and count 1; the same failure again raises the count;
- `feedback off` files nothing;
- the hub drain still happens (existing tests green).
