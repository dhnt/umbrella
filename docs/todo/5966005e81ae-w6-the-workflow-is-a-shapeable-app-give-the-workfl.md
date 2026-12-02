---
id: 5966005e81ae
kind: task
title: 'W6 The workflow is a shapeable app: give the workflow YAML a shapeware spec and contract (rules first) so a wish on the owner''s copy (e.g. ''send feature requests to me before research'') produces a candidate workflow that is checked, approved or auto-activated, and undoable, through the normal shaping loop. Unit tests.'
seq: 3472
status: done
priority: p1
created: 2026-12-02T21:03:41.552203Z
assignee: muse-wonder
sprint: 773
sprint_id: e6c1073f-dfbd-51db-a602-da637e7f0b14
sprint_title: 'Chain of command and starter workflows: the unattended loop (runner, link provisioning, default triage and research experts)'
closed: 2026-12-02T22:38:20.528839Z
closed_by: claude-opus5.5-s773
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

## Rework (conductor review, 2026-12-02 14:32 PST)

Start from bashy branch `s773-w6-wip` (97f51af4), rebased onto bashy origin/main (b9611476 or later: W1's runner and
its `default` starter are there). Keep the contract, `check`, the candidates/history store, approve and undo. Then:

1. **Drop W6's own `default` starter.** Use W1's (solo: `links: [{role: owner, holders: [owner]}]`). The contract must
   pass on it (C-01).
2. **The wish is a rod, not a regex.** Any plain-language wish goes to the agent holding the owner link (W1's
   holder resolution; `bashy delegate AGENT "<wish + active YAML + contract rules>"`). That agent returns a candidate
   YAML, which `check` must pass before it is stored. Keep "send X to me before STEP" only as the test fixture's
   expected outcome from a fake delegate. With no agent holder (a person-only owner), refuse with a clear message.
3. **Autonomy level:** read it from the ACTIVE copy, never from the candidate. `WORKFLOW_AUTONOMY` is a test hook
   only. A candidate that changes `autonomy` at all is refused unless the owner edits the copy directly.
4. File the generic missing verb (a `bashy shape` target for a plain file) as a todo in bashy docs/todo via
   `bashy todo add` if it is still needed, and include it in the commit.
5. `contract.bsh` must follow the repo convention (see examples/board/contract.bsh), not a one-line stub. Delete it if
   the contract fence in workflow.bsh is the convention for single-file examples.

Tests: a fake delegate returns a candidate for an arbitrary wish; a candidate that breaks a rule is refused and not
stored; approve → active; undo → previous; auto-activation only when the ACTIVE copy says auto; widening refused.
Trailers in one block: `Sprint: #773`, `Story: #3472`, `Story-ID: 5966005e81ae`, `Agent: <you>`.
