---
id: 6e978c0a81e4
kind: feature
title: 'K4: Reaper raises requests; scoped roles are cleaned up'
seq: 3600
status: todo
priority: p1
created: 2026-12-04T20:34:30.532815Z
sprint: 791
sprint_id: cf52e05a-7f96-5129-b0b6-75ef7318472f
sprint_title: 'Team: a codified chain of command (bashy team)'
---

When the weave reaper flags a run as needing attention it also raises a request at that run's parent link. Roles scoped to a sprint or a task are removed when the sprint or task closes. Acceptance: a flagged run yields exactly one pending request, not one per sweep; ending a sprint removes its sprint-scoped roles and leaves host roles. Depends on K2. Sections 1 and 3 of the design. See docs/design-team-chain-of-command.md.

## Pre-start notes, 2026-12-04

No change in scope. Sprint 794 does not depend on this story.
