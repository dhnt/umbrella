---
id: b47a26aba43e
kind: test
title: 'T8: Prove the gate end to end with fakes on three systems'
seq: 3578
status: wontfix
priority: p1
created: 2026-12-04T15:05:15.240678Z
sprint: 788
sprint_id: cf51fc2b-8a69-58da-9778-b40c49bab622
sprint_title: 'Tool as a service: one inbound gate (relation, mode, declared arguments)'
closed: 2026-12-06T08:47:43.272332Z
---

Member read allowed, member change refused, non-member refused and cannot list, tool-to-tool does not borrow rights, undeclared argument refused, text meant as a command stays an argument. Windows, macOS and Linux, in minutes, no live account. Depends on T1 to T5 and T7. See docs/sprint-788-master-execution-plan.md and docs/design-agent-identity-chain-taas.md.

Added 2026-12-04: one case uses the room tool (join, read, post, and a commit that must be asked about) to show a meeting needs no handling of its own.

## Triage, 2026-12-04

Add one run of the shared Genie suite with the gate switch on, on the three systems, to show the vendor-assistant doors still work through the gate. Take the Windows host with bashy claim; Sprints 786 and 787 use the same host.

## Triage, 2026-12-04

Split with Sprint 789 C6: this story owns the access assertions on the room tool; C6 owns delivery and does not repeat them.

## Closed, 2026-12-06

Closed wontfix, 2026-12-06: not required to support chat, meet or software shaping with a vendor's assistant as a person's primary interface (owner review of Sprint 788, same cut as Sprints 786 and 787; plan section 'Survey findings and rescope, 2026-12-06'). No work was done. The design and the owner's rulings stay in design-agent-identity-chain-taas.md and gating-model.md; refile from them when members calling an owner's tools is taken up as its own goal. T2 as reduced carries its own table test.
