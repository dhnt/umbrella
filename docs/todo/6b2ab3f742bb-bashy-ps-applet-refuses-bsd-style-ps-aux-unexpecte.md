---
id: 6b2ab3f742bb
kind: bug
title: bashy ps applet refuses BSD-style 'ps aux' (unexpected operand "aux")
seq: 3754
status: done
priority: p0
labels:
    - applet
    - agents-are-the-customer
created: 2026-12-06T07:28:55.516639Z
assignee: claude-opus5.5-s832
sprint: 832
sprint_id: 4225137f-3c67-57cd-a679-1699688b4076
sprint_title: Fix all known bugs and cut bashy/outpost rc.50 + cloudbox train (no features)
closed: 2026-12-10T19:19:02.962022Z
closed_by: claude-opus5.5-s832
---

Seen 2026-12-05 23:30 PST on the dev box (bashy b48856d) while checking a worker process: 'ps aux' answered 'ps: unexpected operand "aux"' and printed a POSIX-only usage. 'ps aux' (BSD options without a dash: a = all users' processes with a terminal, u = user-oriented format, x = include processes without a terminal) is the most common ps invocation agents write on macOS and Linux (procps accepts it). Owner rule: a legitimate upstream flag refused by an applet is p0; fix the applet with a test per form (aux, -ef, axo pid,command) against documented procps/BSD behaviour. Workaround used: /bin/ps.
