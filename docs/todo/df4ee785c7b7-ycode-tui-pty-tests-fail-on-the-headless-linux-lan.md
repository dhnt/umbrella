---
id: df4ee785c7b7
kind: test
title: ycode TUI PTY tests fail on the headless Linux lane (TestTUIConfigAndInitOverPTY intermittent, 4 more always)
seq: 878
status: todo
priority: p2
labels:
    - ycode
created: 2026-11-28T21:51:06.318644Z
---

Found while bumping ycode's bashy pin (todo da93e20e0f6a, ycode 69d58bd), 2026-11-28, Windows test host Linux lane 3, GOWORK=off go test -short. TestTUIConfigAndInitOverPTY failed 8 of 10 at the baseline ycode 2c7c7cf and 9 of 10 after the bump. It fails at tui_config_init_pty_test.go:192 ('/config refused during a turn' never appears), sometimes at :210 ('stub-answer-' never appears). These failed on both trees every run: pkg/ycodecli TestTUIClearOverPTY, TestTUIOverPTY, TestTUILiteralHandoffOverPTY; pkg/ycode TestHarnessStreamWaitsForAppendNotifications; pkg/memex/memory TestCompetitive_LatencyComparison. Rule: an e2e harness that fails under a realistic venue is a test defect. Root-cause first (venue: headless, no controlling TTY; timing), then fix where the cause lives.
