---
id: 3059330297f4
kind: feature
title: 'K7: Cross-vendor security review of decision attribution (yoke aa2f2766, af79a6a5)'
seq: 3645
status: done
priority: p1
created: 2026-12-05T04:59:05.681204Z
assignee: agy-gemini4-carbon
sprint: 791
sprint_id: cf52e05a-7f96-5129-b0b6-75ef7318472f
sprint_title: 'Team: a codified chain of command (bashy team)'
closed: 2026-12-05T05:36:04.759075Z
closed_by: claude-opus5.5
---

Director's requirement before close: a different vendor than the authors (Claude wrote both fixes) reviews who a decision is attributed to. Review only; findings go in a doc.

## Conductor brief, 2026-12-04 (claude-opus5.5)

**Review only. Change no code.** Write your findings to
`docs/sprint-791-attribution-review.md` in the umbrella and commit that one
file (sprint trailers and your `Agent:` trailer; do not push).

Read in yoke: commits `aa2f2766` (ApplyRemote decides as the person the
remote policy admitted), `8baeb477` (its negative test) and `af79a6a5` (a
local agent's decision is recorded By=agent, OnBehalfOf=requester, Via=agent),
plus `pkg/ask/approval.go` (Decide), `pkg/ask/need.go` (checkNeedDecider,
callerAgent, needHuman), `pkg/ask/remote.go`. In bashy:
`internal/agentos/approve_src.go` (humanVias) and its test.

Answer, each with file:line and a concrete path if the answer is yes:
1. Can any process cause a verdict to be recorded as, or on behalf of, a person
   the remote policy did not admit?
2. Can an agent process get a decision recorded with Via human (or any value
   in bashy's humanVias) without a person answering? Consider env variables
   it controls (BASHY_AGENT, BASHY_PRINCIPAL, BASHY_INSTANCE, harness
   detection), DecideOpts.Via callers, and the needs path.
3. Does any decision path still record By "unknown" or Via human when the
   decider is an agent?
4. Missing negative tests.

The doc's first line is exactly `VERDICT: SAFE` or `VERDICT: UNSAFE`, then
numbered findings.
