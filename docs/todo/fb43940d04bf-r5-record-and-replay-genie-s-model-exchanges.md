---
id: fb43940d04bf
kind: feature
title: 'R5: Record and replay genie''s model exchanges'
seq: 3630
status: wontfix
priority: p2
labels:
    - showcase
created: 2026-12-05T01:47:51.107003Z
sprint: 797
sprint_id: 455dfa19-e0e1-5945-8e7b-2457d28f106d
sprint_title: Shape button, decision page and Riverside Bikes live tests (moved out of Sprint 795)
closed: 2026-12-10T16:46:48.249434Z
---

Read docs/sprint-794-master-execution-plan.md first, starting with its last section, 'State and handoff'. Where an older section of the plan differs from this story, this story holds.

Record and replay for genie's model exchanges, as designed in bashy `docs/plan-bashy-llm.md` and not yet built: `BASHY_LLM_RECORD` writes the exchanges, `BASHY_LLM_REPLAY` answers from them, and a miss fails. Both do nothing when unset. This is for genie only; vendor agents are never replayed or pointed at a fake model.

Use it so the gate lane's controlled model comes from a real genie run and is not written by hand. Match by order, not by exact prompt text where the text holds times or paths.

Acceptance: the R2 gate passes from a recording; a changed prompt fails loudly, naming the missing exchange and the command that re-records. Depends on R2. Lowest priority: R2 ships first on the scripted model server that exists.

## Moved to Sprint 795, 2026-12-05 (owner decision via the director)

Not done in Sprint 794; it depends on R2 and the real-run work, which moved with it.
