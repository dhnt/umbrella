---
id: a30ae906d715
kind: bug
title: viewer refuses --help ('unknown flag --help')
seq: 3884
status: todo
priority: p0
labels:
    - applet-flag
    - viewer
created: 2026-12-09T12:30:03.574495Z
---

2026-12-09: 'bashy viewer --help' -> 'bashy: viewer: unknown flag --help'. Expected: the command's usage (verbs add/append/open/show/export/list/share/close/serve and their flags), as every bashy command prints for --help. Workaround used: bashy skill show viewer. Owner rule: a refused legitimate flag is p0.
