---
id: 5938223933fc
kind: feature
title: 'T7: Keep the chain of command above the tool mode'
seq: 3577
status: todo
priority: p1
created: 2026-12-04T15:05:13.841303Z
sprint: 788
sprint_id: cf51fc2b-8a69-58da-9778-b40c49bab622
sprint_title: 'Tool as a service: one inbound gate (relation, mode, declared arguments)'
---

A call with a non-delegable tag, or one the owner's policy says to ask about, becomes a pending approval bound to the exact request through the existing approval path. Acceptance: a world caller with full mode still cannot deploy, spend, delete or touch credentials without the person. Depends on T2. See docs/sprint-788-master-execution-plan.md and docs/design-agent-identity-chain-taas.md.

## Triage, 2026-12-04

This story owns the risky-effects rule that Sprints 783 and 785 left open and that M4 (786) and G4 (787) were each going to decide: destroy, spend, deploy and credential actions reach the person on the host's own approval channel, whatever the client or the mode says. M4 and G4 now point here.
