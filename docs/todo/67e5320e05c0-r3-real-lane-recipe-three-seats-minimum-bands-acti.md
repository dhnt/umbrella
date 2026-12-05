---
id: 67e5320e05c0
kind: feature
title: 'R3: Real lane recipe: three seats, minimum bands, action record'
seq: 3628
status: todo
priority: p1
labels:
    - showcase
created: 2026-12-05T01:47:50.480414Z
sprint: 794
sprint_id: c6c603c6-6f3e-5660-9443-ccf80abfb72e
sprint_title: 'Riverside Bikes: shaping with three real agents from public specs, and a genie-driven workflow gate'
---

See docs/sprint-794-master-execution-plan.md; read it whole first. An agent-bench pack that reuses its runner, isolation and scoring (worst of K, pass line). Seats to agent bindings as a data file: owner muse, admin the OpenAI agent, contractor claude; the showcase video's mapping (owner claude, contractor muse) as a second row. Before a run, check each binding's band against the seat's minimum from the specs and refuse by name, with the fix, when it is lower (nothing enforces a strict minimum today: bashy chat --band picks at or above, sprint assignment cascades down). Each seat gets its own bashy home. Write the action record: each seat's bashy commands and the messages exchanged. Scrub it before it can be published: tokens, credentials, home paths, host names; fail closed. Acceptance: a dry run with the agent-bench stand-in agent passes; a binding below the minimum band is refused by name; the scrub step has a test with planted secrets. Depends on R1.
