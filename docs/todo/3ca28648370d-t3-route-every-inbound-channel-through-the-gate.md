---
id: 3ca28648370d
kind: feature
title: 'T3: Route every inbound channel through the gate'
seq: 3573
status: todo
priority: p1
created: 2026-12-04T15:05:07.804284Z
sprint: 788
sprint_id: cf51fc2b-8a69-58da-9778-b40c49bab622
sprint_title: 'Tool as a service: one inbound gate (relation, mode, declared arguments)'
---

Hub relay and peer-direct arrive at the same check; a caller with no hub stamp has its relation looked up from the hub. Acceptance: test per channel with a fake hub; no inbound path reaches a tool without the check. Depends on T2. See docs/sprint-788-master-execution-plan.md and docs/design-agent-identity-chain-taas.md.

## Triage, 2026-12-04

The vendor-assistant doors are inbound channels too: the local server (bashy mcp serve) and calls relayed by the hosted gateway. List them in T0 and route them here like any other channel. Sprints 786 and 787 test those doors with the gate switch off; do not change their behaviour while the switch is off.
