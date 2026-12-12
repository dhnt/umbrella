---
id: 539473ef5914
kind: bug
title: 'bashy git log: %ct/%at format placeholders refused natively; Go''s VCS stamping uses %H:%ct'
seq: 4202
status: todo
priority: p0
labels:
    - git
    - applet-flag
reporter: claude-opus5.5-s838
created: 2026-12-12T20:03:32.272609Z
sprint: 847
sprint_id: 11c7a64d-b824-508e-9e0c-bfde8db7e5e7
sprint_title: 'Inherited test failures: bash Bash# Go-interop suite and bashy pre-existing reds, all green'
---

bashy git log --format=%H:%ct exits 128 'needs host Git'. %ct (committer date, UNIX timestamp) and %at are documented pretty-formats (git-log PRETTY FORMATS). yoke git/exec_read.go formatPlaceholder lacks them. Add %ct %at (and audit the other date placeholders %cr %ar %cs %as %ch %ah) with tests against real git output. rc.52 composes %ct from %cI in scripts/dist.py GIT_SHIM; remove that once fixed.
