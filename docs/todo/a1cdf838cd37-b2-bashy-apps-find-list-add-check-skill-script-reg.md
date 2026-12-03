---
id: a1cdf838cd37
kind: feature
title: 'B2: bashy apps find/list/add/check skill-script, registered by defaults'
seq: 3497
status: todo
priority: p1
labels:
    - app-bridge
reporter: claude-fable5.2
created: 2026-12-03T17:34:34.875525Z
sprint: 781
sprint_id: 0d44959a-b00b-521b-bcd3-fec3ea8ffe1e
sprint_title: 'App bridge: bashy as the one connector a vendor assistant needs (find, add and use everyday apps from the chat)'
---

Depends on B1. Problem: no verb lets an agent find an app, see what a machine already has, or add one. Behavior: examples/apps/apps.bsh registered in examples/defaults/bashy-defaults.bsh. find QUERY searches the catalog by name, category or role; list detects installed commands, registered commands and saved secrets; add NAME walks the routes and delegates to toolbox add, commands add, secret set or browser login, stops at every consent step, supports --dry-run, grants no effects by default, and falls back to the guide; check verifies connected apps. Reuse the toolbox, secret, approve, claim and inventory examples. Verification: go test ./examples/apps/ with a fake bashy and a temp BASHY_HOME; add --dry-run prints the chosen route; --json output identical on Windows, macOS and Linux.

Plan: docs/sprint-781-master-execution-plan.md. Design: docs/design-portal-discovery.md. Rules: start on current heads; standards only, no vendor-specific or app-specific Go; glue in Bash# skill-scripts, data in YAML; stop and ask before any core Go change; consumer apps are guide-only unless terms allow more; Windows native first, same behavior on all three systems; unit tests on the branch, no full suites or builds on the dev box.
