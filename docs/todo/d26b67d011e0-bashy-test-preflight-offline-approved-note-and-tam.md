---
id: d26b67d011e0
kind: bug
title: 'bashy: test_preflight_offline_approved_note_and_tampering fails on the macOS dev box (verify-local-release-gate.sh exits 1; the test discards stderr)'
seq: 4196
status: todo
priority: p3
labels:
    - bashy
    - release
    - darwin
created: 2026-12-12T16:59:32.370384Z
sprint: 847
sprint_id: 11c7a64d-b824-508e-9e0c-bfde8db7e5e7
sprint_title: 'Inherited test failures: bash Bash# Go-interop suite and bashy pre-existing reds, all green'
---

scripts/test-local-release-evidence.py: 13 of 14 pass; this one fails at bashy HEAD before and after the Sprint 227 receipt change. The test runs bash scripts/verify-local-release-gate.sh with stderr discarded, so the cause is hidden: first make the test print the script's stderr on failure, then root-cause (likely a host-tool difference on macOS). The same script runs on GitHub's Linux runner at release time.
