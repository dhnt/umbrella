---
id: 8d946dc9f27f
kind: bug
title: bashy ps refuses BSD 'ps eww -o command= -p PID' on macOS (unexpected operand eww)
seq: 3864
status: todo
priority: p0
labels:
    - coreutils
    - ps
    - agents-are-the-customer
created: 2026-12-09T02:33:37.426267Z
---

2026-12-08 on macOS: agent ran 'ps eww -o command= -p PID' (documented BSD ps: e = show environment, ww = unlimited width) to read a daemon's PATH; bashy ps answered 'unexpected operand eww' exit 2. Expected: the macOS ps behaviour (environment appended to command). Fix the applet with a test per flag against the platform ps reference.
