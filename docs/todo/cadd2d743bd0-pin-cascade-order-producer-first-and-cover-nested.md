---
id: cadd2d743bd0
kind: task
title: 'Pin cascade: order producer-first and cover nested go.mod files, so one pass leaves drift 0'
seq: 4128
status: todo
priority: p2
labels:
    - pins
    - release
created: 2026-12-12T00:30:14.103987Z
sprint: 844
sprint_id: ee2034a4-9f8c-559b-b767-9b8b976d4bef
sprint_title: 'Baseline follow-ups: pre-existing gate-host failures and conducting slips from Sprint 843'
---

Sprint 843 slip: my cascade synced ycode before bashsharp was committed (stale ycode->bashsharp pin) and skipped the nested yoke/pkg/core go.mod (stale ->bash pin). A second go.mod-only pass fixed both (builds and TestSrcPins* green, bashy mod drift 0). Root cause: my hand-ordered script, not the tools. Inspect first: does bashy mod drift/sync already see nested modules and know the producer order? If yes, document the one-pass recipe (producer pushed, then sync, then drift must read 0 before gates) in docs/build.md or the kb runbook; if a tool misses a nested module, fix that tool with a test. No new verb.
