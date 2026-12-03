---
id: 82b3d9e2523a
kind: test
title: 'G4 acceptance: A/O/C sandbox e2e for the TaaS usage ledger (report, reconcile, owner query by CLI and MCP)'
seq: 841
status: assigned
priority: p1
labels:
    - sgi
created: 2026-11-27T19:27:45.682322Z
assignee: codex-gpt6-sol
sprint: 740
sprint_id: b85ffe97-1e8c-56cf-90f2-fefca3e0885d
sprint_title: TaaS usage ledger for payment calculation
---

Plan: docs/sprint-740-master-execution-plan.md §5 (rescoped 2026-12-03). Depends on L1 and L2 merged.

Sandbox, cloudboxfake, fake providers, no LLM for A/O, the gate host, within the e2e minutes budget. Extend the existing 739 K5 A/O/C e2e in bashy (test-group-shaping-e2e family) rather than a new harness:
1. C offers llm (token), transcribe (call) and a folder files-NAME (bytes); O calls each a few times; A calls transcribe once.
2. After `bashy offer usage --report` on C and `bashy remote usage --report` on O and A, `bashy offer ledger --json --by member` on C equals C's local `bashy offer usage` per tool and caller, all matched.
3. The offer_ledger MCP tool on C returns the same rows.
4. A second --report is unchanged; a hand-edited caller total shows mismatch; a peer-direct call shows offerer_only.
5. O querying C's ledger gets no C rows; --side caller on O shows O's own calls.
6. An offerer report for a host O does not own is refused (403).

Harness seam (conductor, 2026-12-03): extend bashy tests/taas-e2e (run.py, sandbox.py; README check list), not a new harness. The fake satellite there is a Python BaseHTTPRequestHandler (sandbox.py Satellite); add the two dhnt-usage-v1 routes to it, minimal: an in-memory append-only entry list keyed as plan §2 (accepted/unchanged/corrected), 403 for side=offerer on a host other than c-host from O's token, owner-only reads, and the reconciliation status per plan §3. Use one bearer token per account (C, O, A) so the fake can tell reporters apart. Gate the new checks behind TAAS_LEDGER=1 (like TAAS_T1/TAAS_T2) so the file can land before L1/L2 do; point C's door and the O/A CLIs at the fake with the cloudbox base and token settings L1 uses (fleet.CoordinationBase / BASHY_FLEET_TOKEN; check yoke main for L1's final names before finishing, and leave a TODO-free switch if L1 has not landed: env names in one constant block). Make hour closure testable: the reporters only send closed hours, so the check needs a clock knob or backdated records; prefer appending backdated lines to C's broker/audit.jsonl and O's remote-usage.jsonl in the scenario over any product clock override, and say so in the README. Do not run the e2e on the dev box: python3 -m py_compile on the changed files only; the conductor runs the gate on the gate host. Verify: python3 -m py_compile tests/taas-e2e/sandbox.py tests/taas-e2e/run.py.

Worker rules (conductor claude-opus5.5, 2026-12-03; KISS/MVP):
- Read yoke/CLAUDE.md (and bashy/CLAUDE.md if you touch bashy) first. Base on current origin main of every repo you touch: refresh from the public https URL (`git fetch https://github.com/qiangli/<repo>.git main`), branch from it. The L0 seam (yoke `pkg/usageledger`) is on yoke main.
- Change only what this story needs; no refactors, no renames, no new dependencies.
- Tests: targeted package tests only, full package (no -run filter), with GOWORK=off. No full suites, no e2e, no network, no podman, no builds of all of bashy on the dev box.
- Commit with trailers Sprint: #740 / Story: #<seq> / Story-ID: <id> / Agent: <your name>. Do not push main and do not bump umbrella pins; the conductor lands and pins.
- Finish by appending a Delivery paragraph to this story (files changed, test command and result).
