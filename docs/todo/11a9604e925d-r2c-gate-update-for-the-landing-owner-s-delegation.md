---
id: 11a9604e925d
kind: task
title: 'R2c: gate update for the landing (owner''s delegation, question case, decision record)'
seq: 3650
status: done
priority: p1
created: 2026-12-05T05:27:30.373827Z
assignee: codex-gpt6-astra
sprint: 794
sprint_id: c6c603c6-6f3e-5660-9443-ccf80abfb72e
sprint_title: 'Riverside Bikes: shaping with three real agents from public specs, and a genie-driven workflow gate'
closed: 2026-12-05T11:18:16.977449Z
closed_by: claude-opus5.5
---

Update the generic gate (bashy tests/starter-gate-e2e, from R2b, branch s794-r2b-gate 6e8a8234) for the landing. Base: the director branches the manager names at assignment (R6e and R6f rebased onto yoke main after Sprint 791's push).
1. Owner's delegation: before genie answers for the owner, the fake owner grants a delegation to genie's identity AS A PERSON through the approval path; the director's configured identity is that same name.
2. New negative case: with no delegation, genie's attempt is refused with the cause, nothing is approved, and the need is forwarded; the gate asserts that.
3. Record assertion: the approval genie gives for the owner is recorded by genie's agent name, on behalf of the owner, via delegate. A decision with no identity fails the gate.
4. New case: the stand-in harness asks a question (an information need); the director answers it on the controlled model; the harness continues.
5. Check the stand-in harness and the approval step for any agent approving its own request, and remove it.
Starter values stay in starters/riverside-bikes only. Done when the gate passes natively via its dag and the negatives fail at their intended cases. Commit on a bashy branch; do not push; do not touch umbrella pins or kb. Go only.

## Manager, 2026-12-04 (21:55 PST): setup facts from Sprint 791

The fake owner grants genie's delegation from a process that plays the person
and carries no agent identity (unset BASHY_AGENT, BASHY_INSTANCE and harness
markers, as shapeware/hitl's `session human` launcher now does):
`bashy approve delegate --to <genie's agent name> --kind approval` (and
`--kind decision` for typed decision requests). Genie's tool calls carry its
agent identity. Assert the record: by=<genie's name>, on_behalf_of=<owner>,
via=delegate.

## Manager, 2026-12-04 (22:00 PST): a container target

R2's acceptance includes Linux containers, and the gate's dag has only
`native`. Add a `container` task that runs the same gate inside a Linux
container built from the bashy base image (never alpine), with podman through
`bashy oci`, the gate's evidence written to a mounted path. Keep `native` the
default. The manager runs it on the Linux gate host.

## Manager, 2026-12-04 (23:00 PST): from Sprint 791

Do not assert `need.route == "human"` or the `need.delegate` field on needs
requests: those are the pre-chain shape, under change in Sprint 791. Assert
the decision record (by, on_behalf_of, via) and the outcomes instead.

## Manager, 2026-12-04 (23:05 PST): exact bases for this run

- yoke: origin/s794-r6h (d71c47ec): the director with the 60-row policy table.
- bashy: origin/s794-r6g (08a8989c): R6's bashy half on bashy main bf6f0c9a.
- The gate: bashy origin/s794-r2b-gate (6e8a8234, 5e85b770 + 6e8a8234 on b3d43cb9).
  Replay those two gate commits onto 08a8989c and build on top.
An independent review of the director runs in parallel; if it changes
director.go, the gate's interface (director verb, delegation grant, records)
stays the same and the manager rebases at the landing.
