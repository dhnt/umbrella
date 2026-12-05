---
id: 4d682e725e20
kind: feature
title: 'K3: Timed climb and the final stop'
seq: 3599
status: todo
priority: p1
created: 2026-12-04T20:34:28.980262Z
sprint: 791
sprint_id: cf52e05a-7f96-5129-b0b6-75ef7318472f
sprint_title: 'Team: a codified chain of command (bashy team)'
---

An undecided request moves up one link when its hop deadline passes (urgent 15 minutes, normal 2 hours, low 8 hours, configurable). The check runs from existing heartbeats and from approve and inbox calls; no new daemon. While the assistant seat is vacant the final stop delivers to the person over bashy notify and the hosted approval path. Acceptance: with a fake clock an unanswered normal request climbs per deadline and reaches the notify route; the hop log records each move. Depends on K2. Section 2 of the design. See docs/design-team-chain-of-command.md.

## Pre-start notes, 2026-12-04

No change in scope. For tests: the climb is driven by a fake clock and every hop is answerable by an agent in the sandbox, so nothing in this story's test waits for a person.
