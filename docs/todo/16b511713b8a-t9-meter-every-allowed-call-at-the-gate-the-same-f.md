---
id: 16b511713b8a
kind: feature
title: 'T9: Meter every allowed call at the gate, the same for every tool'
seq: 3579
status: wontfix
priority: p1
created: 2026-12-04T15:10:40.142887Z
sprint: 788
sprint_id: cf51fc2b-8a69-58da-9778-b40c49bab622
sprint_title: 'Tool as a service: one inbound gate (relation, mode, declared arguments)'
closed: 2026-12-06T08:47:45.166319Z
---

Every allowed call, for every tool alike, writes one signed usage record at the point of the check: caller reference, relation, tool, operation, units, and a request id so a retry is not counted twice. None for a refused call. The hosted side stores the records as an append-only ledger, sets no prices and moves no money; that part is filed in the hosted store and rides a release train. Depends on T2 and T6. See docs/sprint-788-master-execution-plan.md and docs/design-agent-identity-chain-taas.md.

## Closed, 2026-12-06

Closed wontfix, 2026-12-06: not required to support chat, meet or software shaping with a vendor's assistant as a person's primary interface (owner review of Sprint 788, same cut as Sprints 786 and 787; plan section 'Survey findings and rescope, 2026-12-06'). No work was done. The design and the owner's rulings stay in design-agent-identity-chain-taas.md and gating-model.md; refile from them when members calling an owner's tools is taken up as its own goal. Survey: the offer door already writes one usage record per request; other doors write an audit record.
