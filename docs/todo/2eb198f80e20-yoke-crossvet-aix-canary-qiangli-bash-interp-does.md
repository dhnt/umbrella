---
id: 2eb198f80e20
kind: bug
title: 'yoke crossvet aix canary: qiangli/bash interp does not build for aix (17 errors), reached via pkg/bus -> coreutils/pkg/schedule'
seq: 4016
status: wontfix
priority: p2
labels:
    - crossvet
    - aix
    - posix
created: 2026-12-10T18:57:59.906118Z
sprint: 832
sprint_id: 4225137f-3c67-57cd-a679-1699688b4076
sprint_title: Fix all known bugs and cut bashy/outpost rc.50 + cloudbox train (no features)
closed: 2026-12-10T19:27:37.64999Z
---

From Sprint 832 f23820402c61 (yoke run #78): aix canary layer 3. First bad 79fe8f90 (2026-11-17, 'Point Yoke imports at unchanged Bash'): pkg/bus -> coreutils/pkg/schedule -> coreutils/pkg/nudge -> github.com/qiangli/bash/interp, which has 17 aix build errors (also imported by coreutils/tool, pkg/fleet, pkg/lens, pkg/snippet, pkg/spacetime, pkg/social). The shell interpreter is frozen at the reviewed baseline during the migration (umbrella CLAUDE.md), so the fix is either a reviewed C-commit in qiangli/bash adding aix build support, or narrowing what the aix canary builds. Pre-existing since 2026-11-17; tracked separately; does not gate rc.50 (owner decision pending).

## Closed won't do (2026-12-10)

Owner: skip aix unless POSIX needs it; bashy supports only Windows, macOS and Linux, and POSIX certification targets Linux x86_64. yoke crossvet no longer builds aix (b71fe37a).
