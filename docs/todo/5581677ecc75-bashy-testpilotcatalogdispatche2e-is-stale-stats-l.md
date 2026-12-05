---
id: 5581677ecc75
kind: bug
title: 'bashy TestPilotCatalogDispatchE2E is stale: stats left the catalog slot path at 742cfc72'
seq: 3676
status: todo
priority: p2
labels:
    - test
created: 2026-12-05T10:43:17.403157Z
---

Root cause (Sprint 794 landing, Linux gate host, umbrella venue): since bashy 742cfc72 (2026-11-21, stats -> yoke/stats Bash# adapter) nothing calls dispatchCatalogCommand, so a cold 'bashy stats summary --json' succeeds in-process and never stages a shape slot; the test asserts slot.Store.Select() found at catalog_pilot_e2e_test.go:112. Fails identically at 278fd703 (baseline) and bb627c8a. It looked green before only because it skips when no umbrella go.work sits above the bashy checkout (worktrees, standalone clones). Classification: test defect (stale pilot test) or dead dispatch path; decide whether to retire the test with the catalog slot path or point it at a catalog verb that still dispatches. Not a landing regression.
