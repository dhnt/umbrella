---
id: 16b511713b8a
kind: feature
title: 'T9: Meter every allowed call at the gate, the same for every tool'
seq: 3579
status: todo
priority: p1
created: 2026-12-04T15:10:40.142887Z
sprint: 788
sprint_id: cf51fc2b-8a69-58da-9778-b40c49bab622
sprint_title: 'Tool as a service: one inbound gate (relation, mode, declared arguments)'
---

Every allowed call, for every tool alike, writes one signed usage record at the point of the check: caller reference, relation, tool, operation, units, and a request id so a retry is not counted twice. None for a refused call. The hosted side stores the records as an append-only ledger, sets no prices and moves no money; that part is filed in the hosted store and rides a release train. Depends on T2 and T6. See docs/sprint-788-master-execution-plan.md and docs/design-agent-identity-chain-taas.md.
