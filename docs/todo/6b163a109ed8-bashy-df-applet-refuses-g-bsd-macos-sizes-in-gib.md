---
id: 6b163a109ed8
kind: bug
title: 'bashy df applet refuses -g (BSD/macOS: sizes in GiB)'
seq: 4018
status: todo
priority: p0
labels:
    - applet
    - df
created: 2026-12-10T19:36:38.800804Z
---

Seen 2026-12-10 (Sprint 832 conductor) on the macOS dev box: 'df -g /System/Volumes/Data' inside a bashy shell exits 2 (the capacity monitor loop failed every 30 s). -g is a documented flag of macOS/BSD df (1-Gbyte blocks; also -m, -k, -P). Agents-are-the-customer rule: a legitimate flag refused is p0. Expected: -g (and -m) accepted with BSD semantics, tests per flag against the documented behaviour. Workaround used: /bin/df -g.
