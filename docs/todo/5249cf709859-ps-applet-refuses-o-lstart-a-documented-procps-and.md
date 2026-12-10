---
id: 5249cf709859
kind: bug
title: ps applet refuses -o lstart, a documented procps and BSD ps format keyword
seq: 3897
status: done
priority: p0
labels:
    - applet
    - ps
    - coreutils
created: 2026-12-09T15:00:50.243371Z
assignee: claude-opus5.5-s832
sprint: 832
sprint_id: 4225137f-3c67-57cd-a679-1699688b4076
sprint_title: Fix all known bugs and cut bashy/outpost rc.50 + cloudbox train (no features)
closed: 2026-12-10T19:19:09.185929Z
closed_by: claude-opus5.5-s832
---

Found 2026-12-09: 'ps -o pid,ppid,lstart,args -p PID' exits 2 'unknown output format "lstart"'. lstart (full start time) is documented by procps ps(1) and macOS/BSD ps(1). Owner rule: a legitimate upstream flag refused by an applet is p0; implement lstart with a test against the documented format, and audit the other standard -o keywords (etime, etimes, start, stime) at the same time.
