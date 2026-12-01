---
id: b18d042de9b3
kind: bug
title: 'weave pull: merge commit carries no Agent trailer, so commit-msg attribution reads ''unknown'''
seq: 3388
status: todo
priority: p2
labels:
    - weave
created: 2026-12-01T01:53:03.759627Z
---

Found in Sprint 762 (2026-12-01): umbrella merge commits 1dd9dbabb, 2b0802cda and c8d7632e6, made by 'bashy weave pull N', were flagged 'Story #... assignee X, found identity unknown'. The merge message carries Sprint/Story trailers but no Agent: line for the run's agent. Expected: weave pull writes Agent: <run agent> (or commits with BASHY_AGENT set to it). Root cause not yet confirmed in code; start at the weave pull merge-message builder in yoke pkg/weave.
