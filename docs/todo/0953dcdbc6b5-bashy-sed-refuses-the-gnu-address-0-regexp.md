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

Owner rule (agents are the customer): a legitimate GNU flag refused is p0. GNU sed documents '0,/regexp/' (first-match range that may end on line 1). Repro: printf 'a\nb\na\n' | bashy sed '0,/a/s//X/' exits 2 with 'Address 0 is not a positive line number'; GNU sed prints X, b, a. Sighting: an agent inserting a Go import after the first 'import (' line (sed -i '0,/^import (/s//import (\n\t"encoding\/json"/' file.go) while extending the starter CLI tests, todo a85c5fce. Fix in the coreutils sed applet with a test of the documented behavior, including the empty-regex reuse inside s//.
