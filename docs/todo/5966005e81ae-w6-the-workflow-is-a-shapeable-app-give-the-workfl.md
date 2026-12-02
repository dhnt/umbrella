---
id: 5966005e81ae
kind: task
title: 'W6 The workflow is a shapeable app: give the workflow YAML a shapeware spec and contract (rules first) so a wish on the owner''s copy (e.g. ''send feature requests to me before research'') produces a candidate workflow that is checked, approved or auto-activated, and undoable, through the normal shaping loop. Unit tests.'
seq: 3472
status: todo
priority: p1
created: 2026-12-02T21:03:41.552203Z
sprint: 773
sprint_id: e6c1073f-dfbd-51db-a602-da637e7f0b14
sprint_title: 'Chain of command and starter workflows: the unattended loop (runner, link provisioning, default triage and research experts)'
---

## Scope (conductor, 2026-12-02; directive #2: ONE workflow, shapeable)

Make the owner's workflow copy (`$BASHY_HOME/workflows/NAME.yaml`, started from `default`) a shaped artifact the
normal loop can change, reusing what exists. Do not build a new loop.

1. Follow the existing shapeware convention (examples/shapeware/one-file, the `contract.bsh` files such as
   examples/board/contract.bsh, and the shapeware kb runbooks): give the workflow a spec (rules first) and a
   contract. Rules: every step has id/actor/via/does/expect; `budget.time` exists; each role resolves to holders
   (empty → owner); non-delegable atoms (deploy, security, credentials, money, delete, access) still reach the
   owner; no secret values (secret names only); a wish cannot widen D9 autonomy.
2. `bashy workflow check NAME` runs the contract on the owner's copy (exit nonzero with the broken rule named).
3. Prove a wish end to end with fakes: "send feature requests to me before research" on the `default` copy
   produces a candidate (an owner step inserted before research) that passes `check`, is approved (or
   auto-activated under the owner's level), becomes the active copy, and `undo` restores the previous copy. Reuse
   `bashy shape` verbs; if the loop cannot target this file, file the missing generic verb as its own todo and use
   the narrowest adapter in examples/.
4. Unit tests (fakes, no network); regenerate nothing yourself (the conductor regenerates the adapterembed mirror at
   landing).

examples/ only, no core change. Branch from bashy origin/main (b9611476 or later; W1 runner + W2 links are
there). Targeted tests only. Trailers: `Sprint: #773`, `Story: #3472`, `Story-ID: 5966005e81ae`, `Agent: <you>`.
