---
id: fb43940d04bf
kind: feature
title: 'R5: Record and replay genie''s model exchanges'
seq: 3630
status: todo
priority: p2
labels:
    - showcase
created: 2026-12-05T01:47:51.107003Z
sprint: 794
sprint_id: c6c603c6-6f3e-5660-9443-ccf80abfb72e
sprint_title: 'Riverside Bikes: shaping with three real agents from public specs, and a genie-driven workflow gate'
---

See docs/sprint-794-master-execution-plan.md; read it whole first. Build the facility designed in bashy docs/plan-bashy-llm.md and not yet built: BASHY_LLM_RECORD writes genie's model exchanges, BASHY_LLM_REPLAY answers from them and a miss fails. Both do nothing when unset. Use it so the gate lane's controlled model comes from a real genie run. Match by order, not by exact prompt text where the text holds times or paths. Acceptance: the R2 gate passes from a recording; a changed prompt fails loudly, naming the missing exchange and the command that re-records. Depends on R2.
