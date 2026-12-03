---
id: 78689931608f
kind: feature
title: 'B6: proof apps, one per route: YouTube read (api), Notion (mcp), Slack and Telegram messaging (channel), Reddit read (api), WhatsApp, Instagram, Facebook and TikTok (guide)'
seq: 3501
status: todo
priority: p2
labels:
    - app-bridge
reporter: claude-fable5.2
created: 2026-12-03T17:34:36.551803Z
sprint: 781
sprint_id: 0d44959a-b00b-521b-bcd3-fec3ea8ffe1e
sprint_title: 'App bridge: bashy as the one connector a vendor assistant needs (find, add and use everyday apps from the chat)'
---

Depends on B2 and B3. Problem: the catalog needs one working app per route to prove the method. Behavior: data plus small skill-script glue each; YouTube read extends examples/google; Notion through toolbox add with B3 sign-in; messaging through the feed channel adapters as message.read and message.send door roles (adopts c5ca9e3369d5); Reddit read through the tool YAML http mode; the four consumer apps stay guide-only with terms basis and sources. No paid runs. Verification: each app reaches its stated level in bashy apps check, with dated evidence in the catalog.

Plan: docs/sprint-781-master-execution-plan.md. Design: docs/design-portal-discovery.md. Rules: start on current heads; standards only, no vendor-specific or app-specific Go; glue in Bash# skill-scripts, data in YAML; stop and ask before any core Go change; consumer apps are guide-only unless terms allow more; Windows native first, same behavior on all three systems; unit tests on the branch, no full suites or builds on the dev box.
