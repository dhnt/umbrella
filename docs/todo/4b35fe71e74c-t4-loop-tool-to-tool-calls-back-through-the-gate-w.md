---
id: 4b35fe71e74c
kind: feature
title: 'T4: Loop tool-to-tool calls back through the gate with the original caller'
seq: 3574
status: todo
priority: p1
created: 2026-12-04T15:05:09.388928Z
sprint: 788
sprint_id: cf51fc2b-8a69-58da-9778-b40c49bab622
sprint_title: 'Tool as a service: one inbound gate (relation, mode, declared arguments)'
---

The shell carries the original caller; a tool cannot set it; a tool that runs arbitrary commands is owner-only and its mode cannot be widened. Acceptance: a member calling tool A that calls tool B gets the member's rights on B. Depends on T2. See docs/sprint-788-master-execution-plan.md and docs/design-agent-identity-chain-taas.md.
