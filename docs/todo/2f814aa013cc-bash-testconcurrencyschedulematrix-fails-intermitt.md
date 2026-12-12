---
id: 2f814aa013cc
kind: bug
title: 'bash: TestConcurrencyScheduleMatrix fails intermittently on the 32-core gate host'
seq: 4159
status: done
priority: p3
labels:
    - bash
    - test
created: 2026-12-12T07:00:23.361299Z
assignee: claude-opus5.5-s838
sprint: 847
sprint_id: 11c7a64d-b824-508e-9e0c-bfde8db7e5e7
sprint_title: 'Inherited test failures: bash Bash# Go-interop suite and bashy pre-existing reds, all green'
closed: 2026-12-12T17:07:00.756627Z
closed_by: claude-opus5.5-s838
---

Seen once in the 2026-12-11 rc.52 run (GOMAXPROCS matrix, NumCPU=32), not in the run before. Reproduce with -count=N before classifying (load-sensitive or real race).

## Root cause (Sprint 847, 2026-12-12, claude-s847-bash)

Reproduced on the gate host as the test user, inside the full-tag
`go test ./...` run at bash `d6aa17f`: `goroutine leak: 4 goroutine(s)`,
all `forwardSignalsWithReport.func2 [select, 5 minutes]`, created by earlier
tests. It did not reproduce standalone: 100 isolated runs, 100 runs beside
lower plus interp's Go-source tests, and 200 runs beside the full suite all
passed. Class: test defect. `cgLeakDetector` keyed its baseline by the
full runtime header `goroutine N [state, M minutes]:`, so a goroutine that
already existed was counted as new when its wait crossed a minute boundary
during the ~5 s matrix. The failure needs both an idle older goroutine and
a minute rollover, so it is rare and order-dependent. sh `28ba52f6` +
`876762d2` (Sprint 557, stable numeric identity) fixed it; sh `21e9dd7f`
(frozen migration tree restore) dropped them and bash `1d71872` imported
that. Fix in bash: `32e161d` replays both, with the guard test
`TestConcurrencyLeakIdentity`. Side finding, not the cause: earlier interp
tests leave `forwardSignalsWithReport` forwarders idle for minutes. Whether
that is product cleanup or test cleanup is not established, so it is left
for a follow-up todo.

Final gate-host evidence on pushed bash `32e161d` (fresh): DAG.md `test-full` body (`-tags full -timeout=90m ./...` + `cmd/...`) exit 0, interp ok 2111 s, lower ok 869 s. Earlier per-failure evidence was taken on the same commits before the rebase onto `18c4d77`.
