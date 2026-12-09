---
id: 9b4374b8cec8
kind: bug
title: 'S3 closed-pipe batch 2: du echo env expand file fmt fold getconf grep'
seq: 3872
status: done
priority: p1
labels:
    - coreutils
    - closed-pipe
created: 2026-12-09T07:04:01.181881Z
assignee: codex-gpt6.2-astra
sprint: 818
sprint_id: 2480a7d4-ec4e-5042-a1a7-4951a09c0c65
sprint_title: 'coreutils: quiet closed-pipe exits across applets'
closed: 2026-12-09T07:38:34.15398Z
closed_by: claude-opus5.5
---

Plan: docs/todo/bf1d2b5dc402 (## Plan). At each 'PROG: write error' site call tool.WriteFailure(rc, "PROG", err) (coreutils tool/pipe.go): a closed reader ends quietly with 0 unless rc.SIGPIPEIgnored; any other write error is reported unchanged. Add one package-local test per applet like TestPSClosedPipeEndsQuietlyUnlessSIGPIPEIgnored, using tool.ClosedPipeWriter{} as stdout: default SIGPIPE -> exit 0 and empty stderr; SIGPIPEIgnored -> 'PROG: write error' and exit 1. No other behaviour or message change. Gate: go test of the touched packages and scripts/crossvet.sh.
