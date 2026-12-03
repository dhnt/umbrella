---
id: 82b3d9e2523a
kind: test
title: 'G4 acceptance: A/O/C sandbox e2e for the TaaS usage ledger (report, reconcile, owner query by CLI and MCP)'
seq: 841
status: todo
priority: p1
labels:
    - sgi
created: 2026-11-27T19:27:45.682322Z
sprint: 740
sprint_id: b85ffe97-1e8c-56cf-90f2-fefca3e0885d
sprint_title: 'TaaS usage ledger for payment calculation'
---

Plan: docs/sprint-740-master-execution-plan.md §5 (rescoped 2026-12-03). Depends on L1 and L2 merged.

Sandbox, cloudboxfake, fake providers, no LLM for A/O, the gate host, within the e2e minutes budget. Extend the existing 739 K5 A/O/C e2e in bashy (test-group-shaping-e2e family) rather than a new harness:
1. C offers llm (token), transcribe (call) and a folder files-NAME (bytes); O calls each a few times; A calls transcribe once.
2. After `bashy offer usage --report` on C and `bashy remote usage --report` on O and A, `bashy offer ledger --json --by member` on C equals C's local `bashy offer usage` per tool and caller, all matched.
3. The offer_ledger MCP tool on C returns the same rows.
4. A second --report is unchanged; a hand-edited caller total shows mismatch; a peer-direct call shows offerer_only.
5. O querying C's ledger gets no C rows; --side caller on O shows O's own calls.
6. An offerer report for a host O does not own is refused (403).

Worker rules (conductor claude-opus5.5, 2026-12-03; KISS/MVP):
- Read yoke/CLAUDE.md (and bashy/CLAUDE.md if you touch bashy) first. Base on current origin main of every repo you touch: refresh from the public https URL (`git fetch https://github.com/qiangli/<repo>.git main`), branch from it. The L0 seam (yoke `pkg/usageledger`) is on yoke main.
- Change only what this story needs; no refactors, no renames, no new dependencies.
- Tests: targeted package tests only, full package (no -run filter), with GOWORK=off. No full suites, no e2e, no network, no podman, no builds of all of bashy on the dev box.
- Commit with trailers Sprint: #740 / Story: #<seq> / Story-ID: <id> / Agent: <your name>. Do not push main and do not bump umbrella pins; the conductor lands and pins.
- Finish by appending a Delivery paragraph to this story (files changed, test command and result).
