---
id: 9b9493441361
kind: task
title: 'R2d: the gate seats each seat''s steward live, as a circle does, before the director''s pass'
seq: 3663
status: done
priority: p1
created: 2026-12-05T07:17:16.333325Z
assignee: codex-gpt6-astra
sprint: 794
sprint_id: c6c603c6-6f3e-5660-9443-ccf80abfb72e
sprint_title: 'Riverside Bikes: shaping with three real agents from public specs, and a genie-driven workflow gate'
closed: 2026-12-05T07:32:58.079984Z
closed_by: claude-opus5.5
---

Gate setup update after R6i. At the landing heads (bashy origin/s794-bashy-land 2852cf7a, yoke origin/s794-r6-final 9354e7ae, other siblings at umbrella main) the gate fails at dispatch_zero_model: 'director: [not-steward] caller does not hold the steward link: caller="" configured="owner-genie" live_holder="" liveness=vacant'. Root cause (manager): a test-fixture defect. R6i (reviewed, DISPATCH SAFE) requires the pass's caller to be the agent that holds the seat's LIVE steward seat and equals the director's configured identity; the gate's setup predates R6i and never seats a steward, and runs director-pass without a resolvable agent identity.

Fix in the gate only (bashy tests/starter-gate-e2e), as production would: in each seat home whose director runs, the director's identity claims the steward seat so it is live (the shipped steward verbs; read bashy steward claim --help), and director-pass runs as that agent (the process's agent identity resolvable by the principal resolver). Also add an entry case: with the seat vacant, the pass is refused with [not-steward] and nothing is recorded or started.
Do not change product code. Do not put any identity into the controlled model's tool commands (approval_by_genie must pass because genie's tool shell carries genie's identity, with that fixture unchanged).

Venue: the workspace is an umbrella clone; check out bashy origin/s794-bashy-land and yoke origin/s794-r6-final and use the umbrella go.work and the provisioned go. Done when the gate passes natively via its dag (all cases, including approval_by_genie and the four negatives at their intended cases). Commit on a bashy branch on top of 2852cf7a; do not push; do not touch umbrella pins or kb. Go only.

## Manager, 2026-12-05: scope change (no workaround for a product gap)

The steward loop runs the director pass without the steward's identity (a
product gap, fixed by R6k). The gate must NOT set BASHY_AGENT or any identity
for the pass itself: drive the pass as production does (start the shipped
steward loop with the director's identity as the agent, or call the same helper
the loop uses). Add the vacant-seat refusal case. The gate may stay red at
dispatch_zero_model until R6k lands; report it, do not work around it.
