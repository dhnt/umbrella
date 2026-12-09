---
id: 03ee423bd812
kind: bug
title: 'S2 closed-pipe batch 1: basename chgrp chown cmp cut date df diff dirname'
seq: 3871
status: done
priority: p1
labels:
    - coreutils
    - closed-pipe
created: 2026-12-09T07:03:59.739756Z
assignee: codex-gpt6.2-sol
sprint: 818
sprint_id: 2480a7d4-ec4e-5042-a1a7-4951a09c0c65
sprint_title: 'coreutils: quiet closed-pipe exits across applets'
closed: 2026-12-09T07:34:15.822947Z
closed_by: claude-opus5.5
---

Plan: docs/todo/bf1d2b5dc402 (## Plan). At each 'PROG: write error' site call tool.WriteFailure(rc, "PROG", err) (coreutils tool/pipe.go): a closed reader ends quietly with 0 unless rc.SIGPIPEIgnored; any other write error is reported unchanged. Add one package-local test per applet like TestPSClosedPipeEndsQuietlyUnlessSIGPIPEIgnored, using tool.ClosedPipeWriter{} as stdout: default SIGPIPE -> exit 0 and empty stderr; SIGPIPEIgnored -> 'PROG: write error' and exit 1. No other behaviour or message change. Gate: go test of the touched packages and scripts/crossvet.sh.
