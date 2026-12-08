---
id: 761a7feb80de
kind: test
title: 'TestE2EFleetShapeHandoff reads the dev box''s real outpost pairing: fails with ''outpost lacks a complete account pairing'' at bashy 455452fb (before and after the yoke cc6df5b4 bump)'
seq: 3796
status: todo
priority: p2
created: 2026-12-08T04:40:09.695074Z
---

Found by the Sprint 803 manager on 2026-12-07 in the dev box's targeted run (go test ./internal/agentos -run TestE2EFleetShapeHandoff). It fails the same way at the pre-bump head 455452fb, so the bump did not cause it. The failure is at e2e_fleet_handoff_test.go:201: the first room_brief returns 'outpost lacks a complete account pairing; check outpost peers status'. Suspected cause: test isolation. The test resolves the host's real outpost agent config instead of a temp-home fake. Not yet bisected. Next: run it under a temp HOME on the gate host and compare.
