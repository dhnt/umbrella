---
id: 88279177eb5b
kind: bug
title: 'yoke: TestIndependentDocClientsBothModes/persistent intermittently times out (''hold did not become active'') under the full suite'
seq: 4163
status: todo
priority: p3
labels:
    - yoke
    - test
created: 2026-12-12T09:09:31.000534Z
sprint: 847
sprint_id: 11c7a64d-b824-508e-9e0c-bfde8db7e5e7
sprint_title: 'Inherited test failures: bash Bash# Go-interop suite and bashy pre-existing reds, all green'
---

Seen once in the Sprint 838 final gate (2026-12-12, gate host, yoke 3816f30f, full yoke suite minus external/): cmds/db doc_test.go:320 hold did not become active. Not reproduced: -run alone -count=5 green, cmds/db package -count=3 green. Likely a fixed wait under load; reproduce under parallel load (go test -p 32 with the full suite) before classifying.
