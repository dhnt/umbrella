---
id: 64d15c4ac589
kind: test
title: 'R2i: the gate rehearses the real run: recipe and three-host workflows on R3''s files'
seq: 3680
status: todo
priority: p1
created: 2026-12-05T11:35:10.624216Z
sprint: 794
sprint_id: c6c603c6-6f3e-5660-9443-ccf80abfb72e
sprint_title: 'Riverside Bikes: shaping with three real agents from public specs, and a genie-driven workflow gate'
---

Two new starter-gate container workflows (data-driven, same launcher `tests/starter-gate-e2e/container`, official base + recorded git step) that rehearse the real run with fakes. Director's ruling A, 2026-12-05.

1. `recipe` (single sandbox): reads R3's files where the real run reads them (agent-bench `packs/riverside-bikes/`: seats.yaml row `rehearsal`, `request` step, `judge` step, `scrub.bsh`, `publish-scratch` with PUBLISH=scratch) — never copies. Three seats (owner, admin, contractor), each its own HOME/account scope; the gate's existing fakes for the hub and owners (cloudboxfake) and the seat-host verifier; the gate's existing headless stand-in harness (the one the dispatch case starts; do not write another) wired per the seats row; the controlled model stub. Flow: admin's request over circle chat -> contractor's director dispatches the stand-in -> stand-in applies the change -> owner's approval through the owner seat's genie under the owner's delegation -> admin loads the sheet -> R3 `judge` (both contracts, 38 + 7 PASS) -> result row -> scrub -> publish-scratch. Every stage PASS by name in the evidence.
2. `three-host` (three sandboxes standing for the three hosts, one seat and one account scope each), sharing only a throwaway local Git store as circle storage: contractor's sandbox seats its steward (fake person) and its director dispatches; owner's sandbox approves through its genie under the fake owner's delegation; same R3 files and judge.

Evidence states in words which layer is faked (hub, owner authorize, harness launch) and that the real run is the first to exercise it. A change to any R3 file reruns the rehearsal. The seats `rehearsal` row's harness field points at the gate's stand-in (adjust seats.yaml in agent-bench if needed, with the reason). The answer-key patch stays in bashy tests; the stand-in may use it (it is the gate's stand-in), the pack never does.

Acceptance: both workflows green in the container lane on the Linux gate host at the delivered heads (manager runs it); existing seven workflows unchanged and green; `go test ./tests/starter-gate-e2e/...` (launcher tests) pass. No product code change; no new runner. Dev box: no agentos e2e tests except with HOME=$(mktemp -d) BASHY_HOME=$(mktemp -d) (todo 4d45f9f5).
