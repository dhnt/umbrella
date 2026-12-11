---
id: 7706342cbf66
kind: test
title: TestServiceMonitorReapsOrphansAsSubreaper fails in the full internal/agentos run (another test's orphan satisfies its reaped count)
seq: 4049
status: done
priority: p1
labels:
    - release
created: 2026-12-11T04:05:47.231769Z
assignee: claude-opus5.5-s832
sprint: 832
sprint_id: 4225137f-3c67-57cd-a679-1699688b4076
sprint_title: Fix all known bugs and cut bashy/outpost rc.50 + cloudbox train (no features)
closed: 2026-12-11T05:01:02.005791Z
closed_by: claude-opus5.5-s832
---

Found by the rc.51 official-image dag test (bashy 23c5253b, 2026-12-10) and the pin-bump unit run: '--- FAIL: TestServiceMonitorReapsOrphansAsSubreaper: grandchild N still exists after reaping (kill 0 = <nil>)'; passes alone at bbb5fdd8 and 38f423ec. Root cause (test defect): the test sets PR_SET_CHILD_SUBREAPER on the whole test process and waited only for r.orphansReaped() >= 1; in a full package run an orphan left by another test is reaped first, the count moves, and the test checks its own grandchild before it is reaped. Fix: wait (same 20 s deadline) until the grandchild itself is gone (kill 0 = ESRCH), then assert.
