---
id: e31ab201fe08
kind: bug
title: 'bash: make test-full exceeds its 30m timeout in interp on the gate host'
seq: 4157
status: todo
priority: p2
labels:
    - bash
    - test
created: 2026-12-12T07:00:22.400781Z
sprint: 847
sprint_id: 11c7a64d-b824-508e-9e0c-bfde8db7e5e7
sprint_title: 'Inherited test failures: bash Bash# Go-interop suite and bashy pre-existing reds, all green'
---

Both rc.52 runs (2026-12-11, 32-core gate host, go1.27.5) panicked 'test timed out after 30m0s' in github.com/qiangli/bash/interp, so later interp tests never ran. bash/CLAUDE.md describes test-full as compiling each package once and running every top-level test in a separate bounded process, but dag test-full runs plain go test -timeout=30m. Decide at source: per-test bounded runner as documented, or a timeout sized to the package; no test skipped.
