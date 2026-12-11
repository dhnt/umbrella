---
id: 27f1756e409e
kind: bug
title: bashy TestMCPCircleStorageRepairs is flaky on main (credential vs address check)
seq: 4045
status: todo
priority: p2
labels:
    - flaky
    - mcp
created: 2026-12-11T01:32:37.94145Z
---

Found by the Sprint 832 gate host (2026-12-10) while verifying 9b3d9d30: go test -timeout 30m ./internal/agentos at bashy dd0ae160 (before the 9b3d9d30 fix) failed TestMCPCircleStorageRepairs 1 of 3 runs; at 38f423ec it passed 3 of 3. Symptom: the repair returns 'credential check failed' where the test expects 'address check failed'. Pre-existing, not caused by Sprint 832. Root cause first (ordering of the credential vs address checks, or shared state between subtests), then fix.
