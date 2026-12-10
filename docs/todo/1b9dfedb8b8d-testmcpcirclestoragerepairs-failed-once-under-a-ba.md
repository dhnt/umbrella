---
id: 1b9dfedb8b8d
kind: test
title: TestMCPCircleStorageRepairs failed once under a batch run
seq: 3975
status: todo
priority: p3
labels:
    - test
    - flaky
created: 2026-12-10T15:12:24.897512Z
---

Observed once on 2026-12-10 (dev box) in 'go test ./internal/agentos -run Shape|Site|MCP|Mcp|Issue|Feedback|Gateway'; passed alone 3/3 on the branch and on origin/main, and passed in the next identical batch. Record for recurrence; investigate if seen again.
