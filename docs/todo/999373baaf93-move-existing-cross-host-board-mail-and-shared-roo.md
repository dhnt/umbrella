---
id: 999373baaf93
kind: enhancement
title: Move existing cross-host board mail and shared rooms from the session relay to hub storage
seq: 3614
status: todo
priority: p2
labels:
    - comms
created: 2026-12-04T22:44:54.196642Z
---

Follow-up to Sprint 789 (owner decision 2026-12-04): the hub holds no message body. Sprint 789 leaves today's cross-host board mail (name@host) and shared meet rooms on the session relay for compatibility, where the body is stored on the hub feed in transit. Move both to the hub storage path built in Sprint 789 so no message body rests on the hub, keeping the existing addresses and commands. Needs its own survey and plan before work; any hub-side change is hosted work on a release train. See docs/sprint-789-master-execution-plan.md.
