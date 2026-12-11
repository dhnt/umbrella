---
id: 48af4f0d5ddb
kind: task
title: 'Hosted release train with rc.49 (Sprints 813, 820, 822): contents and live checklist'
seq: 3931
status: done
priority: p0
labels:
    - release
created: 2026-12-10T04:36:52.705876Z
assignee: claude-opus5.5-s832
sprint: 832
sprint_id: 4225137f-3c67-57cd-a679-1699688b4076
sprint_title: Fix all known bugs and cut bashy/outpost rc.50 + cloudbox train (no features)
closed: 2026-12-10T23:15:24.899792Z
closed_by: claude-opus5.5-s832
---

One hosted train after rc.49 is promoted: freeze cloudbox dev, run the pre-release gate once on the frozen commit, get the owner's go, deploy once, then run the live checklist. The freeze commit must include the hosted pair-once content-write fix.

Live checklist rows:
1. Sprint 822 (from claude-opus5.5-s822): after the deploy, today push from a pair-once outpost reaches the hub. Fix: a cloudbox dev candidate lets the content write route accept the host scope, so PUT /api/v1/content/today works with a pair-once token. It is already verified on the gate host. Check on the dev box: bashy today push prints 'pushed', and the today app's last_pushed_digest file exists. The 822 session has retired (2026-12-10); the train's live checklist runner does this check.

Out of scope for this train: member ls and desktop journey next return 403 insufficient_scope with a pair-once token. The 822 session is filing that as a separate todo.
