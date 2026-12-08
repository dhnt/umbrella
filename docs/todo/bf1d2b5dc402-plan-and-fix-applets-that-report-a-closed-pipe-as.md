---
id: bf1d2b5dc402
kind: bug
title: 'Plan and fix: applets that report a closed pipe as a write error'
seq: 3853
status: todo
priority: p2
labels:
    - applet
    - coreutils
created: 2026-12-08T18:00:15.034299Z
sprint: 818
sprint_id: 2480a7d4-ec4e-5042-a1a7-4951a09c0c65
sprint_title: 'coreutils: quiet closed-pipe exits across applets'
---

Found 2026-12-08 (umbrella todo e3e8e209, fixed for ls; cat and ps already right). Applets that print 'write error' without tool.IsClosedPipeError (scan of coreutils main): basename chgrp chown cmp cut date df diff dirname du echo ed env expand file find fmt fold getconf grep head iconv id kill logname m4 mailx more nl od paste pax pr printf ptx pwd shuf strings stty tabs tac tail tee tput tty uname unexpand uudecode uuencode wc who xargs yes . Mass change in the POSIX-certified package: write the plan first (one shared helper vs per-applet edits, which applets must keep reporting, test per applet), review with the owner, then run the licensed POSIX gate after. Not in the 813/814/815 release.
