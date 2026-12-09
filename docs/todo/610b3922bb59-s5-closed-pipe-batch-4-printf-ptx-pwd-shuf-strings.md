---
id: 610b3922bb59
kind: bug
title: 'S5 closed-pipe batch 4: printf ptx pwd shuf strings stty tabs tac tail'
seq: 3874
status: done
priority: p1
labels:
    - coreutils
    - closed-pipe
created: 2026-12-09T07:04:04.338905Z
assignee: codex-gpt6-astra
sprint: 818
sprint_id: 2480a7d4-ec4e-5042-a1a7-4951a09c0c65
sprint_title: 'coreutils: quiet closed-pipe exits across applets'
closed: 2026-12-09T07:42:23.571686Z
closed_by: claude-opus5.5
---

Plan: docs/todo/bf1d2b5dc402 (## Plan). At each 'PROG: write error' site call tool.WriteFailure(rc, "PROG", err) (coreutils tool/pipe.go): a closed reader ends quietly with 0 unless rc.SIGPIPEIgnored; any other write error is reported unchanged. Add one package-local test per applet like TestPSClosedPipeEndsQuietlyUnlessSIGPIPEIgnored, using tool.ClosedPipeWriter{} as stdout: default SIGPIPE -> exit 0 and empty stderr; SIGPIPEIgnored -> 'PROG: write error' and exit 1. No other behaviour or message change. Gate: go test of the touched packages and scripts/crossvet.sh.
