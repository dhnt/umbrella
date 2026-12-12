---
id: 058aa6162621
kind: bug
title: 'Mid-task steering reaches the running worker: deliver the say/reply directive over the room/bus instead of dropping it'
seq: 4149
status: todo
priority: p1
labels:
    - fleet
    - steering
    - vendor-assistants
created: 2026-12-12T04:43:09.096283Z
sprint: 846
sprint_id: 6d737219-a3f7-577c-9839-959ae3e1f27b
sprint_title: 'Shape bashy from vendor assistants: validate the route from Duet, Dots and Spark and add the missing pieces'
---

G4. The gateway 'say' directive (reply tool) is acknowledged and dropped (yoke pkg/weave/gateway_directive.go ~452). Deliver it to the delegated run (bus sidecar / chat.Session.Say turn boundary, or the story room the worker reads), demote-never-drop. Design: docs/design-agent-ui-portal.md, section 'Steering contract across the owner's fleet' (owner 2026-12-11: every agent of one owner registers in the bashy fleet, is queryable under the owner's dhnt.io agents view, and is steered through meet/chat rooms, not tty sessions). Tests on the gate host with fake vendor clients; KISS, no new verb where one fits; errors name cause and fix.
