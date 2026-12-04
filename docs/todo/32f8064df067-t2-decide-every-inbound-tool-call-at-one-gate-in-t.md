---
id: 32f8064df067
kind: feature
title: 'T2: Decide every inbound tool call at one gate in the bashy shell'
seq: 3572
status: todo
priority: p1
created: 2026-12-04T15:05:06.22098Z
sprint: 788
sprint_id: cf51fc2b-8a69-58da-9778-b40c49bab622
sprint_title: 'Tool as a service: one inbound gate (relation, mode, declared arguments)'
---

Relation from the stamp, mode against the call's declared effect, arguments against the tool's declaration; refuse by default with one next step. Acceptance: table test over owner, group, world against read, change, act; undeclared or mistyped argument refused. Depends on T1. See docs/sprint-788-master-execution-plan.md and docs/design-agent-identity-chain-taas.md.
