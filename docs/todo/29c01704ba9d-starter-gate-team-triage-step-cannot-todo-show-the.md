---
id: 29c01704ba9d
kind: bug
title: starter-gate team-triage step cannot 'todo show' the item it just filed (fb-25a8b77cda38)
seq: 3982
status: done
priority: p1
labels:
    - s7
    - starter-gate
created: 2026-12-10T15:59:41.57535Z
assignee: claude-opus5.5-s832
sprint: 832
sprint_id: 4225137f-3c67-57cd-a679-1699688b4076
sprint_title: Fix all known bugs and cut bashy/outpost rc.50 + cloudbox train (no features)
closed: 2026-12-10T19:01:22.951641Z
closed_by: claude-opus5.5-s832
---

rc.49 S7 starter-gate (gate host, /srv/s813-s7c9/startergate.log ~line 1140): visitor_test.go:348 team-triage run: exit status 1; 'team-triage: todo show fb-25a8b77cda38 failed. Check its diagnostic and retry this step.' Not root-caused. Possibly related to c59ddf1f (bashy todo ignores BASHY_HOME for the host store), unconfirmed. Root cause first (venue vs product), then fix.

## Evidence found (2026-12-10, Sprint 832 conductor)

The step's real diagnostic, from the rc.49 S7 log on the gate host (startergate.log line 1127): `bashy todo: adapter yoke/todo/todo.bsh not found`, then `team-triage: todo show fb-25a8b77cda38 failed`. The hypothesis that c59ddf1f (todo host store ignores BASHY_HOME) causes it was refuted by yoke run #80 (TestAppShowFeedbackItemUnderBashyHome passes before and after); c59ddf1f is fixed separately in that run. Next: why bashy, in the starter-gate's isolated HOME/BASHY_HOME, cannot resolve the embedded `yoke/todo/todo.bsh` adapter (adapter cache extraction under the isolated home, or an adapter path the embedded mirror does not carry).
