---
id: e3ca2045a4e3
kind: feature
title: 'The owner''s agents directory: every fleet agent listed and queryable under the owner''s dhnt.io agents view'
seq: 4153
status: todo
priority: p1
labels:
    - fleet
    - steering
    - vendor-assistants
created: 2026-12-12T04:43:11.284754Z
sprint: 846
sprint_id: 6d737219-a3f7-577c-9839-959ae3e1f27b
sprint_title: 'Shape bashy from vendor assistants: validate the route from Duet, Dots and Spark and add the missing pieces'
---

G8. Owner 2026-12-11: all agents/assistants available and queryable under the owner's dhnt.io/agents. Owner-private view backed by the fleet registry (terminal agents, desktop apps, vendor assistants), with role, front end, liveness and the steering channel; the hub stores relationship data only (references, not content). CLI first (bashy agent list --json), the view second. Design: docs/design-agent-ui-portal.md, section 'Steering contract across the owner's fleet' (owner 2026-12-11: every agent of one owner registers in the bashy fleet, is queryable under the owner's dhnt.io agents view, and is steered through meet/chat rooms, not tty sessions). Tests on the gate host with fake vendor clients; KISS, no new verb where one fits; errors name cause and fix.
