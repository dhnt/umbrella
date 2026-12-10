---
id: ad15d2e6b617
kind: feature
title: 'L8: weekly loop measures: in, decided by precedent, by agents, asked a person, repeats, time to fix'
seq: 3955
status: done
priority: p2
labels:
    - feedback-loop
created: 2026-12-10T10:05:06.986942Z
assignee: claude-opus5.5-s825
sprint: 825
sprint_id: db8acbb8-acb0-53fe-9987-9e5bcd1f71c0
sprint_title: 'Feedback loop links: recurrence reopens, precedent before asking, one intake path, loop measures'
closed: 2026-12-10T11:12:47.053966Z
closed_by: claude-opus5.5-s825
---

Plan: docs/sprint-825-master-execution-plan.md (L8). Design: disconnect 7.

Problem: nothing reports how the loop performs, so there is no evidence for giving agents more autonomy (L6, L7 in the design wait on this).

Change: a read-only report over existing data (todo stores with origin feedback/triage, decision rows, ask requests): per week, items in; decided by precedent (L2); decided by an agent; asked a person; asked a person a repeat question; reopened on recurrence (L1); median time from report to close. Expose it on an existing surface (a `bashy feedback status` section or the board's resources/feedback panel), with --json. No new store.

Acceptance:
- fixture data with known counts produces exactly those counts, in text and --json;
- empty data prints zeros, not an error.
