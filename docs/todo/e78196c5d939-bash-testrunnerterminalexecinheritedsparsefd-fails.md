---
id: e78196c5d939
kind: bug
title: 'bash: TestRunnerTerminalExecInheritedSparseFD fails on macOS (external command output differs with inherited sparse FD 8)'
seq: 4190
status: todo
priority: p2
labels:
    - bash
    - interp
    - darwin
created: 2026-12-12T16:00:08.858651Z
sprint: 847
sprint_id: 11c7a64d-b824-508e-9e0c-bfde8db7e5e7
sprint_title: 'Inherited test failures: bash Bash# Go-interop suite and bashy pre-existing reds, all green'
---

Fails on the macOS dev box at bash c5a33980 (before and after dc82e8f), unix_test.go:426: 'external command output differs with inherited sparse FD 8'. Pre-existing; not seen in the Linux gate lists. Root cause first (darwin fd inheritance for sparse descriptor numbers); check whether the darwin QA host shows it.
