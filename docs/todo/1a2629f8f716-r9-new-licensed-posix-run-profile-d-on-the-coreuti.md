---
id: 1a2629f8f716
kind: test
title: R9 New licensed POSIX run (Profile D) on the coreutils GA39 fix, parallel to the release
seq: 4013
status: todo
priority: p1
labels:
    - posix
    - release
created: 2026-12-10T18:15:09.334553Z
sprint: 832
sprint_id: 4225137f-3c67-57cd-a679-1699688b4076
sprint_title: Fix all known bugs and cut bashy/outpost rc.50 + cloudbox train (no features)
---

Owner 2026-12-10: run the new POSIX rerun in parallel with the bashy/outpost/cloudbox release, after the dev box disk prune (546792e4) is done. Full run = Profile D ONLY via profile-d-do.sh (pure Go; never Profile B for the full run). Candidate: the bashy commit carrying the 4a389561 fix (coreutils diff/grep/tty exit >1 on EPIPE with SIGPIPE ignored). Pass = no new blockers vs the s561 baseline by TP name and result code (GA39 diff TP44, grep TP141, tty TP11 now pass). Ask the owner's go before starting the run (no gate rerun without approval).
