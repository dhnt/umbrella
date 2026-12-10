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

## Prior evidence (2026-12-10, Sprint 832 conductor)

The full Profile D rerun on rc.49 already ran overnight: arm profile-d-rc49sb-2c3d5b10 (bashy 2c3d5b10, sh 9b47c19e, coreutils 2daaaa06, harness 502ba9f), retrieve PASS: 117 sets, 9337 TPs, caps 0, failures 0, blockers 54 (s561: 58), manual 9; the three GA39 TPs (diff 44, grep 141, tty 11) are not in failed-tps.tsv. So GA39 is confirmed fixed under the licensed suite. R9 reruns Profile D on the rc.50 coreutils (4126e140 shared pipe handler + the sed/ps applet changes of this sprint) once those merge; it gates no release.
