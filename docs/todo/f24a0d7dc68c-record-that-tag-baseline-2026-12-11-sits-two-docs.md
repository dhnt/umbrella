---
id: f24a0d7dc68c
kind: doc
title: Record that tag baseline-2026-12-11 sits two docs-only commits before umbrella main
seq: 4129
status: done
priority: p3
labels:
    - docs
    - release
created: 2026-12-12T00:30:14.57272Z
assignee: claude-opus5.5-s844
sprint: 844
sprint_id: ee2034a4-9f8c-559b-b767-9b8b976d4bef
sprint_title: 'Baseline follow-ups: pre-existing gate-host failures and conducting slips from Sprint 843'
closed: 2026-12-12T00:35:32.382097Z
closed_by: claude-opus5.5-s844
---

The tag points at 221252546; the two later umbrella commits (a2591aea board story updates, da4d62e9 feedback reports) are docs only. The published tag was not moved. Acceptance: one line in the Sprint 843 evidence (caeb2375) stating this, so a later reader does not mistake the gap for missing pins.

## Closed, Sprint 844 (2026-12-11)

Recorded on caeb2375: annotated tag object 221252546 peels to d0c3c1c12; every later umbrella commit touches docs/ only (checked with git diff --name-only against main). Tag not moved.
