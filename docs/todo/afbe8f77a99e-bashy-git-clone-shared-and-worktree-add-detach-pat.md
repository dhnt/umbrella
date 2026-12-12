---
id: afbe8f77a99e
kind: bug
title: 'bashy git: clone --shared and worktree add --detach <path> <commit> are refused; the release dist copies sources per target with full clones (~30 s each)'
seq: 4197
status: todo
priority: p1
labels:
    - yoke
    - git
    - release
created: 2026-12-12T17:13:26.788134Z
sprint: 847
sprint_id: 11c7a64d-b824-508e-9e0c-bfde8db7e5e7
sprint_title: 'Inherited test failures: bash Bash# Go-interop suite and bashy pre-existing reds, all green'
---

Measured in the rc.52 dist (bashy-based image): rc.51 copied each pinned source per target with host 'git clone --shared' (near zero); bashy git refuses --shared, so dist does full clones: 27-32 s per repo per target, most of the 300 s dist budget. bashy git worktree add serves only '<path>' (new branch named after the path); '--detach <path> <commit>', '-b NEW <path> [start]' and '<path> <branch>' are refused ('exotic flags need a host git'). Fix in yoke git: clone --shared (alternates) or worktree add --detach/-b with a start point; tests per form. Then dist uses the cheap form.
