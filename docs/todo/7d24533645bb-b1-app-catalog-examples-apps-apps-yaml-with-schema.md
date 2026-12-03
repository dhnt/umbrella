---
id: 7d24533645bb
kind: feature
title: 'B1: app catalog: examples/apps/apps.yaml with schema test; about 30 top apps seeded at A0 (guide, link, terms basis)'
seq: 3496
status: todo
priority: p1
labels:
    - app-bridge
reporter: claude-fable5.2
created: 2026-12-03T17:34:34.439888Z
sprint: 781
sprint_id: 0d44959a-b00b-521b-bcd3-fec3ea8ffe1e
sprint_title: 'App bridge: bashy as the one connector a vendor assistant needs (find, add and use everyday apps from the chat)'
---

Problem: nothing lists the top everyday apps, the routes bashy has to each, or what their terms allow. Behavior: one YAML data file in bashy examples/apps with the conventions of internal/agentos/connect_recipes.yaml (automation basis, verified date, sources); per app: category, link, roles, routes in order (cli, api, mcp, channel, browser, guide), level A0 to A4 with evidence. Seed every app in docs/research-agent-portal-app-bridge.md section 2 at A0 or its true level. Shares level and evidence fields with todo c0bc18a82028. Verification: schema test passes; every seeded app has a guide route, a link and a terms basis with a source.

Plan: docs/sprint-781-master-execution-plan.md. Design: docs/design-portal-discovery.md. Rules: start on current heads; standards only, no vendor-specific or app-specific Go; glue in Bash# skill-scripts, data in YAML; stop and ask before any core Go change; consumer apps are guide-only unless terms allow more; Windows native first, same behavior on all three systems; unit tests on the branch, no full suites or builds on the dev box.
