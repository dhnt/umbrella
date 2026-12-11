---
id: a6a64fe1678c
kind: bug
title: shape approve cannot activate the first shaped candidate of a source-registered CLI app (no recorded release identity; activation guard refuses)
seq: 4053
status: done
priority: p0
labels:
    - release-next
    - shaping
created: 2026-12-11T05:00:02.47083Z
assignee: claude-fable5.2-s837
sprint: 837
sprint_id: f5467ac6-d791-57fd-bfcf-f2cd3bff78f5
sprint_title: 'Every shipped starter works as designed and advertised: start, create, shape, share, today (six starters, one evidence record)'
closed: 2026-12-11T07:19:37.160473Z
closed_by: claude-fable5.2-s837
---

Found by the Sprint 832 S7 starter-gate visitor row on the rc.51 candidate (bashy 706ea021), first reached after 26dc9d08/d3e96886/8b5d3b6c. Symptom: owner's 'bashy shape approve' of a verified site candidate exits 1: 'installed CLI release source identity is unknown or mismatched; fetch the exact pinned release before activation'. Root cause (product): yoke pkg/shape/program_runtime.go:523 requires a retained release in the slot store or App.ReleaseRevision equal to the candidate's base; for a non-bashy CLI app bashy's shapeCLIRelease (internal/agentos/shape_slot.go:229-251) returns an empty revision when nothing is retained, the fleet app record has no release-revision field, and slot.Store.Activate would record it only on first activation, which the guard refuses first. So an app added with 'bashy app add ... shaping.kind=cli' from source can never take its first shaped candidate via shape approve. The solo row never reaches it (its test activator is a fake, tests/starter-gate-e2e/approval_test.go:46-63). Candidate fixes (safety boundary, owner discussion before implementation): (1) record the installed release identity for a source-registered CLI app (at app add, or retain the current build) and keep the guard; (2) allow first activation when nothing is retained and the installed source equals the candidate's base (same comparison as the 'host source changed' check). Related: d98c51b2 (shape verify cannot run a bashy-script build). Not an rc.50 regression; listed as a known limit in rc.51.
