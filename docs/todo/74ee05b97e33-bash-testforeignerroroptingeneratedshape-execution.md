---
id: 74ee05b97e33
kind: bug
title: 'bash: TestForeignErrorOptInGeneratedShape/execution expects a foreign call shape the generator no longer emits (pre-existing)'
seq: 4162
status: todo
priority: p2
labels:
    - bash
    - bashpp
created: 2026-12-12T09:09:30.500363Z
sprint: 847
sprint_id: 11c7a64d-b824-508e-9e0c-bfde8db7e5e7
sprint_title: 'Inherited test failures: bash Bash# Go-interop suite and bashy pre-existing reds, all green'
---

Found by the Sprint 838 final gate (2026-12-12, gate host, test user, -tags full). Red at bash 486cf384 (2026-11-17 relocation slice with corrected fixture versions) and at 2c5cfdd5, same assertion: polyglot_errors_test.go:313 generated source lacks __bpp0_foreign0.Call(__bpp0_foreignProgram.Context,"fail") (and "touch"). At 1d71872 the test cannot build its fixture (go.mod v3.12.0 invalid), so the earlier history is unknown. Classify (test defect vs lower regression) by reading the generated source against the test's expected shape.
