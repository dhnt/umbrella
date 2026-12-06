---
id: 09cb1ed176e9
kind: feature
title: 'T5: Cap what a tool''s subshell may do by the gate''s decision'
seq: 3575
status: wontfix
priority: p1
created: 2026-12-04T15:05:10.963014Z
sprint: 788
sprint_id: cf51fc2b-8a69-58da-9778-b40c49bab622
sprint_title: 'Tool as a service: one inbound gate (relation, mode, declared arguments)'
closed: 2026-12-06T08:47:39.154954Z
---

Use the effect classes commands already carry. Acceptance: a read-only caller cannot make a tool delete or overwrite; the known bypasses in docs/bashy-agent-permissions.md are covered or listed as open. Depends on T2. See docs/sprint-788-master-execution-plan.md and docs/design-agent-identity-chain-taas.md.

## Closed, 2026-12-06

Closed wontfix, 2026-12-06: not required to support chat, meet or software shaping with a vendor's assistant as a person's primary interface (owner review of Sprint 788, same cut as Sprints 786 and 787; plan section 'Survey findings and rescope, 2026-12-06'). No work was done. The design and the owner's rulings stay in design-agent-identity-chain-taas.md and gating-model.md; refile from them when members calling an owner's tools is taken up as its own goal. Survey: the cap is the server's allow set and does not depend on the caller.
