---
id: 3abdb9f3af93
kind: feature
title: 'M2: conform: skip retired at run, verify at check, CONFLICT classification'
seq: 3385
status: todo
priority: p0
labels:
    - shapeware
created: 2026-11-30T21:40:55.260497Z
sprint: 766
sprint_id: 18a17f23-8120-571f-acab-1e0d20da0896
sprint_title: 'shapeware: supersede/conflict resolution MVP (declare, resolve, retire verbatim, check)'
---

conform:
- **Run:** does not execute blockquoted retired assertions. It reports CONFLICT <new> vs <old> instead of FAIL when a failing assertion is named by an unresolved 'Supersedes:' on a passing assertion.
- **Check:** verifies every resolution record:
  - the hash matches the unquoted text;
  - the fields are present;
  - the superseding assertion exists and passes;
  - for a partial supersession, each restated part exists.
  It fails on an unresolved Supersedes, a tampered retired text, or a missing restatement.
- **Tests** for each case. Parent design: umbrella todo f8690202. Repo: conform (dhnt/conform submodule). Start on current heads (CLAUDE.md); root cause before any fix; public repo rules. Venue: unit tests on the dev box; heavy gates per the repo's rules.
