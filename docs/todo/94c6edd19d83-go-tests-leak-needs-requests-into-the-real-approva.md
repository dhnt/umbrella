---
id: 94c6edd19d83
kind: bug
title: Go tests leak needs requests into the real approval queue (apps TestGoFence, shape-feed admin test)
seq: 3984
status: todo
priority: p1
labels:
    - tests
    - isolation
    - approve
created: 2026-12-10T16:14:14.71464Z
---

Found at cleanup 2026-12-10: the owner's 'bashy approve list' held requests created by test binaries: 7760f153 (2026-12-03, apps.test, cwd .../T/TestGoFence.../001, 'Allow apps add Alpine'), 5e6601c1 and 5a0548db (2026-12-08, shape-feed test TestShapeFeedAdminApplyAndReread, 'todo add crashed', 'kb search crashed'). They show to the owner as Needs-you. Withdrawn with 'bashy approve forget'. Root cause to find: these tests do not isolate HOME/BASHY_HOME (or the approval store path) from the real user. Fix: isolate the store in each test; add a guard test that fails when a test writes to the real store.
