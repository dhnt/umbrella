---
id: 9d98f5bf537c
kind: bug
title: 'S7 closed-pipe hand-reviewed set: tee xargs find pax uuencode uudecode m4 ed mailx more'
seq: 3876
status: done
priority: p1
labels:
    - coreutils
    - closed-pipe
created: 2026-12-09T07:04:07.506331Z
assignee: muse-wonder
sprint: 818
sprint_id: 2480a7d4-ec4e-5042-a1a7-4951a09c0c65
sprint_title: 'coreutils: quiet closed-pipe exits across applets'
closed: 2026-12-09T07:44:02.167959Z
closed_by: claude-opus5.5
---

Each keeps its own documented semantics (tee --output-error/-p per the GNU manual; xargs/find exit status reflects children; pax/uu* archive integrity; m4/ed/mailx/more diagnostic streams). Decide per applet from its official documentation whether the closed-pipe rule applies, record the decision in the commit, test both cases. Plan: docs/todo/bf1d2b5dc402 (## Plan). At each 'PROG: write error' site call tool.WriteFailure(rc, "PROG", err) (coreutils tool/pipe.go): a closed reader ends quietly with 0 unless rc.SIGPIPEIgnored; any other write error is reported unchanged. Add one package-local test per applet like TestPSClosedPipeEndsQuietlyUnlessSIGPIPEIgnored, using tool.ClosedPipeWriter{} as stdout: default SIGPIPE -> exit 0 and empty stderr; SIGPIPEIgnored -> 'PROG: write error' and exit 1. No other behaviour or message change. Gate: go test of the touched packages and scripts/crossvet.sh.
