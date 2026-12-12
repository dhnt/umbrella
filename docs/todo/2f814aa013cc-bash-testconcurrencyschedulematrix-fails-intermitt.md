---
id: 2f814aa013cc
kind: bug
title: 'bash: TestConcurrencyScheduleMatrix fails intermittently on the 32-core gate host'
seq: 4159
status: todo
priority: p3
labels:
    - bash
    - test
created: 2026-12-12T07:00:23.361299Z
sprint: 847
sprint_id: 11c7a64d-b824-508e-9e0c-bfde8db7e5e7
sprint_title: 'Inherited test failures: bash Bash# Go-interop suite and bashy pre-existing reds, all green'
---

Seen once in the 2026-12-11 rc.52 run (GOMAXPROCS matrix, NumCPU=32), not in the run before. Reproduce with -count=N before classifying (load-sensitive or real race).
