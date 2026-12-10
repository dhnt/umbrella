---
id: 56578f91c701
kind: task
title: S12 autonomous feedback loop on by default for starters (intake+triage for producer and consumer; verified fix candidates to owner as decisions; L1+L8 first)
seq: 3949
status: done
created: 2026-12-10T10:00:05.29597Z
assignee: claude-opus5.5
sprint: 824
sprint_id: e0b567b5-d34e-520a-b642-1977fc50ad6a
sprint_title: Starter apps aligned with the dhnt UX model (contracts, verbs, perspective, on-the-fly view, chain of command)
closed: 2026-12-10T11:34:48.288363Z
closed_by: claude-opus5.5
---

Owner decision 2026-12-10 (recommended option). Default on: capture+triage of errors and feedback from producers and consumers into the owner's app queue (redacted, signature-deduped, visible opt-out for the consumer). Consumers never change the shared app; their own view only. Producer: runtime error -> repair candidate verified by the app's conform contract + shape-lint -> S7 decision to the owner (recommend apply, default by deadline); auto-apply only as owner opt-in (autonomy level or owner rule). Prereqs in this story: L1 (recurring signature reopens closed todo, priority up) and L8 (loop measures) from docs/design-autonomous-feedback-loop.md. L2/L3/L6 follow-up sprint.
