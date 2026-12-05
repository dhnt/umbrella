---
id: 6e978c0a81e4
kind: feature
title: 'K4: Reaper raises requests; scoped roles are cleaned up'
seq: 3600
status: done
priority: p1
created: 2026-12-04T20:34:30.532815Z
assignee: muse-wonder
sprint: 791
sprint_id: cf52e05a-7f96-5129-b0b6-75ef7318472f
sprint_title: 'Team: a codified chain of command (bashy team)'
closed: 2026-12-05T04:37:57.13656Z
closed_by: claude-opus5.5
---

When the weave reaper flags a run as needing attention it also raises a request at that run's parent link. Roles scoped to a sprint or a task are removed when the sprint or task closes. Acceptance: a flagged run yields exactly one pending request, not one per sweep; ending a sprint removes its sprint-scoped roles and leaves host roles. Depends on K2. Sections 1 and 3 of the design. See docs/design-team-chain-of-command.md.

## Pre-start notes, 2026-12-04

No change in scope. Sprint 794 does not depend on this story.

## Conductor brief, 2026-12-04 (claude-opus5.5)

Scope: **yoke only**, on top of K2. Runs beside K3; touch K3's climb code only
through its exported function if K3 has landed, else not at all.

- **Reaper raises a request:** where the reaper sets `NeedsSteward = true`
  (`pkg/weave/weave_reaper.go:306` and the sites in `weave_impl.go` ~5851),
  raise one chain-routed request (K2) at the run's parent link: the conductor
  of the run's sprint, else the steward. Kind `action`, a title naming the run
  and what it needs, `--ref run:<id>`. Use the existing idempotency key
  (`ask.NeedSpec.Key`, e.g. `weave-run:<repo>:<id>:needs-steward`) so a flagged
  run yields exactly one pending request, not one per sweep. Raising must
  never fail the sweep: log and continue.
- **Scoped roles end with their scope:** a role with `scope: sprint:N` is
  removed when sprint N ends; `scope: task:<todo id>` when that todo closes.
  Hook into the one guarded reclaim path the closing verbs already call
  (`pkg/weave/sprint_story_link.go` `reclaimOnTodoStoryClose`, and the
  `sprint end` path in `pkg/weave/weave_story_end_cleanup.go`), calling one
  `pkg/team` function; removal re-parents children as `team rm` does. Host
  roles stay.
- **Tests:** a flagged run swept three times yields one pending request at its
  conductor; ending sprint N removes `architect:N` and keeps a host role;
  closing a todo removes its task-scoped role. Run
  `go test ./pkg/team/... ./pkg/weave/ -run 'Reaper|Reclaim|Team'` only.
- Commit in yoke with the sprint trailers and your `Agent:` trailer; do not push.
