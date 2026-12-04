---
id: 9864582aa3ce
kind: refactor
title: 'C5: Fold the remaining wiring copies into the shared package'
seq: 3586
status: todo
priority: p2
labels:
    - comms
reporter: claude-fable5.2
created: 2026-12-04T18:04:05.523809Z
sprint: 789
sprint_id: df772eb5-2f82-5608-92a6-4361f87feaaa
sprint_title: 'bashy chat and meet: one conversation path (room first, one resolver, one inbox)'
---

The inbox and sprint adapters and the in-process wiring still carry their own copies of the fleet and relay wiring that mb and meet now take from bashy yoke/internal/commswire (todo 48526f24b3f2). Move them to the same package so a hook added once is connected everywhere; each wiring test asserts every hook. Acceptance: one definition of each hook; existing tests green; standalone dependency check clean for each adapter. Independent of C1 to C4. Repository: bashy.

## C0 result, 2026-12-04

C0 result: confirmed. The inbox adapter, the sprint adapter and the in-process wiring each set every hook the shared package sets, as inline copies, plus about eight more that the shared package lacks; the sprint adapter alone does not set the ad-hoc identity hook. C2 does not need this story. Priority p2.
