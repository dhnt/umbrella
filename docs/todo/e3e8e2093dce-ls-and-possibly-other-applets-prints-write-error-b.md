---
id: e3e8e2093dce
kind: bug
title: 'ls (and possibly other applets) prints ''write error: broken pipe'' when the reader exits early'
seq: 3849
status: todo
priority: p2
labels:
    - applet
created: 2026-12-08T17:13:48.322859Z
---

2026-12-08 on macOS: 'ls -la /usr/bin | head -1' printed 'ls: write error: write |1-dup: broken pipe'. cat and now ps (coreutils 7f9dbe51) use tool.IsClosedPipeError and end quietly unless SIGPIPE is ignored. Sweep which applets lack it (a mass change: plan first).
