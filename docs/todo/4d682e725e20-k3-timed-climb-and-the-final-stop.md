---
id: 4d682e725e20
kind: feature
title: 'K3: Timed climb and the final stop'
seq: 3599
status: done
priority: p1
created: 2026-12-04T20:34:28.980262Z
assignee: codex-9b722181
sprint: 791
sprint_id: cf52e05a-7f96-5129-b0b6-75ef7318472f
sprint_title: 'Team: a codified chain of command (bashy team)'
closed: 2026-12-05T04:37:52.053946Z
closed_by: claude-opus5.5
---

An undecided request moves up one link when its hop deadline passes (urgent 15 minutes, normal 2 hours, low 8 hours, configurable). The check runs from existing heartbeats and from approve and inbox calls; no new daemon. While the assistant seat is vacant the final stop delivers to the person over bashy notify and the hosted approval path. Acceptance: with a fake clock an unanswered normal request climbs per deadline and reaches the notify route; the hop log records each move. Depends on K2. Section 2 of the design. See docs/design-team-chain-of-command.md.

## Pre-start notes, 2026-12-04

No change in scope. For tests: the climb is driven by a fake clock and every hop is answerable by an agent in the sandbox, so nothing in this story's test waits for a person.

## Conductor brief, 2026-12-04 (claude-opus5.5)

Scope: **yoke only**, on top of K2 (the chain route, the request's chain,
current link and hop log). Read K2's merged code first; do not redesign it.

- **Deadlines** per hop by urgency: urgent 15m, normal 2h, low 8h. Configurable
  in one place (a small YAML or JSON under the bashy home read by `pkg/team`,
  or env vars; pick the one existing convention you find, and name it in the
  help). Set the request's next-climb time when it lands on a link.
- **Climb** = one function in `pkg/team` that, for every pending chain-routed
  request past its next-climb time, moves it up one link (skipping vacant or
  lapsed seats exactly as K2 does), appends a hop (`why: climbed-timeout`) and
  sets the next deadline. Idempotent and safe under concurrent callers (use
  the approvals store lock).
- **Triggers, no daemon:** call it from `bashy approve` (list/show/wait/request)
  and `bashy inbox`, and from the steward heartbeat and the weave reaper sweep
  (find where they run; `pkg/weave/weave_reaper.go`). Each trigger is one line.
- **Final stop:** at `assistant`, if the seat is vacant (or the tag is not
  allowed per K2), the request goes to the person over the existing human
  route (`bashy notify` / hosted approval path that `RaiseNeed` already uses
  for the human). A request at the person does not climb further.
- **Tests:** a fake clock (inject `now`); an unanswered normal request climbs
  custom role → conductor → steward → assistant (vacant) → person, each move in
  the hop log with its reason; a second climb call at the same time does
  nothing; an urgent one climbs after 15m, not before. Run
  `go test ./pkg/team/... ./pkg/ask/... ./pkg/weave/ -run 'Reaper|Climb'`.
- Commit in yoke with the sprint trailers and your `Agent:` trailer; do not push.
