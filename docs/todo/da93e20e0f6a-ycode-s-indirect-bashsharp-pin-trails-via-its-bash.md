---
id: da93e20e0f6a
kind: chore
title: 'ycode''s indirect bashsharp pin trails (via its bashy pin): bump ycode''s bashy pin by hand'
seq: 874
status: done
priority: p2
labels:
    - deps
created: 2026-11-28T21:20:15.598682Z
closed: 2026-11-28T21:50:08.957582Z
---

After Sprint 746, bashy main 9830fa6c (now later) requires bashsharp b379d8d (yoke-free). ycode requires bashsharp only indirectly through its bashy pin, and the bashy<->ycode cycle is bumped by hand. Bump ycode's bashy pin to current bashy main, re-tidy, build and run ycode go test -short on the lane, check bashy mod drift.

## Done 2026-11-28 (claude-opus5.5)

ycode 69d58bd (on origin main): bashy 0b5b87f2 -> c5b94ec4; indirect bashsharp 0ec897e5 -> b379d8d; yoke + yoke/external/otel, pkg/llmgw, pkg/oci, pkg/provider 65f6149a -> 04f13f6d; MVS third-party bumps from bashy's requirements. Fork replaces unchanged and consistent with bashy's go.mod.

Evidence: gate host Linux lane 3, GOWORK=off, gate-lane preflight ok (go1.27.4). Baseline ycode 2c7c7cf versus candidate on the same lane, fresh runs.
- go build ./...: green on both.
- go test -short ./...: 80 ok packages and 3 FAIL packages on both.
- Pre-existing failures, same on both (recorded, not fixed): pkg/memex/memory TestCompetitive_LatencyComparison; pkg/ycode TestHarnessStreamWaitsForAppendNotifications; pkg/ycodecli TestTUIClearOverPTY, TestTUIOverPTY, TestTUILiteralHandoffOverPTY.
- pkg/ycodecli TestTUIConfigAndInitOverPTY failed only in the candidate's full run. Root cause: pre-existing intermittent failure (classified as a test or environment issue on the headless PTY lane, not caused by the pin). With -count=5 run twice per tree, baseline 2c7c7cf failed 8 of 10 and the candidate 9 of 10, both at tui_config_init_pty_test.go:192 ("/config refused during a turn" never appeared). Two candidate runs got past it and failed at :210 ("stub-answer-" never appeared). The baseline passing in its full run was the intermittent pass. This needs its own follow-up and is not blocking the bump.
