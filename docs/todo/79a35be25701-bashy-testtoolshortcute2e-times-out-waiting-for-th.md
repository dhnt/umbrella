---
id: 79a35be25701
kind: bug
title: 'bashy: TestToolShortcutE2E times out waiting for the agy session (pre-existing)'
seq: 4158
status: done
priority: p2
labels:
    - bashy
    - test
created: 2026-12-12T07:00:22.881899Z
assignee: claude-opus5.5-s838
sprint: 847
sprint_id: 11c7a64d-b824-508e-9e0c-bfde8db7e5e7
sprint_title: 'Inherited test failures: bash Bash# Go-interop suite and bashy pre-existing reds, all green'
closed: 2026-12-12T15:41:43.669258Z
closed_by: claude-opus5.5-s838
---

Fails at f7fc3413 (Sprint 844 head) and at the rc.52 candidate on the gate host (test user, no tty; the test opens its own PTY and uses fake vendor CLIs): toolshortcut_e2e_test.go:497 timed out waiting for agy session in chat sessions; last output shows only the telemetry banner and a prompt. Root-cause: venue (PTY/session registration in this lane) or product.

## Root cause (Sprint 847, claude-s847-bashy)

Class: product defect (bashy). bashy 964ce37e (2026-12-11, Sprint 837
story 4074) sent the whole stderr of every Go-building adapter into a buffer
written only after the adapter exited. `bashy agy` / `bashy codex` run
through the custom/ agent-CLI adapter, so the session banner (`chat: agy —
governed + steerable (id agy-…)… steer …`) reached the terminal only after the
session ended; the test waits for that banner. A manual PTY run on the gate
host showed the banner printed after `quit`. Bisected on the gate host (test
user, `go test -run '^TestToolShortcutE2E$' ./internal/agentos/`):
964ce37e^ ok (69.7s), 964ce37e FAIL (timed out waiting for agy session).

Fix: bashy 25cedc93 — hold a cold Go adapter's stderr only until its binary
exists, then stream (held build output released first); a warm cache streams
from the start; the failed-build report is unchanged. Gate host at 83970ad3 +
fix: TestToolShortcutE2E PASS (56.4s), adapter dispatch tests PASS.
