---
id: acc14d0e4f5a
kind: bug
title: TestMCPAppReviewNeedsClientDecision fails on bashy origin/main
seq: 3973
status: todo
priority: p1
labels:
    - mcp
    - test
created: 2026-12-10T15:12:24.279595Z
---

Observed 2026-12-10 on the dev box at bashy origin/main 9879b8d6 (rc.49 merge): 'go test ./internal/agentos -run TestMCPAppReviewNeedsClientDecision' fails; the recorded decision is 'By:precedent Via:precedent', so the review is answered from a recorded precedent instead of asking the client. Also fails identically with the Sprint 824 S11 branch. Root cause not yet identified (candidate: a precedent store the test does not isolate, or a precedent-reuse change). Not touched by Sprint 824; investigate per root cause before any fix.
