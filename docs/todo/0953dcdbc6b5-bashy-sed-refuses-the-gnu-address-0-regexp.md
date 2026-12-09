---
id: 0953dcdbc6b5
kind: bug
title: bashy sed refuses the GNU address 0,/regexp/
seq: 3918
status: todo
priority: p0
labels:
    - coreutils
created: 2026-12-09T23:29:25.771608Z
---

Owner rule (agents are the customer): a legitimate GNU flag refused is p0. GNU sed documents '0,/regexp/' (first-match range that may end on line 1). Repro: printf 'a\nb\na\n' | bashy sed '0,/a/s//X/' exits 2 with 'Address 0 is not a positive line number'; GNU sed prints X, b, a. Sighting: an agent inserting a Go import after the first 'import (' line (sed -i '0,/^import (/s//import (\n\t"encoding/json"/' file.go) while extending the starter CLI tests, todo a85c5fce. Fix in the coreutils sed applet with a test of the documented behavior, including the empty-regex reuse inside s//.

POSIX (owner question, 2026-12-09): no conflict. POSIX line-number addresses are positive, so address 0 is invalid POSIX and no conforming script uses it; every POSIX-defined address keeps its behavior (1,/re/ still checks the end RE from line 2). GNU accepts 0,/re/ by default and refuses it under --posix or POSIXLY_CORRECT. Today bashy sed has neither strict switch. Acceptance: accept 0,/re/ by default; refuse it (error saying how to fix) under --posix and under POSIXLY_CORRECT; add --posix itself, a documented GNU sed flag, in the same fix, with a test per spelling against GNU's documented behavior. That keeps a strict conformance run that expects address 0 to be an error green.

Timing: the fix lands in coreutils (cmds/sed/internal/gosed). Owner board ruling: the coreutils pin in bashy is held until the rc.49 tag. Write and test the coreutils change now; bump bashy's coreutils pin only after rc.49 is tagged.
