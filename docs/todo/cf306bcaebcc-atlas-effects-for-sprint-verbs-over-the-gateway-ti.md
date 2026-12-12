---
id: cf306bcaebcc
kind: enhancement
title: 'Atlas effects for sprint verbs over the gateway: tick read-only, assign/submit/accept/reject/checkpoint/comment audited writes'
seq: 4148
status: todo
priority: p1
labels:
    - fleet
    - steering
    - vendor-assistants
created: 2026-12-12T04:43:08.542108Z
sprint: 846
sprint_id: 6d737219-a3f7-577c-9839-959ae3e1f27b
sprint_title: 'Shape bashy from vendor assistants: validate the route from Duet, Dots and Spark and add the missing pieces'
---

G3. The atlas marks only sprint show|board|status read-only (yoke pkg/atlas/atlas.go), so even sprint tick needs an approval when a remote manager calls it through the gateway. Classify by effect; non-delegable atoms unchanged. Design: docs/design-agent-ui-portal.md, section 'Steering contract across the owner's fleet' (owner 2026-12-11: every agent of one owner registers in the bashy fleet, is queryable under the owner's dhnt.io agents view, and is steered through meet/chat rooms, not tty sessions). Tests on the gate host with fake vendor clients; KISS, no new verb where one fits; errors name cause and fix.
