---
id: 5f0279c455c0
kind: test
title: 'yoke atlas census fails on main: pkg/offer and pkg/sharedfiles have no census entry'
seq: 880
status: todo
priority: p2
labels:
    - yoke
created: 2026-11-28T22:14:52.124522Z
---

Pre-existing, measured 2026-11-28 on the Windows test host's Linux lane: go test -run TestCensusCoversEveryPackage ./pkg/atlas fails at yoke 04f13f6d (before Sprint 749) with 'pkg/offer has no atlas census entry' and 'pkg/sharedfiles has no atlas census entry' (pkg/atlas/packages_test.go:77). Both packages arrived with Sprint 739 (yoke 744d2263 and nearby). Fix: add each to pkg/atlas/packages.go with the right role (cmdPkg/libPkg/supPkg/unwired), as the test message says. Sprint 749 M0a added the pkg/core entry only.
