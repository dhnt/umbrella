---
id: ee5e0fc3f199
kind: feature
title: 'Parallel wishes on one base: approve rebases and re-verifies the later candidate, or refuses with cause and fix'
seq: 4060
status: done
priority: p1
labels:
    - shaping
    - team-space
created: 2026-12-11T06:27:12.62204Z
assignee: claude-fable5.2-s837
sprint: 837
sprint_id: f5467ac6-d791-57fd-bfcf-f2cd3bff78f5
sprint_title: 'Every shipped starter works as designed and advertised: start, create, shape, share, today (six starters, one evidence record)'
closed: 2026-12-11T07:37:54.261335Z
closed_by: claude-fable5.2-s837
---

Sprint 837, from the typical team case (790c0f68, row 3). B and C each wish on the same base version of A's app at the same time. Today the second candidate goes stale: rebase plus re-verify on approve is described in access-tiers.md and was predicted in the Sprint 803 plan (Step 2 item 4), but it is not coded.

Behaviour: when A approves a candidate whose base is no longer the live version, the shape service rebases it onto the live version and re-verifies before activation. A clean rebase that verifies goes live. A conflict or a failed verify is refused, loud and non-zero, with the cause and the next command as written (the member's re-wish or pull on the new base). Never a silent overwrite of the first change, never a lost candidate. Same result over the CLI and the site MCP.

Inspect first: yoke pkg/shape (service, approve, activation gate) and what `shape approve` already re-verifies; reuse it. Generic fix in the shape service, not per app or per style.

Acceptance: a test in the existing shape suite with two candidates on one base: approve one, then the other, for a clean case and a conflict case; tests/group-shaping-e2e row for B and C in parallel passes on the gate host. Undo still restores the previous version after a rebased activation.
