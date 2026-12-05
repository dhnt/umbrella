---
id: d627fef623d3
kind: feature
title: 'K1: Team store, graft rule and the basic team verbs'
seq: 3597
status: todo
priority: p0
created: 2026-12-04T20:34:25.957909Z
sprint: 791
sprint_id: cf52e05a-7f96-5129-b0b6-75ef7318472f
sprint_title: 'Team: a codified chain of command (bashy team)'
---

Add the role record (label, reports_to, scope, holder, decides, budget, expires) and the verbs team chain, show, add, set, rm, assign and vacate. The spine conductor:N, steward, assistant, owner is fixed. Every write checks the graft rule. Acceptance: a role with no path to the steward, a cycle, and depth 7 are each refused; an agent adding a role above its own is refused; a custom role is addressable through bashy mb and has a role inbox; team show totals the optional point budgets. Code in yoke, mounted in bashy. Section 1 and 4 of the design. See docs/design-team-chain-of-command.md.

## Pre-start notes, 2026-12-04

First story; priority raised so the card points here. From the owner's rules of 2026-12-04 and from Sprint 794 (Riverside Bikes), which depends on this sprint: (1) Any agent, genie included, can hold the `steward` and the `assistant` seats, so a run with no person present still has a chain; in Sprint 794 genie holds each seat's steward seat as the director that starts a vendor harness. (2) Every team verb is also an MCP tool with the same name and arguments. (3) Every refusal names the cause and the fix an agent can run as written, and exits non-zero. (4) Windows native as well as macOS and Linux; use the tools bashy provisions, never a bare name from PATH.
