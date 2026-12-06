---
id: 3ca28648370d
kind: feature
title: 'T3: Route every inbound channel through the gate'
seq: 3573
status: wontfix
priority: p1
created: 2026-12-04T15:05:07.804284Z
sprint: 788
sprint_id: cf51fc2b-8a69-58da-9778-b40c49bab622
sprint_title: 'Tool as a service: one inbound gate (relation, mode, declared arguments)'
closed: 2026-12-06T08:47:35.437776Z
---

Hub relay and peer-direct arrive at the same check; a caller with no hub stamp has its relation looked up from the hub. Acceptance: test per channel with a fake hub; no inbound path reaches a tool without the check. Depends on T2. See docs/sprint-788-master-execution-plan.md and docs/design-agent-identity-chain-taas.md.

## Triage, 2026-12-04

The vendor-assistant doors are inbound channels too: the local server (bashy mcp serve) and calls relayed by the hosted gateway. List them in T0 and route them here like any other channel. Sprints 786 and 787 test those doors with the gate switch off; do not change their behaviour while the switch is off.

## Closed, 2026-12-06

Closed wontfix, 2026-12-06: not required to support chat, meet or software shaping with a vendor's assistant as a person's primary interface (owner review of Sprint 788, same cut as Sprints 786 and 787; plan section 'Survey findings and rescope, 2026-12-06'). No work was done. The design and the owner's rulings stay in design-agent-identity-chain-taas.md and gating-model.md; refile from them when members calling an owner's tools is taken up as its own goal. Survey: each channel checks for itself; T2 as reduced covers the doors that carry a caller's identity.
