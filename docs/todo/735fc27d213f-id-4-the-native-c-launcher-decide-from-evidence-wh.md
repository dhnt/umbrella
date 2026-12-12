---
id: 735fc27d213f
kind: spike
title: 'ID.4 the native C launcher: decide from evidence whether the productgo runtime overlay makes it redundant; remove it, or build its compiler from source'
seq: 4175
status: todo
priority: p2
labels:
    - independence
    - bashy
created: 2026-12-12T14:18:17.012362Z
sprint: 850
sprint_id: b3097b4a-b0a6-59e5-ba79-c963a92a0639
sprint_title: 'The Independence Day: dhnt/bashy as a closed system that builds itself and creates and shapes apps with no external tool, package, module or source'
---

Removes Zig from the build image if the launcher can go; evidence: the inherited-signal tests (internal/cli signal_tp714, native/siglaunch) on a launcher-less build. Roadmap: docs/sprint-850-independence-day-roadmap.md.
