---
id: 978b808630b9
kind: feature
title: 'R1: Riverside Bikes shapeware spec folder'
seq: 3626
status: todo
priority: p1
labels:
    - showcase
created: 2026-12-05T01:47:49.853381Z
sprint: 794
sprint_id: c6c603c6-6f3e-5660-9443-ccf80abfb72e
sprint_title: 'Riverside Bikes: shaping with three real agents from public specs, and a genie-driven workflow gate'
---

See docs/sprint-794-master-execution-plan.md; read it whole first. Write the spec folder from the R0 scenario with the shipped kb runbook shapeware-spec-from-plan: SKILL.md, CONTRACT.md, features.yaml (one feature per capability, each with an acceptance line and a band), examples, and the five-step dag.md. Behaviour only, no implementation, no vendor tool named. Place it where R0 decided (recommended: a pack in agent-bench). Model: bashy examples/desk/form. Acceptance: 'conform spec check DIR' is clean; 'conform mutate' shows the contract notices a broken app; the owner passes the spec review (the existing Gate 1). Depends on R0.
