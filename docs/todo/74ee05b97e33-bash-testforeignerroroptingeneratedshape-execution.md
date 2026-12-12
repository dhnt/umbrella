---
id: 74ee05b97e33
kind: bug
title: 'bash: TestForeignErrorOptInGeneratedShape/execution expects a foreign call shape the generator no longer emits (pre-existing)'
seq: 4162
status: done
priority: p2
labels:
    - bash
    - bashpp
created: 2026-12-12T09:09:30.500363Z
assignee: claude-opus5.5-s838
sprint: 847
sprint_id: 11c7a64d-b824-508e-9e0c-bfde8db7e5e7
sprint_title: 'Inherited test failures: bash Bash# Go-interop suite and bashy pre-existing reds, all green'
closed: 2026-12-12T17:06:54.213063Z
closed_by: claude-opus5.5-s838
---

Found by the Sprint 838 final gate (2026-12-12, gate host, test user, -tags full). Red at bash 486cf384 (2026-11-17 relocation slice with corrected fixture versions) and at 2c5cfdd5, same assertion: polyglot_errors_test.go:313 generated source lacks __bpp0_foreign0.Call(__bpp0_foreignProgram.Context,"fail") (and "touch"). At 1d71872 the test cannot build its fixture (go.mod v3.12.0 invalid), so the earlier history is unknown. Classify (test defect vs lower regression) by reading the generated source against the test's expected shape.

## Root cause (Sprint 847, 2026-12-12, claude-s847-bash)

Class: test defect. sh `8a1cd328` (Sprint 562 fence repairs) deliberately
made the execution-mode foreign adapters bind each call to the calling
session, `Call(polyglot.WithCallerDir(foreignProgram.Context,
foreignProgram.Session.Dir()), name)`, and left this shape test expecting
the bare `foreignProgram.Context`. On the gate host in sh (where the fixture
builds), `52e71801` (= `8a1cd328^`) is green and `8a1cd328` is red with the
same assertion. The generated program is correct. Fix in bash: `2807f81`
updates the expected fragment. Evidence: `go test -tags full -count=1 ./lower/`
at `2807f81` on the gate host reports `ok` (789 s).

Final gate-host evidence on pushed bash `32e161d` (fresh): DAG.md `test-full` body (`-tags full -timeout=90m ./...` + `cmd/...`) exit 0, interp ok 2111 s, lower ok 869 s. Earlier per-failure evidence was taken on the same commits before the rebase onto `18c4d77`.
