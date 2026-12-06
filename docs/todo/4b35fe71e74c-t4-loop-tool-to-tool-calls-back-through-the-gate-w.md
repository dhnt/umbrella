---
id: 4b35fe71e74c
kind: feature
title: 'T4: Loop tool-to-tool calls back through the gate with the original caller'
seq: 3574
status: wontfix
priority: p1
created: 2026-12-04T15:05:09.388928Z
sprint: 788
sprint_id: cf51fc2b-8a69-58da-9778-b40c49bab622
sprint_title: 'Tool as a service: one inbound gate (relation, mode, declared arguments)'
closed: 2026-12-06T08:47:37.251824Z
---

The shell carries the original caller; a tool cannot set it; a tool that runs arbitrary commands is owner-only and its mode cannot be widened. Acceptance: a member calling tool A that calls tool B gets the member's rights on B. Depends on T2. See docs/sprint-788-master-execution-plan.md and docs/design-agent-identity-chain-taas.md.

## Closed, 2026-12-06

Closed wontfix, 2026-12-06: not required to support chat, meet or software shaping with a vendor's assistant as a person's primary interface (owner review of Sprint 788, same cut as Sprints 786 and 787; plan section 'Survey findings and rescope, 2026-12-06'). No work was done. The design and the owner's rulings stay in design-agent-identity-chain-taas.md and gating-model.md; refile from them when members calling an owner's tools is taken up as its own goal. Survey: the caller is not re-checked on an inner call anywhere.
