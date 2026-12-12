---
id: 4ca3b34cc4e2
kind: feature
title: 'Fleet identity for agents that cannot be spawned: a roster entry bound to the owner''s gateway client'
seq: 4147
status: todo
priority: p1
labels:
    - fleet
    - steering
    - vendor-assistants
created: 2026-12-12T04:43:07.420417Z
sprint: 846
sprint_id: 6d737219-a3f7-577c-9839-959ae3e1f27b
sprint_title: 'Shape bashy from vendor assistants: validate the route from Duet, Dots and Spark and add the missing pieces'
---

G1. Fleet tool kinds are cli|func|web|system (yoke pkg/core/fleet/types.go); a vendor assistant or desktop app has no seat, so it cannot hold a sprint seat or a story. Prefer a roster binding to the attributed gateway client {member, client_id} over a new tool kind; validateSprintOwner/validateSprintClaimant accept it. Design: docs/design-agent-ui-portal.md, section 'Steering contract across the owner's fleet' (owner 2026-12-11: every agent of one owner registers in the bashy fleet, is queryable under the owner's dhnt.io agents view, and is steered through meet/chat rooms, not tty sessions). Tests on the gate host with fake vendor clients; KISS, no new verb where one fits; errors name cause and fix.
