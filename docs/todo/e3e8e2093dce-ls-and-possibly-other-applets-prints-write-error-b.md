---
id: e3e8e2093dce
kind: bug
title: 'ls (and possibly other applets) prints ''write error: broken pipe'' when the reader exits early'
seq: 3849
status: done
priority: p2
labels:
    - applet
created: 2026-12-08T17:13:48.322859Z
closed: 2026-12-08T17:51:00.89239Z
---

2026-12-08 on macOS: ls -la /usr/bin | head -1 printed ls: write error: write |1-dup: broken pipe. cat and now ps (coreutils 7f9dbe51) use tool.IsClosedPipeError and end quietly unless SIGPIPE is ignored. Sweep which applets lack it (a mass change: plan first).

Product defect: TestLSClosedPipeEndsQuietlyUnlessSIGPIPEIgnored reproduced the diagnostic and exit 1 under default SIGPIPE on the dev box at coreutils 7f9dbe51. Source-history bisection and targeted tests at a5f14fc1 and its parent confirmed that a5f14fc1 introduced the default-SIGPIPE failure by reporting the sticky stdout error without checking for a closed pipe. Its parent silently discarded the write failure even with SIGPIPE ignored.


Fixed 2026-12-08 in coreutils (ls closed pipe 6ca421d4 lineage; ps Windows source and macOS CPU time 09fb024f lineage, rebased). Root causes in the commit messages: ls since a5f14fc1 (sticky writer did not classify a closed pipe); ps Windows since 85d8d430 (unsupported-platform stub); macOS CPU time not queried in 19b6077d. Tests and scripts/crossvet.sh pass. The broader sweep of other applets without the closed-pipe check is listed in the run, not changed.
