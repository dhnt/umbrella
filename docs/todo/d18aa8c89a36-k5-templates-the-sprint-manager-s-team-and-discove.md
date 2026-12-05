---
id: d18aa8c89a36
kind: feature
title: 'K5: Templates, the sprint manager''s team, and discovery'
seq: 3601
status: todo
priority: p1
created: 2026-12-04T20:34:32.095072Z
sprint: 791
sprint_id: cf52e05a-7f96-5129-b0b6-75ef7318472f
sprint_title: 'Team: a codified chain of command (bashy team)'
---

Add team apply, save and templates with YAML templates and one shipped starter (webapp: architect, ux-designer, code-reviewer). bashy inspect context and the bashy skill show the caller's chain; one kb page points at the verb. Acceptance: the conductor of a sprint runs team apply webapp scoped to its own sprint and the roles appear under its conductor seat with budgets totalled by team show; the same call for another sprint is refused; inspect context lists the chain with live holders; the sandbox end-to-end test with a fake user in the design's Acceptance section passes. Depends on K1 to K4. Sections 4 and 5 of the design. See docs/design-team-chain-of-command.md.

## Pre-start notes, 2026-12-04

Sprint 794 needs the discovery part of this story before the rest: `bashy inspect context` and the bashy skill show the caller's chain, with the one line that a blocking question goes to `bashy approve request` and not to the console. Do discovery first; templates and the sprint manager's team follow. A harness that the steward starts must be given that line with its task, since it will not go looking; say where that text comes from so Sprint 794's director (its story R6) uses the same words.
