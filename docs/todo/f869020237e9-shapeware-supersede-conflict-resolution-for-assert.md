---
id: f869020237e9
kind: feature
title: 'shapeware: supersede/conflict resolution for assertions (detect, declare, resolve by owner, retire verbatim, history)'
seq: 3383
status: done
priority: p1
labels:
    - shapeware
created: 2026-11-30T21:31:26.44315Z
assignee: codex-gpt6-astra
sprint: 766
sprint_id: 18a17f23-8120-571f-acab-1e0d20da0896
sprint_title: 'shapeware: supersede/conflict resolution MVP (declare, resolve, retire verbatim, check)'
closed: 2026-11-30T22:35:36.785164Z
closed_by: codex-gpt6-astra
---

Owner 2026-11-30, while shaping the nanopipe console (Sprint 758): "this could be a common case and shapeware should have a conflict resolution mechanism in place, just like git commit conflict resolutions?"

Trigger case: nanopipe ui UI-08 ("a progress bar on the running and paused circles") was written at the owner's request and superseded about 2 h later by a newer request (no per-circle bars; a ring plus one common bar, now UI-10 to UI-13). UI-04 (P3) is partly superseded. Under "never edit an existing assertion" the only routes were editing the contract by hand, which is the silent spec change that rule exists to stop, or leaving the surface red.

## Proposed mechanism (generic; conform + bashy shape + spec)
1. **Detect:** when a candidate passes the new assertions and fails older ones, the runner reports CONFLICT <new> ⟂ <old>, not FAIL, so it is never mistaken for a regression.
2. **Declare:** a new assertion may carry `Supersedes: <ID>` (whole) or `Supersedes: <ID> [part]` (partial), plus a reason.
3. **Resolve:** `bashy shape resolve <new> --supersede <old> --by <spec owner> --ruling "<quote>" --date <ISO>` writes a resolution record.
   - Only the spec owner, or a ruling they wrote, resolves.
   - Agents may propose but not resolve.
4. **Retire, never edit:** the superseded assertion moves word for word into a Retired section, with a hash of its original text, the resolving assertion and the ruling. conform check verifies the hash and refuses any other change to the old text.
5. **Partial supersession:** retire the whole assertion and restate its still-valid parts as a new assertion. check reports any surviving part that has no new home, so coverage never shrinks silently.
6. **History:** `bashy shape history <ID>` shows when it was added, at whose request, and when and why it was superseded.

## Acceptance (MVP)
- The spec text, in docs/shapeware-spec-v0.md (or its successor), covers each step.
- conform: CONFLICT classification, and the Retired section is skipped at run but verified at check (hash + resolution record).
- bashy shape resolve and history.
- Tests:
  - a conflict detected;
  - an unresolved conflict that fails check;
  - a resolved conflict that passes;
  - a tampered retired text that fails check;
  - a partial supersession with a missing restatement that fails check.
- First consumer: nanopipe ui UI-04 and UI-08 (Sprint 758 P7).

## Acceptance evidence and scope
The owner bounded Sprint 766 to M1-M4. This overrides the broader proposed acceptance above: conform resolve is the chosen command; a history command and inferred partial-field coverage are excluded. Partial validation checks declared restatement IDs only. M1 spec merged a863a2d51; M2/M3 integrated conform main 52ab73c with independent reviews and full remote vet/fresh tests/build passing; M4 nanopipe main 05237a3 passed static and execution-aware checks for 14 active assertions with unchanged UI-04/UI-08. Fixture demonstrates conflict, verbatim retirement/hash, passing replacement and exact retry. The bounded MVP is delivered; the broader design remains recorded, not implemented. Normal release path only, no deploy.
