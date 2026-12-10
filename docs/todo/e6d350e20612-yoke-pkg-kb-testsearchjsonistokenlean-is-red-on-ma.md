---
id: e6d350e20612
kind: bug
title: 'yoke pkg/kb TestSearchJSONIsTokenLean is red on main: --json --full is 4500 B for a 2000 B body'
seq: 3960
status: done
priority: p1
labels:
    - kb
    - test-red
created: 2026-12-10T10:39:23.834001Z
assignee: claude-opus5.5-s832
sprint: 832
sprint_id: 4225137f-3c67-57cd-a679-1699688b4076
sprint_title: Fix all known bugs and cut bashy/outpost rc.50 + cloudbox train (no features)
closed: 2026-12-10T19:00:40.541049Z
closed_by: claude-opus5.5-s832
---

Seen 2026-12-10 while reviewing Sprint 825 L2 (not caused by it): on yoke main b5f3656d (and with L2 merged on top), `GOWORK=off go test -run TestSearchJSONIsTokenLean ./pkg/kb` fails:

  kb_test.go:260: --json --full (4500 B) is not bounded below the raw body (2000 B)

The test writes one page into a t.TempDir() kb, so host data is not involved (not a venue problem). The test is not in test/known-failures.txt, so the CI ratchet should be red on it.

Not yet done (root-cause rule): find the last green commit for this test and bisect which change made `kb search --json --full` stop capping the body (or added fields that grew the payload); classify product vs test defect and fix where the cause lives.
