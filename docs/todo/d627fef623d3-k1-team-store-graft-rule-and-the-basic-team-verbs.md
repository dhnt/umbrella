---
id: d627fef623d3
kind: feature
title: 'K1: Team store, graft rule and the basic team verbs'
seq: 3597
status: todo
priority: p1
created: 2026-12-04T20:34:25.957909Z
sprint: 791
sprint_id: cf52e05a-7f96-5129-b0b6-75ef7318472f
sprint_title: 'Team: a codified chain of command (bashy team)'
---

Add the role record (label, reports_to, scope, holder, decides, budget, expires) and the verbs team chain, show, add, set, rm, assign and vacate. The spine conductor:N, steward, assistant, owner is fixed. Every write checks the graft rule. Acceptance: a role with no path to the steward, a cycle, and depth 7 are each refused; an agent adding a role above its own is refused; a custom role is addressable through bashy mb and has a role inbox; team show totals the optional point budgets. Code in yoke, mounted in bashy. Section 1 and 4 of the design. See docs/design-team-chain-of-command.md.
