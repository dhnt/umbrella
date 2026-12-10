---
id: 7e546afb7256
kind: bug
title: 'L1: a fixed bug that comes back reopens its todo and is routed again'
seq: 3950
status: done
priority: p1
labels:
    - feedback-loop
created: 2026-12-10T10:04:59.754493Z
assignee: claude-opus5.5-s825
sprint: 825
sprint_id: db8acbb8-acb0-53fe-9987-9e5bcd1f71c0
sprint_title: 'Feedback loop links: recurrence reopens, precedent before asking, one intake path, loop measures'
closed: 2026-12-10T11:12:45.055763Z
closed_by: claude-opus5.5-s825
---

Plan: docs/sprint-825-master-execution-plan.md (L1). Design: docs/design-autonomous-feedback-loop.md, disconnect 1.

Problem (read from the code, 2026-12-09): yoke pkg/issue/intake.go `file` finds an existing todo by signature and only rewrites its "seen N times" line, whatever the todo's status. bashy internal/agentos/issue_route.go `routeFiledIssue` returns early when `!filed.Created`. So a bug that recurs after its todo was closed stays closed, and nobody is told: the loud signal is lost at the moment a fix has failed.

Change:
- issue.File: when the matching todo is closed (done, wontfix or resolved), set it back to todo, add one line "recurred after it was closed (was STATUS) at TIME", raise priority one step (p3->p2->p1->p0, p0 stays), and report it as Filed{Reopened: true}.
- routeFiledIssue routes a reopened item like a new one (Created || Reopened).
- An open item that repeats keeps today's behaviour (count only).

Acceptance:
- unit (yoke pkg/issue): closed + repeat -> reopened, line added, priority raised, Reopened true; open + repeat -> count only; wontfix + repeat -> reopened.
- unit (bashy agentos): a reopened item raises a triage request; a plain repeat does not.
- go test for pkg/issue and the agentos issue tests; crossvet for yoke.
