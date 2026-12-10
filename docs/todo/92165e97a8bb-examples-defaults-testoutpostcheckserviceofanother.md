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

Update 2026-12-09 (bashy 1d7bb26d, a Claude Code session): the same cause now fails every TestOutpostCheck subtest (missing, older_promotion_stamp, release_API_rate_limited, unstamped_older_build, boot_before_pairing, old_build_daemon_down, pair, satellite_unreachable, satellite_online): the first stdout line is 'bashy: this claude session is claude-... — others reach it with bashy mb send ...', then the expected bashy-outpost-check-v1 JSON. The rest of examples/defaults passes (go test -skip TestOutpostCheck). Classified environment-exposed product defect: the banner belongs on stderr or must be off when stdout is not a terminal.
