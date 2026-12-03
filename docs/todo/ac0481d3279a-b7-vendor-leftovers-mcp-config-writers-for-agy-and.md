---
id: ac0481d3279a
kind: feature
title: 'B7: vendor leftovers: MCP config writers for agy and Muse CLI, agy connect recipe, plugin and connect addresses documented, mcp-server doc refresh, Gemini and Spark live re-check'
seq: 3502
status: done
priority: p2
labels:
    - app-bridge
reporter: claude-fable5.2
created: 2026-12-03T17:34:36.970529Z
assignee: muse-wonder
sprint: 781
sprint_id: 0d44959a-b00b-521b-bcd3-fec3ea8ffe1e
sprint_title: 'App bridge: bashy as the one connector a vendor assistant needs (find, add and use everyday apps from the chat)'
closed: 2026-12-03T22:23:40.327399Z
closed_by: claude-fable5.2
---

Release freeze venue rule (Sprint 779 conductor, 2026-12-03, binding): do not claim or use the gate host, the Windows host or any other test host or shared machine; run only the targeted unit tests for the directory you changed, on this machine; Windows and Linux runs are owed after the freeze-end announcement and are not yours to run. No merges to any default branch, no pin bumps, no tags, no deploys.

Problem: install-agent has no MCP config writer for agy or Muse CLI (internal/agentos/installagent.go); agy has no entry in connect_recipes.yaml; the plugin files use /mcp/shape while connect_gateway.go uses /mcp; bashy docs/mcp-server.md omits --outpost, --hosted and the site profile; the Gemini and Spark live re-check is owed after the next release train. Duet and Meta AI wait on their vendors and are not in scope. Catalog levels are todo c0bc18a82028 (adopted). Verification: install-agent tests for both writers; one endpoint in plugin files, recipes and code; catalog levels and verified dates updated.

## Review 2 (conductor, 2026-12-03): rework one part

The branch s781/b7-vendor-leftovers (bashy 052bbbb4) moved the plugin files, the shapeware skill and REVIEWERS from /mcp/shape to /mcp and pinned the old spelling out by test. That is wrong, and the mistake was in this story's wording: hosted serves Sprint 772's shaping-only profile at /mcp/shape on purpose, and the plugin points there by design; /mcp is the full gateway used by the connect code. The two addresses are not a mismatch.

Do, in bashy on a branch from origin/s781/b7-vendor-leftovers, inside your run workspace, pushed to the same branch name with a new commit on top and submitted through the harness: restore /mcp/shape in the plugin files, the shapeware skill and REVIEWERS; remove the test that pins it out and add one that asserts the plugin files point at /mcp/shape while the connect endpoint is /mcp; in docs/mcp-server.md say in one sentence which address is which. Keep everything else in the branch unchanged: the agy and Muse CLI writers, the agy recipe, the catalog levels.

Plan: docs/sprint-781-master-execution-plan.md. Design: docs/design-portal-discovery.md. Rules: start on current heads; standards only, no vendor-specific or app-specific Go; glue in Bash# skill-scripts, data in YAML; stop and ask before any core Go change; consumer apps are guide-only unless terms allow more; Windows native first, same behavior on all three systems; unit tests on the branch, no full suites or builds on the dev box.
