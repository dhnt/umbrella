---
id: 0e96dfe90bb0
kind: feature
title: 'M4: adopt in nanopipe and prove'
seq: 3387
status: todo
priority: p1
labels:
    - shapeware
created: 2026-11-30T21:40:55.834403Z
sprint: 766
sprint_id: 18a17f23-8120-571f-acab-1e0d20da0896
sprint_title: 'shapeware: supersede/conflict resolution MVP (declare, resolve, retire verbatim, check)'
---

1. Run the new conform check on nanopipe shapeware/ui. The hand-retired UI-04 and UI-08 pass unchanged; if the format needs a tweak, that is an M1 spec decision, recorded.
2. Demonstrate the command on a throwaway supersession in a test fixture.
3. Record in nanopipe docs/ui.md (or the ui SKILL.md) that the next supersession uses the command.
The nanopipe conductor uses it from the next iteration on. Parent design: umbrella todo f8690202. Repo: nanopipe (public) + conform. Start on current heads (CLAUDE.md); root cause before any fix; public repo rules. Venue: unit tests on the dev box; heavy gates per the repo's rules.
