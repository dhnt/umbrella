---
id: 0953dcdbc6b5
kind: bug
title: bashy sed refuses the GNU address 0,/regexp/
seq: 3918
status: done
priority: p0
labels:
    - coreutils
created: 2026-12-09T23:29:25.771608Z
closed: 2026-12-10T02:11:12.051936Z
---

Owner rule (agents are the customer): a legitimate GNU flag refused is p0. GNU sed documents '0,/regexp/' (first-match range that may end on line 1). Repro: printf 'a\nb\na\n' | bashy sed '0,/a/s//X/' exits 2 with 'Address 0 is not a positive line number'; GNU sed prints X, b, a. Sighting: an agent inserting a Go import after the first 'import (' line while extending the starter CLI tests, todo a85c5fce.

FIXED in coreutils 1a27f5c9 (2026-12-09): 0,/re/ accepted (range active before line 1, never restarts; per file under -s and -i), second address 0 accepted (1,0p), any other address 0 refused with GNU's 'invalid usage of line address 0' plus the fix. Differential vs GNU sed 4.10 matches; TestSedZeroAddress and TestSedZeroAddressPerFile; full crossvet PASS.

REMAINING: reaches bashy only when bashy's coreutils pin moves, held until the rc.49 tag (owner board ruling). After rc.49: bump coreutils into bashy (and the umbrella gitlink), then close this todo.

POSIX (owner question, 2026-12-09): no conflict. POSIX line numbers are positive, so no conforming script uses address 0; every POSIX-defined address keeps its behavior (1,/re/ still tests the end RE from line 2). CORRECTION to the earlier note: measured on GNU sed 4.10, only --posix refuses 0,/re/; POSIXLY_CORRECT does NOT. --posix stays unsupported in bashy sed (loud unknown-flag error): GNU's --posix disables all GNU extensions, and coreutils rule 3 forbids a partial flag. A full --posix would be its own story.

Related gaps found while fixing (filed separately): first~step addresses (0~2p, 2~0p) unsupported; an empty RE (//) is resolved at parse time, where GNU resolves it at run time (1,/a/s//X/: GNU 'no previous regular expression', bashy substitutes).

CLOSED 2026-12-09: bashy pins coreutils 2daaaa06 (rc.49 C5 bump by the rc.49 conductor, umbrella c87f0f2c5), which contains the fix 1a27f5c9 (git merge-base --is-ancestor). Nothing else to move.
