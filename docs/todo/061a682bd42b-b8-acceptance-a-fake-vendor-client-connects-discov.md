---
id: 061a682bd42b
kind: feature
title: 'B8: acceptance: a fake vendor client connects, discovers, adds, builds and calls an app; bashy apps check on three systems; monthly re-check'
seq: 3503
status: done
priority: p1
labels:
    - app-bridge
reporter: claude-fable5.2
created: 2026-12-03T17:34:37.388664Z
assignee: claude-fable5.2
sprint: 781
sprint_id: 0d44959a-b00b-521b-bcd3-fec3ea8ffe1e
sprint_title: 'App bridge: bashy as the one connector a vendor assistant needs (find, add and use everyday apps from the chat)'
closed: 2026-12-04T07:08:02.337454Z
closed_by: claude-fable5.2
---

Owner ruling 2026-12-03: no test may need a live human; human-QA checks become sandbox e2e with a fake user, equally stringent, headless through the bashy CLI. B6 (proof by the rod) is merged into this story: the acceptance scenario also runs three fixture profiles through discover and suggest, takes every route kind to its end (cli, api built and called, mcp, channel, site, guide), shapes one built app, checks, lists and removes each, with a fake owner answering every approval through the real approval path.


Release freeze venue rule (Sprint 779 conductor, 2026-12-03, binding): do not claim or use the gate host, the Windows host or any other test host or shared machine; run only the targeted unit tests for the directory you changed, on this machine; Windows and Linux runs are owed after the freeze-end announcement and are not yours to run. No merges to any default branch, no pin bumps, no tags, no deploys.

Depends on B4 and B6. Behavior: extend the existing gateway fleet scenario with a fake vendor client that connects, calls apps_discover with a fixture profile (fake search doors), apps_add (approval stubbed), apps_build (fake agent) and run_tool on the result; run bashy apps check --json on the Windows, macOS and Linux hosts; add the discovery sources file to the vendor-recheck monthly run so dead sources are reported. Stretch: the inline card assertion, todo a6bf3dddfb40 (adopted). Runs once on the gate host with fakes, in minutes. Verification: the scenario passes with fixture names recorded; three check reports attached.

Safety bar (owner 2026-12-03, acceptance, not guidance): the section 'Safety and robustness' in docs/design-portal-discovery.md. Adversarial pack, each refused or contained with the reason in the output: instruction text inside a search result and inside an API reference; a lookalike package; a redirect to a private address; an oversize response; a server that never answers (per-call time limit, todo 930bdb1072d2, adopted); a built script that reaches an undeclared host; a tool changed after approval.

Plan: docs/sprint-781-master-execution-plan.md. Design: docs/design-portal-discovery.md. Rules: start on current heads; standards only, no vendor-specific or app-specific Go; glue in Bash# skill-scripts, data in YAML; stop and ask before any core Go change; consumer apps are guide-only unless terms allow more; Windows native first, same behavior on all three systems; unit tests on the branch, no full suites or builds on the dev box.
