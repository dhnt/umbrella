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

## Delivery evidence (2026-11-30)

- Nanopipe local branch `s766-m4-nanopipe` at
  `05237a33f964c893440a13dfa54f89012e2d267a`, based on fetched `origin/main`
  at `b6b984de320c5eb9dd2ca0d06186121f744c10ac`. The commit documents using
  `conform resolve` from the next supersession in `shapeware/ui/SKILL.md`
  and adds the example under `tests/fixtures/conform-supersession/`.
  The branch is local for the nanopipe conductor to review and merge.
- The dev-box verification used the remotely built candidate
  `52ab73c0f8a8c55b184cab01384748c411e1074e` (binary SHA-256
  `9a7c9aa4213a3b5ca2a0d17225acaee5cf2429f57874bf9476e17e3384893766`).
  After `uv sync -q --extra cpu --extra test` and linking
  `third_party/nanochat`, both `conform spec check shapeware/ui --json`
  and `conform spec check shapeware/ui --json --run` exited 0 and returned
  `[]`. The execution check used `BASHY_HINTS=off`, the worktree as
  `IMPL`, `shapeware/ui` as the command directory, and the probe,
  worktree and virtual environment on PATH. All 14 active assertions passed.
- The live `CONTRACT.md` matched nanopipe `origin/main` byte for byte.
  Its retired section also matched the P7 baseline at `1be2d9a`,
  including UI-04, UI-08 and the inherited ruling. The checks required
  no M1 format change.
- A temporary copy of the committed fixture initially reported
  `CONFLICT DEMO-02 vs DEMO-01` and exited 1. After `conform resolve`,
  the retired text and its SHA-256 matched the original, the replacement
  text matched byte for byte, and the run reported only `PASS DEMO-02`.
  The same resolution retried without changing any bytes.
