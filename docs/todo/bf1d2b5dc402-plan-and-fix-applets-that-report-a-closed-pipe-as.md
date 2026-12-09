---
id: bf1d2b5dc402
kind: bug
title: 'Plan and fix: applets that report a closed pipe as a write error'
seq: 3853
status: done
priority: p2
labels:
    - applet
    - coreutils
created: 2026-12-08T18:00:15.034299Z
assignee: claude-opus5.5
sprint: 818
sprint_id: 2480a7d4-ec4e-5042-a1a7-4951a09c0c65
sprint_title: 'coreutils: quiet closed-pipe exits across applets'
closed: 2026-12-09T10:24:49.66306Z
closed_by: claude-opus5.5
---

Found 2026-12-08 (umbrella todo e3e8e209, fixed for ls; cat and ps already right). Applets that print 'write error' without tool.IsClosedPipeError (scan of coreutils main): basename chgrp chown cmp cut date df diff dirname du echo ed env expand file find fmt fold getconf grep head iconv id kill logname m4 mailx more nl od paste pax pr printf ptx pwd shuf strings stty tabs tac tail tee tput tty uname unexpand uudecode uuencode wc who xargs yes . Mass change in the POSIX-certified package: write the plan first (one shared helper vs per-applet edits, which applets must keep reporting, test per applet), review with the owner, then run the licensed POSIX gate after. Not in the 813/814/815 release.

## Plan (2026-12-08, for owner review before any code)

Facts: `tool.IsClosedPipeError` exists (coreutils `tool/pipe.go`). cat, ps and ls already end quietly with status 0 on a closed pipe unless SIGPIPE is ignored (`rc.SIGPIPEIgnored`), each with its own copy of the check. A scan finds 97 `write error` sites in 57 applets without it.

Approach: one shared helper, mechanical call-site edits.

1. `tool.WriteFailure(rc, prog, err) int`: a closed pipe with SIGPIPE not ignored returns 0 with nothing on stderr; otherwise it prints `PROG: write error: <tool.SysErr(err)>` and returns 1. cat, ps and ls move onto it with unchanged behaviour. A shared test helper provides a writer whose reader has closed.
2. Every listed applet's write-error site calls the helper. Non-pipe write errors (disk full, bad descriptor) keep reporting exactly as today.
3. Applets with their own documented semantics are edited by hand and reviewed one by one: tee (GNU `--output-error` / `-p`), xargs and find (exit status reflects children), pax and uuencode/uudecode (archive integrity), m4, ed, mailx and more (interactive or diagnostic streams).
4. A test per applet, the story's acceptance: closed reader gives exit 0 and empty stderr; SIGPIPE ignored gives `write error` and exit 1. Table-driven in each package.

Non-goals: no change to the exit-status contract beyond the closed-pipe case; no signal-style 141 exit (kept consistent with cat, ps and ls; GNU is killed by SIGPIPE and the shell reports 141, which is a separate question); no other message changes.

Stories, parallel after S1: S1 helper, cat/ps/ls migration and test helper (2 pts). S2 to S6 five batches of about 11 applets each, mechanical edits plus tests (3 pts each). S7 the hand-reviewed set in item 3 (3 pts). S8 crossvet, the CI ratchet and the pin cascade into yoke, ycode, outpost and bashy.

Gates: `go test` and `scripts/crossvet.sh` per story; the licensed POSIX gate runs once on the rc.49 freeze (with the 2026-12-08 fixes) on a larger droplet. Workers: codex, muse second. Rollback: revert the batch commits; the helper is additive.
