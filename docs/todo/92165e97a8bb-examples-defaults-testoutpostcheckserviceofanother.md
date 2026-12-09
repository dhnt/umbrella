---
id: 92165e97a8bb
kind: bug
title: 'examples/defaults TestOutpostCheckServiceOfAnotherUser fails inside a Claude Code session: the session banner lands in the JSON the test parses'
seq: 3908
status: todo
priority: p2
labels:
    - test
created: 2026-12-09T20:57:49.992641Z
---

Seen 2026-12-09 on the dev box at bashy origin/main 031f8eac (and on branch artisan-starter, unchanged code). All four subtests fail at outpost_check_test.go:445 with 'invalid character b looking for beginning of value'; the parsed output starts with the line 'bashy: this claude session is claude-<id> — others reach it with bashy mb send ...', then the expected bashy-outpost-check-v1 JSON. Cause (classified: environment exposes a product gap): the session-identity banner the installed bashy prints in a Claude Code session reaches the stdout of a --json command. Fix where it lives: the banner belongs on stderr (or is suppressed for --json/non-tty output), not in the test. Not investigated further; the rest of examples/defaults passes.
