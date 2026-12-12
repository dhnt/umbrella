---
id: e31ab201fe08
kind: bug
title: 'bash: make test-full exceeds its 30m timeout in interp on the gate host'
seq: 4157
status: done
priority: p2
labels:
    - bash
    - test
created: 2026-12-12T07:00:22.400781Z
assignee: claude-opus5.5-s838
sprint: 847
sprint_id: 11c7a64d-b824-508e-9e0c-bfde8db7e5e7
sprint_title: 'Inherited test failures: bash Bash# Go-interop suite and bashy pre-existing reds, all green'
closed: 2026-12-12T17:06:57.471735Z
closed_by: claude-opus5.5-s838
---

Both rc.52 runs (2026-12-11, 32-core gate host, go1.27.5) panicked 'test timed out after 30m0s' in github.com/qiangli/bash/interp, so later interp tests never ran. bash/CLAUDE.md describes test-full as compiling each package once and running every top-level test in a separate bounded process, but dag test-full runs plain go test -timeout=30m. Decide at source: per-test bounded runner as documented, or a timeout sized to the package; no test skipped.

## Root cause (Sprint 847, 2026-12-12, claude-s847-bash)

Class: test-harness defect (the budget's scope changed), measured. go test's
`-timeout` bounds a whole package binary. The full-tag `./interp` package
runs its 2583 top-level tests almost serially. On the gate host, alone, at
`2807f81`, it took 2673 s: all pass, the sum of top-level durations is
2686 s, the slowest test is 60 s, and nothing hangs. A 30m package budget
therefore always expires. The 30m value was the per-test-process budget of
`scripts/test-full.sh`, which `make test-full` ran until bash `6e51a19`
(2026-11-20) replaced the Makefile with the dag forwarder and kept DAG.md's
plain `go test ./...` body. Fix: bash `d6aa17f` gives the package a 90m
budget (about 2x measured) in DAG.md `test-full` and corrects CLAUDE.md.
Inside the real DAG run (`go test ./...` at `d6aa17f`, every package in
parallel), interp took 1940 s (32.3 min), still over 30m and done well
under 90m. No test is skipped. Not chosen: restoring the per-test runner as
`make test-full`. It is serial across all packages, so its wall time is the
sum of every package, and that cost change needs a decision first.

Final gate-host evidence on pushed bash `32e161d` (fresh): DAG.md `test-full` body (`-tags full -timeout=90m ./...` + `cmd/...`) exit 0, interp ok 2111 s, lower ok 869 s. Earlier per-failure evidence was taken on the same commits before the rebase onto `18c4d77`.
