---
id: c98459353604
kind: bug
title: 'yoke atlas census test fails on main: pkg/testguard has no census entry'
seq: 3913
status: done
priority: p1
labels:
    - yoke
    - atlas
    - test
created: 2026-12-09T21:30:49.356382Z
assignee: claude-opus5.5-s822
sprint: 822
sprint_id: c9b5c298-aab3-5908-9b31-96f5dabe548f
sprint_title: Vendor assistants reach outpost tools (TaaS) and today push
closed: 2026-12-10T05:10:39.644644Z
closed_by: claude-opus5.5-s822
---

yoke pkg/atlas TestCensusCoversEveryPackage fails on yoke main: pkg/testguard (added in cf38c6e3, 'tests: clean up meet and supervise temp homes') has no atlas census entry in pkg/atlas/packages.go. Pre-existing; found while running atlas tests for Sprint 822 S5. Fix: add a libPkg census row for testguard (test-only helper).
