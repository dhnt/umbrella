---
id: 2a88e05c3832
kind: bug
title: TestPilotCatalogDispatchE2E fails on bashy main in the umbrella layout
seq: 3551
status: todo
priority: p2
reporter: claude-fable5.2
created: 2026-12-04T09:15:38.848918Z
---

Found 2026-12-04 during Sprint 785 R1 review. Test: bashy internal/agentos TestPilotCatalogDispatchE2E. Fails at catalog_pilot_e2e_test.go:112: slot.Store.Select() after cold dispatch returns an empty selection (false, nil). Venue: fails in the umbrella checkout with go.work on the dev box at bashy e6f5d7fd and in a weave workspace; SKIPS in a standalone bashy worktree (no umbrella go.work), so standalone and -short runs never see it. Not caused by Sprint 785 (same result before and after R1). Not bisected; last green evidence not identified. Next: bisect in the umbrella layout, classify product, test or environment, then fix where the cause lives.

Lead from the Sprint 785 R1 worker (2026-12-04): fails at the empty stats slot on base e6f5d7fd, after bashy 742cfc72 moved stats to the yoke adapter. Start the bisect there.
