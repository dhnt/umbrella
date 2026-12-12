---
id: 79a35be25701
kind: bug
title: 'bashy: TestToolShortcutE2E times out waiting for the agy session (pre-existing)'
seq: 4158
status: todo
priority: p2
labels:
    - bashy
    - test
created: 2026-12-12T07:00:22.881899Z
sprint: 847
sprint_id: 11c7a64d-b824-508e-9e0c-bfde8db7e5e7
sprint_title: 'Inherited test failures: bash Bash# Go-interop suite and bashy pre-existing reds, all green'
---

Fails at f7fc3413 (Sprint 844 head) and at the rc.52 candidate on the gate host (test user, no tty; the test opens its own PTY and uses fake vendor CLIs): toolshortcut_e2e_test.go:497 timed out waiting for agy session in chat sessions; last output shows only the telemetry banner and a prompt. Root-cause: venue (PTY/session registration in this lane) or product.
