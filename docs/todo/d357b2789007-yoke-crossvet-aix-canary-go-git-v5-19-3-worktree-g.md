---
id: d357b2789007
kind: bug
title: 'yoke crossvet aix canary: go-git v5.19.3 worktree.go isSymlinkWindowsNonAdmin undefined on aix'
seq: 4015
status: done
priority: p1
labels:
    - crossvet
    - aix
created: 2026-12-10T18:57:59.462001Z
assignee: claude-opus5.5-s832
sprint: 832
sprint_id: 4225137f-3c67-57cd-a679-1699688b4076
sprint_title: Fix all known bugs and cut bashy/outpost rc.50 + cloudbox train (no features)
closed: 2026-12-10T19:05:16.420716Z
closed_by: claude-opus5.5-s832
---

From Sprint 832 f23820402c61 (yoke run #78, bisected): aix canary layer 2. First bad c9d52429 (2026-10-18, lens S12 providers) added the pkg/lens/provider -> yoke/git -> go-git edge (second path pkg/fleet -> yoke/git since 619b0687). go-git v5.19.3 worktree.go:747 calls isSymlinkWindowsNonAdmin, defined only in files whose build tags exclude aix. Fix in yoke the same way go-billy was (external/go-billy since 368ff364): vendor go-git under external/ with an aix variant (or a replace to a fork with the missing aix file), tested by a build test for aix/ppc64 of ./git. No upstream change required to unblock.
