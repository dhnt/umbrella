---
id: 78689931608f
kind: feature
title: 'B6: proof by the rod: three fixture profiles, each discovered, ranked and taken to a working app on every route kind'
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

Depends on B2 and B3. Problem: the method needs proof that it, not a chosen list, produces working apps. Behavior: three written profiles (a student, a working parent, a retiree; drawn from the age tables in docs/research-agent-portal-app-bridge.md) run through discover on the gate host with live search; for each, the top candidates are taken through add or build until the run has shown every route kind at least once (cli, api, mcp, channel, guide) and one built and then shaped skill-script. The apps are whatever the tool ranks: starters may appear, and at least one app per profile must come from live discovery, not from the starters. Messaging through the feed channel adapters adopts c5ca9e3369d5. No paid runs. Verification: the three ranked reports with sources and dates are attached; each route kind has one app passing bashy apps check; the built skill-script passes its test; findings on ranking quality are recorded on the story.

Plan: docs/sprint-781-master-execution-plan.md. Design: docs/design-portal-discovery.md. Rules: start on current heads; standards only, no vendor-specific or app-specific Go; glue in Bash# skill-scripts, data in YAML; stop and ask before any core Go change; consumer apps are guide-only unless terms allow more; Windows native first, same behavior on all three systems; unit tests on the branch, no full suites or builds on the dev box.
