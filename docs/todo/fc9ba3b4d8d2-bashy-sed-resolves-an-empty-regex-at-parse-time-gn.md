---
id: fc9ba3b4d8d2
kind: bug
title: bashy sed resolves an empty regex (//) at parse time; GNU and POSIX use the last regex applied at run time
seq: 3920
status: todo
priority: p2
labels:
    - coreutils
created: 2026-12-09T23:48:32.715107Z
---

Pre-existing, found while fixing todo 0953dcdb (not changed there). printf 'a\nb\na\n' | sed '1,/a/s//X/': GNU sed 4.10 fails with 'no previous regular expression' (on line 1 the range's /a/ has not been applied yet), bashy sed prints X, b, X because parse.go's lastRE remembers the address regex while compiling. POSIX: an empty RE is 'the last RE used in the last command applied'. Decide against POSIX.1-2016 (sed is in the certification set): resolve // at run time to the last regex actually matched, with tests for address ranges, s//, and the no-previous error. Classify as product defect; check the licensed sed TPs before and after.
