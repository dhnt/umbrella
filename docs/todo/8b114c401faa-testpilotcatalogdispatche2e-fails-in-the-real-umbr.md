---
id: 8b114c401faa
kind: test
title: 'TestPilotCatalogDispatchE2E fails in the real umbrella checkout: slot.Store.Select() after cold dispatch is empty (pre-existing at bashy ab2a3ef5; skips in worktrees without go.work)'
seq: 3833
status: todo
priority: p2
created: 2026-12-08T13:49:30.976387Z
---

Found by the Sprint 813 manager on 2026-12-08 while merging S2. Fails the same way at ab2a3ef5 (Sprint 812 end), at ce940bd6 and at 3c083777, run in the real umbrella checkout. In any worktree outside the umbrella it skips (no go.work), which hides it. catalog_pilot_e2e_test.go:112. Root cause not yet bisected.
