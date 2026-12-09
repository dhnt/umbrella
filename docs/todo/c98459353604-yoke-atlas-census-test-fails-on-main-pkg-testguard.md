---
id: c98459353604
kind: bug
title: 'yoke atlas census test fails on main: pkg/testguard has no census entry'
seq: 3913
status: todo
priority: p1
labels:
    - yoke
    - atlas
    - test
created: 2026-12-09T21:30:49.356382Z
---

yoke pkg/atlas TestCensusCoversEveryPackage fails on yoke main: pkg/testguard (added in cf38c6e3, 'tests: clean up meet and supervise temp homes') has no atlas census entry in pkg/atlas/packages.go. Pre-existing; found while running atlas tests for Sprint 822 S5. Fix: add a libPkg census row for testguard (test-only helper).
