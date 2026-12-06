---
id: fbfe5698b776
kind: bug
title: 'bashy TestSkillHelpGoldens fails on main: sprint and mcp goldens differ from the generated help (pre-existing at bashy 83ae81c4, dev box, GOWORK=off, isolated HOME)'
seq: 3738
status: todo
priority: p2
labels:
    - test
created: 2026-12-06T03:42:55.357275Z
---

Seen 2026-12-05 during the Sprint 795 pin bump. Fails identically at 83ae81c4 (before Sprint 795's bashy merges) and after, so not caused by them. Cause not yet traced: either help text changed without a golden refresh, or the venue (dev box) differs from the gate venue. Next: rerun on the gate host at 83ae81c4; if it fails there too, find the commit that changed the sprint/mcp help and refresh the goldens with BASHY_UPDATE_SKILL_GOLDEN=1 in its own commit with that cause.
