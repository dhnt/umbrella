---
id: ee81c2d0062e
kind: feature
title: 'L3: every decision is written back as a reusable rule candidate; repeats are promoted'
seq: 3952
status: done
priority: p1
labels:
    - feedback-loop
created: 2026-12-10T10:05:04.049582Z
assignee: claude-opus5.5-s825
sprint: 825
sprint_id: db8acbb8-acb0-53fe-9987-9e5bcd1f71c0
sprint_title: 'Feedback loop links: recurrence reopens, precedent before asking, one intake path, loop measures'
closed: 2026-12-10T11:01:42.392168Z
closed_by: claude-opus5.5-s825
---

Plan: docs/sprint-825-master-execution-plan.md (L3). Design: disconnect 2.

Problem: ask-route can draft a candidate rule from a person's answer, but only through `ask-route answer`, and `accept-rule` is a manual step. Approval and triage decisions made through `bashy ask`/`approve` are never drafted as rules.

Change:
- When a request is decided (by a person or an agent), write the decision with its key and sources (already done) and draft a candidate rule page in the ask-route format (status: candidate).
- Promote automatically when the same key has been decided the same way N times (start N=2, by different deciders or at least a day apart) with no contrary decision; a single decision waits for review. Never-delegate kinds are never auto-promoted.
- Record each promotion as a decision row so it is auditable and can be undone (demote the page to candidate).

Acceptance:
- one decision -> candidate page, not used by L2's lookup;
- two matching decisions -> validated page, used by L2's lookup next time;
- a contrary decision blocks promotion; demoting restores asking.
Depends on L2's reader.
