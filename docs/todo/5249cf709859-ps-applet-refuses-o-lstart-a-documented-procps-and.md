---
id: 5249cf709859
kind: bug
title: ps applet refuses -o lstart, a documented procps and BSD ps format keyword
seq: 3897
status: todo
priority: p0
labels:
    - applet
    - ps
    - coreutils
created: 2026-12-09T15:00:50.243371Z
---

Found 2026-12-09: 'ps -o pid,ppid,lstart,args -p PID' exits 2 'unknown output format "lstart"'. lstart (full start time) is documented by procps ps(1) and macOS/BSD ps(1). Owner rule: a legitimate upstream flag refused by an applet is p0; implement lstart with a test against the documented format, and audit the other standard -o keywords (etime, etimes, start, stime) at the same time.
