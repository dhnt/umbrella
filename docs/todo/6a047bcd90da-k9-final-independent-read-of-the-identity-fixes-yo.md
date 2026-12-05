---
id: 6a047bcd90da
kind: feature
title: 'K9: Final independent read of the identity fixes (yoke aa7ab5da, ycode 123a4ad)'
seq: 3667
status: done
priority: p1
created: 2026-12-05T07:24:45.013016Z
assignee: agy-gemini4-carbon
sprint: 791
sprint_id: cf52e05a-7f96-5129-b0b6-75ef7318472f
sprint_title: 'Team: a codified chain of command (bashy team)'
closed: 2026-12-05T08:20:28.898833Z
closed_by: claude-opus5.5
---

Director's stop rule: one more read by the same reviewer; the conductor classifies each finding (falsifies a sprint claim: blocks; further instance of the owner's design question: follow-up). Review only.

## Conductor brief, 2026-12-04 (claude-opus5.5)

**Review only. Change no code.** Write `docs/sprint-791-k9-review.md` in the
umbrella and commit that one file (sprint trailers and your `Agent:` trailer;
do not push). First line exactly `VERDICT: SAFE` or `VERDICT: UNSAFE`, then
numbered findings with file:line.

Read yoke at aa7ab5da and ycode at 123a4ad: `pkg/principal/caller.go`,
`instance.go`; `pkg/team/command.go` (currentCaller, reads and writes),
`chain.go` (heldBy, heldByAgentNamed, callerRole, the spine's steward
decisions), `route.go` (requestGraph, matchesCaller); `pkg/ask/need.go`
(callerAgent, decisions); ycode `internal/harness/bashy/executor.go`
(identityEnv, environment); and their tests.

Check exactly these claims, each true or false with a concrete path if false:
1. pkg/ask and pkg/team (read and write paths) resolve every combination of the
   agent-identity variables to the same agent or instance.
2. A link held by an agent is satisfied only by an agent caller; the owner link
   only by the person; an instance-held link only by that instance.
3. The person's delegation is a link's decides scope only while the agent it
   names holds that link (or fills it when vacant).
4. Every bashy tool shell carries exactly one BASHY_AGENT, and no identity
   variable named in a harness config is forwarded, in any letter case.
Known and out of scope (do not report): identity taken from environment
variables at all; a child using an agent identity its launcher inherited;
person-name spellings; whether a link above the current one must also cover
the request.
