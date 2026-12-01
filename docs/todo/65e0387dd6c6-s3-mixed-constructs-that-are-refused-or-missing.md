---
id: 65e0387dd6c6
kind: bug
title: S3 Mixed constructs that are refused or missing
seq: 3378
status: done
priority: p2
labels:
    - bashsharp
created: 2026-11-30T19:35:15.953408Z
assignee: claude-fable5.2
sprint: 763
sprint_id: 288c42d1-18e0-5939-a2fd-6adb6ee3db6c
sprint_title: 'Bash# mixed mode: correct value or refusal, never source text'
closed: 2026-12-01T01:43:40.018443Z
closed_by: codex-gpt6.2-sol
---

## Outcome
The Go constructs a script author reaches for inside a typed function work in mixed text.

## Cases
- M10: a range loop in a typed function body is refused (`for condition must be a scalar expression`).
- M11: a union constraint `[T int | float64]` is a syntax error.
- Probe-found, not in the delta table: `return 0, errors.New("boom")` in a `(int, error)` function is a syntax error at the call (the M03 fixture covers only `return 1, nil`).
- Probe-found, not in the delta table: a spaced composite literal as a call argument, `sum([]int{1, 2, 3})`, is a syntax error.
- Probe-found, not in the delta table: a command substitution inside a call argument, `up("$(echo hi)")`, is a syntax error.
- Probe-found, not in the delta table: a conversion at the top level, `t := int(7) / 2`, is a syntax error.
- Probe-found, not in the delta table: `var n int = 7 / 2` is refused with "invalid var statement; use command var to invoke a shell command".

## Acceptance
- All seven work and have fixtures; malformed variants refuse with a position.
- The five probe-found cases get delta table rows.
- M09 (top-level Go if/for among shell commands) stays a refusal with its workaround; not fixed by adding lookahead.

Depends on S1. Supersedes Sprint 610 S7 (edc345bf78b8).

Probe build: installed bashy dev 345f01d (2026-11-27), 150 commits behind bashy HEAD at filing. Probes ran as `bashy --bashsharp -c`.
Code inspected: Bash# docs, the delta grammar (sh/grammar) and Go delta table, plus runtime probes only. The evaluator source in sh/interp was NOT read.
First step: reproduce on current heads and record the root cause on this story before any fix. The cause may be one fallback path or several.
Change lands in the engine (sh), fixtures in bashsharp-tests/tests/go-delta, table in bashsharp/godelta/go-delta.tsv.

## Root causes (recorded with the fix)

The seven cases are product defects in the engine's `syntax` package, one
fallback path per case; none reached the evaluator. They are listed in the
engine commit "bashpp: mixed Go constructs parse and evaluate instead of a
shell syntax error".

Final rework, two gaps found in review, both product defects in the evaluator:

- Tuple return operand order. `bashPPReturnTuple` bound every call of a
  result list in a first pass and read the plain values in a second, so in
  `return "$(cmd)", f(x)` the operand ran after the call and not at all when
  the call was refused. The list is now walked once in source order.
  Regressions: two unit cases (successful and refused call) that fail on the
  prior engine, and fixture M24.
- float64 instantiation of a union constraint. The type inferred for a
  constant argument was int, bool or else string, so `Max(2.5, 1.5)` inferred
  string and was refused as outside the union. A bare floating-point literal
  now infers float64. Fixture M11 calls the function for int and float64.

Still refused, expected as a refusal by test and fixture: an int constant
mixed with a float constant, `Max(2, 1.5)` (Go infers float64).

Found while probing, pre-existing on the S2 base, not part of this story:

- In mixed text `x := 2.5` stores and expands the exact rational (`$x` is
  `5/2`), and such a variable is refused as a float64 argument.
- `var f float64 = 2.5` at the top level is refused as "invalid var statement".
- The generic refusals (EGENERIC-INFER, EGENERIC-CONSTRAINT) carry no line
  prefix; their text is contracted to equal the lowering profile diagnostics.
