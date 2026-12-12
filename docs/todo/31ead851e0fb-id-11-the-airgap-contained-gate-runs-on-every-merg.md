---
id: 31ead851e0fb
kind: test
title: 'ID.11 the airgap/contained gate runs on every merge again (red since rc.23, not run since rc.28): bashy as the only userland, no PATH scrub'
seq: 4194
status: todo
priority: p1
labels:
    - independence
    - gate
created: 2026-12-12T16:14:23.393601Z
sprint: 850
sprint_id: b3097b4a-b0a6-59e5-ba79-c963a92a0639
sprint_title: 'The Independence Day: dhnt/bashy as a closed system that builds itself and creates and shapes apps with no external tool, package, module or source'
---

The bashy-only environment was not exercised for months, so gaps landed silently and surfaced together in the rc.52 contained build (install -o/-g, tar -J, git checkout -B / submodule / detached clone, fetch -o newline, rev-parse REV:PATH, strict sh built-in PATH rule, $0 anchor, jq adapter needing Go, purego dynamic linking). Revive the airgap image gate (Sprint 227 story) on the gate host per merge to main, plus the contained preflight; a regression shows the day it lands.
