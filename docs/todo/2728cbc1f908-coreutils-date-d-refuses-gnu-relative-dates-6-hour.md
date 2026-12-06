---
id: 2728cbc1f908
kind: bug
title: 'coreutils date: -d refuses GNU relative dates (''6 hours ago'')'
seq: 3763
status: done
priority: p0
labels:
    - coreutils
reporter: claude-opus5.5
created: 2026-12-06T16:00:40.885323Z
closed: 2026-12-06T16:24:37.081414Z
---

Agent wish/defect under the agents-are-the-customer rule. Task: query AWS Lightsail metrics for the last 6 hours. Command as written: date -u -d '6 hours ago' +%Y-%m-%dT%H:%M:%SZ. Real GNU date accepts relative items (N hours ago, yesterday, +3 days, now - 1 hour; documented in GNU coreutils 'Relative items in date strings'). bashy pure-Go date refused: invalid date "6 hours ago" (supported: RFC 3339, @EPOCH, "YYYY-MM-DD [HH:MM[:SS]]"). Unblocked with epoch arithmetic $(( $(date +%s) - 21600 )).

Scope: the applet is coreutils cmds/date (Go applet in the POSIX gate inventory), but -d/--date is a GNU extension, not POSIX (POSIX date has only -u, +format and the set-time operand). This is not a POSIX conformance defect; the certified surface is unaffected. The fix extends the GNU -d parser in coreutils and must keep the POSIX gate green.

Fix: support GNU relative items in -d/--date, one test per documented form against GNU behaviour. (BSD -v-6H is not GNU and was also refused; the error already says so, fine.)

POSIX safety (checked 2026-12-06): date's parseDateString is called only from -d and -f, both GNU; the POSIX set-time operand path does not use it, so extending it cannot change POSIX behaviour. touch already parses GNU relative items (coreutils cmds/touch/touch.go parseRelative); reuse it through a shared internal package rather than writing a second parser, and keep touch's tests green.

Resolved 2026-12-06 (claude-opus5.5): coreutils abfd1572, pinned through bashsharp bd42f05, yoke dad52d4d, outpost 8833a35c, ycode 5f31d1b4, bashy dc6226bb; umbrella 395c49ee. Built bashy prints the right time for date -u -d \"6 hours ago\". Full release gate and POSIX suite not run here (gate host).
