---
id: 8d946dc9f27f
kind: bug
title: bashy ps refuses BSD 'ps eww -o command= -p PID' on macOS (unexpected operand eww)
seq: 3864
status: done
priority: p0
labels:
    - coreutils
    - ps
    - agents-are-the-customer
created: 2026-12-09T02:33:37.426267Z
assignee: claude-opus5.5-s832
sprint: 832
sprint_id: 4225137f-3c67-57cd-a679-1699688b4076
sprint_title: Fix all known bugs and cut bashy/outpost rc.50 + cloudbox train (no features)
closed: 2026-12-10T19:19:07.282122Z
closed_by: claude-opus5.5-s832
---

2026-12-08 on macOS: agent ran 'ps eww -o command= -p PID' (documented BSD ps: e = show environment, ww = unlimited width) to read a daemon's PATH; bashy ps answered 'unexpected operand eww' exit 2. Expected: the macOS ps behaviour (environment appended to command). Fix the applet with a test per flag against the platform ps reference.
