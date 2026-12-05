---
id: 08fe9140496b
kind: bug
title: meet open stores a relative --context path unresolved, so a turn run from another directory cannot read it
seq: 3730
status: todo
priority: p2
labels:
    - meet
created: 2026-12-05T21:19:12.252376Z
---

Seen 2026-12-05, bashy 60dfe6a: bashy meet open --context ../brief.md (run in the room's directory) stores "../brief.md" in state.json; bashy meet dispatch run from a different directory fails every seat in 1 s with "chat: read ../brief.md: open ../brief.md: no such file or directory". Expected: open resolves the path to an absolute one (or turns resolve it against the room's cwd). The failed turns are recorded as errors and the mail stays unread, so nothing is lost.
