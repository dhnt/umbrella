---
id: cadd2d743bd0
kind: task
title: 'Pin cascade: order producer-first and cover nested go.mod files, so one pass leaves drift 0'
seq: 4128
status: done
priority: p2
labels:
    - pins
    - release
created: 2026-12-12T00:30:14.103987Z
assignee: claude-fable5.2
sprint: 844
sprint_id: ee2034a4-9f8c-559b-b767-9b8b976d4bef
sprint_title: 'Baseline follow-ups: pre-existing gate-host failures and conducting slips from Sprint 843'
closed: 2026-12-12T00:40:00.190731Z
closed_by: claude-opus5.5-s844
---

Sprint 843 slip: my cascade synced ycode before bashsharp was committed (stale ycode->bashsharp pin) and skipped the nested yoke/pkg/core go.mod (stale ->bash pin). A second go.mod-only pass fixed both (builds and TestSrcPins* green, bashy mod drift 0). Root cause: my hand-ordered script, not the tools. Inspect first: does bashy mod drift/sync already see nested modules and know the producer order? If yes, document the one-pass recipe (producer pushed, then sync, then drift must read 0 before gates) in docs/build.md or the kb runbook; if a tool misses a nested module, fix that tool with a test. No new verb.

## Sprint 844 close (2026-12-11)

Gated at the cascaded heads (gate host, /srv/s844f; bashy f7fc3413, yoke d72148db, outpost 9f170774, coreutils 50f6f3bc, bashsharp 9c1365e1, ycode 83f5c708): six-starter table ROW 29 PASS + 2 NOT_APPLICABLE (runner 1058 s); bash 5.3 gate 86/86 in both modes (BASH53_BASHPP=0 and 1, evidence JSON); units green: internal/agentos (gateway, autonomy, shape, preview, src pins, embedded mirror), examples/club, yoke pkg/shape pkg/fleet pkg/gomod pkg/webconsole, outpost internal/agent; coreutils and bashsharp full suites green as the test user (Sprint 844 G1/G2), examples/defaults green (G3). One cascade pass, producer-first, `bashy mod drift` 0 stale.
