---
id: 1a2629f8f716
kind: test
title: R9 New licensed POSIX run (Profile D) on the coreutils GA39 fix, parallel to the release
seq: 4013
status: done
priority: p1
labels:
    - posix
    - release
created: 2026-12-10T18:15:09.334553Z
assignee: claude-opus5.5-s832
sprint: 832
sprint_id: 4225137f-3c67-57cd-a679-1699688b4076
sprint_title: Fix all known bugs and cut bashy/outpost rc.50 + cloudbox train (no features)
closed: 2026-12-11T00:34:42.128994Z
closed_by: claude-opus5.5-s832
---

Owner 2026-12-10: run the new POSIX rerun in parallel with the bashy/outpost/cloudbox release, after the dev box disk prune (546792e4) is done. Full run = Profile D ONLY via profile-d-do.sh (pure Go; never Profile B for the full run). Candidate: the bashy commit carrying the 4a389561 fix (coreutils diff/grep/tty exit >1 on EPIPE with SIGPIPE ignored). Pass = no new blockers vs the s561 baseline by TP name and result code (GA39 diff TP44, grep TP141, tty TP11 now pass). Ask the owner's go before starting the run (no gate rerun without approval).

## Prior evidence (2026-12-10, Sprint 832 conductor)

The full Profile D rerun on rc.49 already ran overnight: arm profile-d-rc49sb-2c3d5b10 (bashy 2c3d5b10, sh 9b47c19e, coreutils 2daaaa06, harness 502ba9f), retrieve PASS: 117 sets, 9337 TPs, caps 0, failures 0, blockers 54 (s561: 58), manual 9; the three GA39 TPs (diff 44, grep 141, tty 11) are not in failed-tps.tsv. So GA39 is confirmed fixed under the licensed suite. R9 reruns Profile D on the rc.50 coreutils (4126e140 shared pipe handler + the sed/ps applet changes of this sprint) once those merge; it gates no release.

## Result (2026-12-10): targeted licensed Profile D rerun PASS — no new failures vs rc.49

Owner decision 2026-12-10: targeted run instead of the full 117 sets (the full run moves to the next certification milestone). Sets = the coreutils commands changed 2daaaa06 -> d00c23ef (cmp diff grep tty ps sed; shared tool/pipe.go) plus the heavy pipe users cat sort xargs: diff grep cmp tty cat sort xargs sed ps (742 TPs). sh unchanged (9b47c19e): no shell sets.

- Bundle: rebuilt on the gate host in the locked build image with the unchanged D-04(b) recipe (cu-cron-reference-rebuild.sh pin moved to d00c23ef); bash and bash.real byte-identical to the rc.49 bundle; coreutils c6cdebf3; sealed sut-manifest d4911559. Harness pin 31bafde7; approval (cloudbox dev) 44b5695b: harness 31bafde7, bashy 377ed1c4 (umbrella pin; rc.50 dda01aeb + main merges), sh 9b47c19e, coreutils d00c23ef, public umbrella 046c520b.
- Run: fresh ephemeral DigitalOcean host (s-2vcpu-4gb, frozen golden image), transfer approval + phase gate PASS, Profile D clean host PASS (102 commands: 92 Go, 10 shell, 0 external, 0 GNU prefixes), targeted arm profile-d-rc50t-377ed1c4 via scripts/profile-d-targeted.sh: 9/9 sets staged, 0 rejected, 0 skipped (~40 min). Host retired by exact ID after archived-evidence verification.
- Retrieve (--mode diagnostic, 9 sets / 742 TPs): PASS, observed 742, missing 0, caps 0, failures 0, blockers 7, non_execution 9; diagnostic-only evidence (never acceptance).
- Comparison with rc.49 full run profile-d-rc49sb-2c3d5b10 for the same 9 sets, by TP name and result code: 103 non-PASS records in both, identical (0 new, 0 fixed, 0 changed). GA39 diff 44, grep 141, tty 11: PASS. sed (parser change) unchanged.
