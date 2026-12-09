---
id: bfabf64aa297
kind: bug
title: 'viewer: ''cannot discover viewer'' while a viewer server is running on its default port'
seq: 3885
status: todo
priority: p1
labels:
    - viewer
created: 2026-12-09T12:30:05.639879Z
---

2026-12-09: a desk viewer was serving on 127.0.0.1:18096 (--dir ~/.bashy/viewer-data) but 'bashy viewer add/open' said no running instance recorded, and 'bashy viewer serve' then failed with address already in use. Worked with VIEWER_ADDR=127.0.0.1:18096 VIEWER_DATA=~/.bashy/viewer-data. Expected: discovery finds the running default instance (or serve adopts it), and the error names that exact command.
