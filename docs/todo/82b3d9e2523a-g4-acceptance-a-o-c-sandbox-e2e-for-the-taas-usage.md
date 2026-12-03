---
id: 82b3d9e2523a
kind: test
title: 'G4 acceptance: A/O/C sandbox e2e for the TaaS usage ledger (report, reconcile, owner query by CLI and MCP)'
seq: 841
status: done
priority: p1
labels:
    - sgi
created: 2026-11-27T19:27:45.682322Z
assignee: codex-gpt6-sol
sprint: 740
sprint_id: b85ffe97-1e8c-56cf-90f2-fefca3e0885d
sprint_title: TaaS usage ledger for payment calculation
closed: 2026-12-03T17:25:43.095914Z
closed_by: claude-opus5.5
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

Delivered and accepted (conductor 2026-12-03). Worker commit bashy ea6ac44b (codex-gpt6-sol), landed as 302f2450. Gate host Linux lane, bashy 9521e993 + outpost 7ce984a + ycode 1c25cb02 (yoke c182abd3), locked base image bashy-base:v1.0.0-rc.40, TAAS_T1=1 TAAS_T2=1 TAAS_LEDGER=1: PASS taas a-o-c, 74 checks, 36.2 s (fourth run). Root causes found and fixed on the way, each in its own commit:
1. Run 1, 403 on the offerer report: product defect. fleet.PairedHostIdentity ignored the legacy pairing (agent_name), so the reporter used the OS hostname. Fixed in yoke c182abd3 with a regression test.
2. Run 2, ledger row count: spec defect in plan section 3 (grouping ambiguous), so three implementations diverged; the hosted ledger dropped the tool from by=member. Contract clarified (per tool; by adds one dimension; digest empty; one status per group) and aligned in yoke 9896b7ee (cloudboxfake), hosted dev edcc4ed, bashy 45fc7b46 (G4 fake).
3. Run 3, MCP rows: test defect. The helper read structuredContent as the document; typed tools answer with the run envelope. Fixed in bashy 9521e993.
Pin checklist (yoke, ycode, genie, src mount) completed in bashy fccad791 / ycode 1c25cb02; the pre-existing red TestSiblingPinsAgree/TestSrcPinsMatchLinkedModules (S780 bump b715fd23) is green.
