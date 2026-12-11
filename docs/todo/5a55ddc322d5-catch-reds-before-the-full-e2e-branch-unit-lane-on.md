---
id: 5a55ddc322d5
kind: task
title: 'Catch reds before the full e2e: branch unit lane on the gate host, an e2e row filter, and contract tests at component seams'
seq: 4115
status: todo
priority: p1
created: 2026-12-11T20:30:13.021561Z
---

Owner, 2026-12-11 (Sprint 840 retrospective): can errors be detected earlier than a full gate run? Sprint 840 spent about ten 18-minute gate runs; most reds were catchable in minutes.

What the reds were (Sprint 840, gate host, tests/hosted-starters-e2e):
- product regression shape_preview refusing on the gateway (bashy run 156): caught only by unit tests that ran inside the e2e job;
- test defects in worker-written tests (fakes typing []byte as an array, an un-updated golden): workers may not run tests on the dev box, so their tests come back unrun;
- a contract mismatch across components (outpost honours the identity header only with X-Forwarded-Prefix; yoke's loopback route omitted it): no unit test used the real outpost proxy;
- stale assertions and two 12-minute deadlines in the e2e: found only by a full run of all six starters.

## Scope (reuse first)
1. Branch unit lane: every worker run's go test for the packages it touched runs on the gate host against the run's branch before merge (weave verify pointed at the gate host, or an existing runner; no new verifier unless none can carry it). Result recorded on the run.
2. Row filter: tests/hosted-starters-e2e accepts a selection (e.g. HSE_ONLY=club,team,copy) so a fix round runs one starter and the changed blocks in about 5 minutes; the full table stays the acceptance for a frozen candidate.
3. Contract tests at seams: one unit test per cross-component contract using the real component on each side (start with: outpost identity stamping vs yoke's owner-app route; shape_preview address rules vs the site MCP and gateway; outpost refusal bodies vs the e2e expectations).

Out of scope, owner decision: a shared read-only Go cache for verification (each verify runs a cold build by design, about 25 s; would roughly halve the full table).

## Acceptance
On the gate host: a worker branch with a deliberately broken unit test is reported red before merge; HSE_ONLY=club,team runs only those rows and finishes in under 6 minutes; the three contract tests fail when either side of the contract changes and pass on main.
