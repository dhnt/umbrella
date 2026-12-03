---
id: ac0481d3279a
kind: feature
title: 'B7: vendor leftovers: MCP config writers for agy and Muse CLI, agy connect recipe, one endpoint spelling, mcp-server doc refresh, Gemini and Spark live re-check'
seq: 3502
status: assigned
priority: p2
labels:
    - app-bridge
reporter: claude-fable5.2
created: 2026-12-03T17:34:36.970529Z
weave: 148
assignee: muse-wonder
sprint: 781
sprint_id: 0d44959a-b00b-521b-bcd3-fec3ea8ffe1e
sprint_title: 'App bridge: bashy as the one connector a vendor assistant needs (find, add and use everyday apps from the chat)'
---

Problem: install-agent has no MCP config writer for agy or Muse CLI (internal/agentos/installagent.go); agy has no entry in connect_recipes.yaml; the plugin files use /mcp/shape while connect_gateway.go uses /mcp; bashy docs/mcp-server.md omits --outpost, --hosted and the site profile; the Gemini and Spark live re-check is owed after the next release train. Duet and Meta AI wait on their vendors and are not in scope. Catalog levels are todo c0bc18a82028 (adopted). Verification: install-agent tests for both writers; one endpoint in plugin files, recipes and code; catalog levels and verified dates updated.

Plan: docs/sprint-781-master-execution-plan.md. Design: docs/design-portal-discovery.md. Rules: start on current heads; standards only, no vendor-specific or app-specific Go; glue in Bash# skill-scripts, data in YAML; stop and ask before any core Go change; consumer apps are guide-only unless terms allow more; Windows native first, same behavior on all three systems; unit tests on the branch, no full suites or builds on the dev box.
