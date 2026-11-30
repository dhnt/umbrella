---
id: 4ce3d9cdfca1
kind: enhancement
title: S2 --check rejects type errors in mixed scripts
seq: 3377
status: todo
priority: p1
labels:
    - bashsharp
created: 2026-11-30T19:35:15.652804Z
sprint: 763
sprint_id: 288c42d1-18e0-5939-a2fd-6adb6ee3db6c
sprint_title: 'Bash# mixed mode: correct value or refusal, never source text'
---

## Outcome
`bashy --bashsharp --check` reports type errors in mixed scripts before anything runs.

## Reproducer
`bashy --bashsharp --check -c` on a script holding `var n int = "hello"`, `func add(a int, b int) int { return a + b }` with `r := add("x", 2)`, and `func g() int { return y + 1 }` (y undefined) exits 0 with no output. At run time the first two print BASHPP-EASSIGN-TYPE and a parameter diagnostic; a package-led unit rejects the same declaration with file:line:col before running.

## Acceptance
- The three cases exit non-zero under --check with line and column; nothing is executed.
- Runtime defaults are unchanged: without `set -e` a failing typed statement still sets $? and the script continues (shell failure default, kept on purpose).
- A script with no typed constructs checks exactly as before.

Narrow slice of Sprint 610 S3/S4 (1915e8fd337b, e6fec3f6ecb7).

Probe build: installed bashy dev 345f01d (2026-11-27), 150 commits behind bashy HEAD at filing. Probes ran as `bashy --bashsharp -c`.
Code inspected: Bash# docs, the delta grammar (sh/grammar) and Go delta table, plus runtime probes only. The evaluator source in sh/interp was NOT read.
First step: reproduce on current heads and record the root cause on this story before any fix. The cause may be one fallback path or several.
Change lands in the engine (sh), fixtures in bashsharp-tests/tests/go-delta, table in bashsharp/godelta/go-delta.tsv.
