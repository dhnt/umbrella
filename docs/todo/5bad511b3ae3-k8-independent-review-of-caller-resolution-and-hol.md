---
id: 5bad511b3ae3
kind: feature
title: 'K8: Independent review of caller resolution and holder matching (yoke c5cf6343)'
seq: 3659
status: done
priority: p1
created: 2026-12-05T06:44:13.034561Z
assignee: agy-gemini4-carbon
sprint: 791
sprint_id: cf52e05a-7f96-5129-b0b6-75ef7318472f
sprint_title: 'Team: a codified chain of command (bashy team)'
closed: 2026-12-05T07:24:27.153047Z
closed_by: claude-opus5.5
---

Director's requirement before close: the same independent reviewer reads the final state of two fixes. Review only; findings go in a doc that the conductor keeps with the sprint evidence.

## Conductor brief, 2026-12-04 (claude-opus5.5)

**Review only. Change no code.** Write your findings to
`docs/sprint-791-k8-review.md` in the umbrella and commit that one file (sprint
trailers and your `Agent:` trailer; do not push). The first line is exactly
`VERDICT: SAFE` or `VERDICT: UNSAFE`, then numbered findings with file:line.

Read in yoke at c5cf6343: `pkg/principal/caller.go` (ResolveCaller), its use in
`pkg/ask/need.go` (callerAgent) and `pkg/team/command.go` (currentCaller), and
the holder match in `pkg/team/chain.go` (heldBy) and `pkg/team/route.go`
(matchesCaller), with their tests (`pkg/team/identity_test.go`,
`pkg/ask/identity_test.go`). In ycode at 476d6ff:
`internal/harness/bashy/executor.go` environment().

Answer:
1. Do pkg/ask and pkg/team now resolve every combination of the identity
   variables to the same caller (agent or person, and which)? Name any
   combination where they still differ.
2. Can a caller that is not the holder of an agent-held link satisfy it (by
   name, by kind, by instance)? Can an agent satisfy the owner link?
3. Does genie's tool shell now always carry an agent identity, and can a
   value genie inherited or a harness config override it?
4. Out of scope, do not report as findings: that a process with no agent
   signal is taken as the person (a known design question).
