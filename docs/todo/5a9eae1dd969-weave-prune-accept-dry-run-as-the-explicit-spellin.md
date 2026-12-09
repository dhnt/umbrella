---
id: 5a9eae1dd969
kind: feature
title: 'weave prune: accept --dry-run as the explicit spelling of its default preview'
seq: 3883
status: todo
priority: p3
labels:
    - weave
    - wish
created: 2026-12-09T12:01:36.672006Z
---

2026-12-09: conductor reclaiming terminal workspaces wrote 'bashy weave prune --dry-run' to preview; got 'unknown flag: --dry-run'. Expected: list each workspace, its size and whether it holds unmerged commits or uncommitted files, delete nothing. Worked around by checking each workspace with git cherry and keeping unique work under refs/salvage/* first. One sighting.
