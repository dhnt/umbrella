---
id: d98c51b2625a
kind: bug
title: shape verify cannot run a build that is a bashy script (pinned checker + fresh home without retained release -> 126)
seq: 4051
status: done
priority: p0
labels:
    - release-next
    - shaping
created: 2026-12-11T04:24:56.882885Z
assignee: claude-fable5.2-s837
sprint: 837
sprint_id: f5467ac6-d791-57fd-bfcf-f2cd3bff78f5
sprint_title: 'Every shipped starter works as designed and advertised: start, create, shape, share, today (six starters, one evidence record)'
closed: 2026-12-11T07:19:34.941222Z
closed_by: claude-fable5.2-s837
---

Found in Sprint 832 (stories d3e96886, 8b5d3b6c) on the gate host, 2026-12-10. Ships in the next release; not touched now.

Root cause: yoke pkg/shape/verify/program.go runs each build/test check with BASHY_SHAPE_ENTRY pinned to the resolved argv[0] and an isolated home (BASHY_HOME under the verifier runtime root, no retained release). In bashy internal/agentos/shape_slot.go maybeRunShapedBashy, a pinned image running released control (any script: --bashsharp X.bsh, -c, a .sh/.bsh path, dag steps that re-enter $BASHY --bashsharp) looks up the retained release, finds none in the fresh home and exits 126 'retained released control plane unavailable for this selected image'. bashy 604e34c8 exempts only bashy's own front-door adapter re-entry. So any shaped cli/service app whose declared build (or test) is a bashy script cannot pass verify on a real host.

Evidence: /srv/s832-d3e9 on the gate host. The pinned `bashy go version` exited 126 at 23c5253b (adapter re-entry, fixed in 604e34c8). The unit test TestShapeSlotPinnedEntryAdapterReentryWithoutRetainedRelease asserts that another .bsh, -c and shape approve from a pinned image still exit 126. starter-gate recipe-visitor-aoc needed an sh wrapper (bashy 05c79ade) so the pin lands on sh.

Candidate fixes: (1) the verifier pins only a checker that is a shape-slot image (a candidate/preview artifact), not a released bashy outside the slot store; (2) the verifier's isolated home carries the retained release record (or an explicit trusted-control path), so released control from the pinned checker resolves to the installed release. Either keeps the rule that an untrusted candidate image never receives shaping authority. Add a test: verify of a cli app whose build is `bashy --bashsharp build.bsh {output}` passes; then drop the sh wrapper in tests/starter-gate-e2e/visitor_test.go.
