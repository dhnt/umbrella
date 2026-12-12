---
id: f28a4ed54a1b
kind: bug
title: 'bashy: four README public-claims checks fail (scripts/test-release-packages.py: job-control claims, yash claims, darwin vs cgo-free builds, transpile toolchain claim)'
seq: 4183
status: done
priority: p1
labels:
    - bashy
    - docs
    - release
created: 2026-12-12T14:35:15.984115Z
assignee: codex-gpt6.2-sol
sprint: 847
sprint_id: 11c7a64d-b824-508e-9e0c-bfde8db7e5e7
sprint_title: 'Inherited test failures: bash Bash# Go-interop suite and bashy pre-existing reds, all green'
closed: 2026-12-12T14:42:27.5179Z
closed_by: claude-opus5.5-s838
---

Pre-existing at bashy HEAD (failing before Sprint 227 changes). They gate release notes (docs/public-claims-evidence.md). Root-cause each: is the README claim stale, or the check? Fix where the cause lives; never loosen a check to pass.
