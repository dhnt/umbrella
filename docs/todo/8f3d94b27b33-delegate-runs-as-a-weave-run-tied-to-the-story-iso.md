---
id: 8f3d94b27b33
kind: feature
title: 'delegate runs as a weave run tied to the story: isolated workspace, lease, Agent trailer'
seq: 4151
status: todo
priority: p1
labels:
    - fleet
    - steering
    - vendor-assistants
created: 2026-12-12T04:43:10.182521Z
sprint: 846
sprint_id: 6d737219-a3f7-577c-9839-959ae3e1f27b
sprint_title: 'Shape bashy from vendor assistants: validate the route from Duet, Dots and Spark and add the missing pieces'
---

G6. delegate today is a bare exec.CommandContext in a working directory (executeGatewayDirective): no isolation, story, lease or attribution. Run it as a weave run in an isolated workspace for the story, the commit trailer naming the deciding agent and the writing worker. Design: docs/design-agent-ui-portal.md, section 'Steering contract across the owner's fleet' (owner 2026-12-11: every agent of one owner registers in the bashy fleet, is queryable under the owner's dhnt.io agents view, and is steered through meet/chat rooms, not tty sessions). Tests on the gate host with fake vendor clients; KISS, no new verb where one fits; errors name cause and fix.
