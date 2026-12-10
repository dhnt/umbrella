---
id: 4a3895610e04
kind: bug
title: 'coreutils: write error with SIGPIPE ignored exits 1 in diff/grep/tty (POSIX GA39 needs >1), regression from 818 closed-pipe'
seq: 3926
status: done
priority: p0
labels:
    - release
    - posix
created: 2026-12-10T00:57:47.951376Z
assignee: claude-opus5.5-s832
sprint: 832
sprint_id: 4225137f-3c67-57cd-a679-1699688b4076
sprint_title: Fix all known bugs and cut bashy/outpost rc.50 + cloudbox train (no features)
closed: 2026-12-10T18:43:10.641362Z
closed_by: claude-opus5.5-s832
---

Found by the rc.49 full Profile D licensed run (bashy cd12913b, coreutils 7b202670): three new FAILs against the s561 baseline (coreutils 211789fa), all assertion GA39 "an error causes a diagnostic on stderr and exit status >1": diff TP 44, grep TP 141, tty TP 11. All other blockers are identical to s561; 4 more TPs were fixed.

Test: the utility runs with SIGPIPE ignored (`trap "" PIPE`) and its stdout feeding a closed pipe, so its write fails with EPIPE.

Reproduced on the run host: diff, grep and cat exit 1 with "PROG: write error: ... broken pipe"; sort exits 2. For diff, grep and cmp, status 1 means "differences" / "no match", and for tty it means "not a tty", so POSIX requires >1 on error.

Root cause (product defect): Sprint 818 closed-pipe work (b4d609ea "Honor SIGPIPE disposition on applet output failures", then the batch merges c2b37d13 grep, a7a2361a tty and the diff batch) routed every applet through tool.WriteFailure, which returns 1 for a write error. That is correct for most applets but wrong where status 1 carries meaning.

Fix (small, coreutils): give WriteFailure the applet's error status. Use 2 for diff, grep and cmp, and 3 for tty (the GNU write-error status, already documented in cmds/tty/tty.go), with a unit test per applet using tool.ClosedPipeWriter plus SIGPIPEIgnored. Also audit the other WriteFailure callers for a meaningful status 1 (xargs and test-like applets).

Side finding: `seq` exits 0 on EPIPE with SIGPIPE ignored. seq is not in the POSIX set, so this is a separate p2.
