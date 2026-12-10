---
id: "758499501935"
kind: feature
title: 'L2: precedent before asking: ask, approve and triage look up recorded decisions and rules first'
seq: 3951
status: done
priority: p1
labels:
    - feedback-loop
created: 2026-12-10T10:05:00.43483Z
assignee: claude-opus5.5-s825
sprint: 825
sprint_id: db8acbb8-acb0-53fe-9987-9e5bcd1f71c0
sprint_title: 'Feedback loop links: recurrence reopens, precedent before asking, one intake path, loop measures'
closed: 2026-12-10T10:50:14.21468Z
closed_by: claude-opus5.5-s825
---

Plan: docs/sprint-825-master-execution-plan.md (L2). Design: disconnect 2. Requirement: todo 4fe66098.

Problem: decisions are written as records (yoke pkg/decision Append; pkg/ask decision_record.go) but no Go code reads them back (pkg/decision has Path and Append only). The one lookup that exists, ask-route (bashy examples/ask-route: recorded rule -> kb -> manager -> person, plus the asking-rule shape check), is not called by `bashy ask`, `bashy approve` or triage. A person can get the same question twice.

Change (reuse, no new verb):
- yoke pkg/decision: a reader, Lookup(key) -> the latest matching record, using the existing KeyOf.
- pkg/ask: before a request climbs to a person, look up (1) a recorded decision with the same key, (2) a validated kb rule page with that rule_key (the ask-route rule format). On a hit, answer from it, cite the record or page id on the request, and do not notify the person.
- A request bound for a person runs the asking-rule shape check (yes/no or at most A/B/C, plain words, a recommendation, a default by a deadline, no jargon); a failing one goes back to the asking agent with the reason. Reuse ask-route's check; move it into Go only if it cannot be called as is.
- Never-delegate items (money, credentials, delete, access, deploy, security) still reach the person even when a precedent exists; the precedent is shown as the recommendation.

Acceptance (sandbox e2e, fake agents and fake owner):
- the same question asked twice: the second is answered from the record with its citation; the fake owner gets one notification, not two;
- a validated kb rule answers a first-time question without the owner;
- a person-bound question without options or a default is refused with the reason;
- a never-delegate request with a precedent still reaches the owner, showing the precedent.
