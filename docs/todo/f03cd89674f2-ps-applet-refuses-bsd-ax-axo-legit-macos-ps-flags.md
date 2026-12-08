---
id: f03cd89674f2
kind: bug
title: ps applet refuses BSD -ax / -axo (legit macOS ps flags)
seq: 3847
status: todo
priority: p0
labels:
    - applet
    - macos
created: 2026-12-08T17:06:11.670385Z
---

2026-12-08: an agent ran 'ps -axo pid,ppid,etime,command' and 'ps -ax' on macOS; bashy's pure-Go ps answered 'unknown shorthand flag: x'. Both are documented BSD ps forms (macOS ps(1): -a, -x, -o). Agents-are-the-customer rule: fix the applet, with a test per flag against the documented behaviour (-a all users' processes with a terminal, -x include processes without a controlling terminal, combined -ax/-axo).
