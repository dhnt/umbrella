---
id: 32ecd08995f9
kind: bug
title: 'coreutils: TestDedicatedProcessExecPreservesProviderPID is flaky on darwin (provider did not report its process identity)'
seq: 3877
status: todo
priority: p2
labels:
    - coreutils
    - flaky-test
created: 2026-12-09T07:42:16.317149Z
---

2026-12-08 the CI ratchet (scripts/ci-test-gate.sh) on darwin: failed in the suite, passed on an isolated rerun (cmds/posixproviders/posixproviders_exec_unix_test.go:85). Seen while merging Sprint 818 S4-S6; unrelated to the closed-pipe change. The gate asks for a story: find why the provider's identity report is sometimes missing under suite load.
