---
id: e6d350e20612
kind: bug
title: 'yoke pkg/kb TestSearchJSONIsTokenLean is red on main: --json --full is 4500 B for a 2000 B body'
seq: 3960
status: todo
priority: p1
labels:
    - kb
    - test-red
created: 2026-12-10T10:39:23.834001Z
sprint: 826
sprint_id: a4189ffc-28ba-549a-bfb2-29623b8ee500
sprint_title: 'Red mains and dev box disk: yoke crossvet, kb token-lean test, stale go-build temp'
---

Seen 2026-12-10 while reviewing Sprint 825 L2 (not caused by it): on yoke main b5f3656d (and with L2 merged on top), `GOWORK=off go test -run TestSearchJSONIsTokenLean ./pkg/kb` fails:

  kb_test.go:260: --json --full (4500 B) is not bounded below the raw body (2000 B)

The test writes one page into a t.TempDir() kb, so host data is not involved (not a venue problem). The test is not in test/known-failures.txt, so the CI ratchet should be red on it.

Not yet done (root-cause rule): find the last green commit for this test and bisect which change made `kb search --json --full` stop capping the body (or added fields that grew the payload); classify product vs test defect and fix where the cause lives.
