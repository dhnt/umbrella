# Sprint 766: assertion supersession MVP

An owner-approved resolution retires an assertion verbatim, preserves its hash
and ruling, and lets conform verify the replacement without hiding regressions.

The sprint card and stories M1–M4 are authoritative. The parent design is
context; history and inferred partial-field coverage are outside this MVP.

## Sequence and interfaces

1. M1 specifies declarations, hand-record compatibility and resolution rules.
   Reference: nanopipe main, `shapeware/ui/CONTRACT.md`, Retired assertions.
   Preserve UI-04 and UI-08 unchanged, including UI-04's inherited ruling.
2. After M1 review, M2 implements parsing, validation and run classification;
   M3 implements `conform resolve` in separate writer/CLI files. Merge their
   minimal shared CLI registration changes sequentially.
3. M4 checks the unchanged nanopipe records, demonstrates a throwaway
   supersession, and documents the next-use command with the nanopipe owner.

`conform resolve` is the permitted M3 command choice. Existing
`conform spec check` promises static checks; execution-aware verification needs
an explicit entry point rather than silently executing assertion commands.
An exact repeated resolution is a no-op; a different resolution targeting an
already-retired assertion is refused. M1 makes these rules precise before code.

## Verification and delivery

Workers fetch current heads and record baseline evidence before changes.
Unit tests may run locally under the story's explicit venue allowance; heavy
gates use a coordinated test lane. Verify conflicts, unresolved declarations,
resolved replacements, tampered text and missing partial restatements. Include
the actual nanopipe records and byte-for-byte restoration in fixtures.

Review and grade each submission. Build and gate the integrated conform
candidate, push the producer, then advance the umbrella pin. Record exact SHAs,
commands and verdicts on each acceptance. No release or deploy.

Initial inspection: umbrella and conform match fetched origin/main. Conform
has no sibling-module dependency. Global drift reports unrelated outpost/yoke
and ycode/bashy pins; these are outside this sprint's touched module set.

## Coordination

Manager: codex-gpt6-astra. Nanopipe monitoring/adoption: conductor:758.
First spec review target: 2026-11-30 14:15 PST; revise delivery ETA from worker
and gate timings. Read inbox and refresh the sprint checkpoint at each merge
or blocker. The current sprint time box is eight hours.
