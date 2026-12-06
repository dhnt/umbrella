---
id: cad13d1afd85
kind: feature
title: 'T1: Give a registered tool a mode by owner, group and world'
seq: 3571
status: wontfix
priority: p1
created: 2026-12-04T15:05:04.342878Z
sprint: 788
sprint_id: cf51fc2b-8a69-58da-9778-b40c49bab622
sprint_title: 'Tool as a service: one inbound gate (relation, mode, declared arguments)'
closed: 2026-12-06T08:47:33.109331Z
---

Owner-only by default; group is one or more circles; set and shown through the existing tool and share verbs; existing shares keep working as group read and act. Acceptance: unit tests; mode is data. Depends on T0. See docs/sprint-788-master-execution-plan.md and docs/design-agent-identity-chain-taas.md.

Added 2026-12-04: the mode attaches to the entity acted on, so one tool serving many rooms can scope each room.

Owner 2026-12-04, replaces the note above: a container and what it contains are a directory and its files along the entity relative-path name; each node has its own mode; file-system rules unchanged (on a container r lists, w adds or removes, x passes through; an entry is reached only with x on every container above it; no inheritance; a new entry is owner-only by default).

## Closed, 2026-12-06

Closed wontfix, 2026-12-06: not required to support chat, meet or software shaping with a vendor's assistant as a person's primary interface (owner review of Sprint 788, same cut as Sprints 786 and 787; plan section 'Survey findings and rescope, 2026-12-06'). No work was done. The design and the owner's rulings stay in design-agent-identity-chain-taas.md and gating-model.md; refile from them when members calling an owner's tools is taken up as its own goal. Survey: a share admits or does not; only shaped apps have scopes.
