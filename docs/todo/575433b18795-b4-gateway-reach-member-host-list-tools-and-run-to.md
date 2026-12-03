---
id: 575433b18795
kind: feature
title: 'B4: gateway reach: member-host list_tools and run_tool, plus apps_discover, apps_list, apps_add, apps_build'
seq: 3499
status: todo
priority: p1
labels:
    - app-bridge
reporter: claude-fable5.2
created: 2026-12-03T17:34:35.714436Z
sprint: 781
sprint_id: 0d44959a-b00b-521b-bcd3-fec3ea8ffe1e
sprint_title: 'App bridge: bashy as the one connector a vendor assistant needs (find, add and use everyday apps from the chat)'
---

Release freeze venue rule (Sprint 779 conductor, 2026-12-03, binding): do not claim or use the gate host, the Windows host or any other test host or shared machine; run only the targeted unit tests for the directory you changed, on this machine; Windows and Linux runs are owed after the freeze-end announcement and are not yours to run. No merges to any default branch, no pin bumps, no tags, no deploys.

Depends on B2. Problem: what a person registers on their machine is visible only on the local MCP server; a vendor assistant on the gateway sees a fixed tool list. Behavior: the local end (bashy internal/agentos mcp_gateway*.go) serves typed apps_discover, apps_list, apps_add and apps_build, and the member's own list_tools and run_tool under that machine's effect policy and audit; apps_add and apps_build answer gated until the person approves. Add the public wire contract to docs/vendor-chat-gateway-mvp.md. The hosted side is filed in the hosted store against that contract only. Related, not duplicated: 0fbc6e9efdf8, fba8f4796ded. Verification: GOWORK=off go test ./internal/agentos -run TestGateway; a registered command added after connect is callable through run_tool without reconnecting.

Plan: docs/sprint-781-master-execution-plan.md. Design: docs/design-portal-discovery.md. Rules: start on current heads; standards only, no vendor-specific or app-specific Go; glue in Bash# skill-scripts, data in YAML; stop and ask before any core Go change; consumer apps are guide-only unless terms allow more; Windows native first, same behavior on all three systems; unit tests on the branch, no full suites or builds on the dev box.
