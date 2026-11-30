---
id: 420693b4e563
kind: task
title: 'Audit: every app is a tool and every UI operation has a CLI path — list the inconsistencies'
seq: 899
status: todo
priority: p2
labels:
    - app
created: 2026-11-30T03:27:33.132724Z
sprint: 757
sprint_id: 3b19c509-5667-5d5b-9128-8d5b5683cc72
sprint_title: bashy dogfood fixes and one shaping workflow (consolidates 748, 751, 753, 755)
---

Owner ruling 2026-11-29 (bashy docs/commands-utils-tools.md, app = a tool with a UI): every app must already be callable as a tool, and every operation on an app's UI must be doable from the CLI (one-way parity). Some apps may not meet this. Task: inventory the apps (outpost apps list and suggest, appstore, shaped and site apps, bashy-served web UIs), and for each record whether it has a callable tool side (CLI verb or MCP endpoint) and which UI operations lack a CLI path. Output is a list of inconsistencies; repairs are filed separately and proportionately (small ones as fixes, broad ones planned in a sprint first). Not in scope: renaming outpost apps or bashy tool, and third-party proxied web apps whose UI we do not own (record them as UI-only and do not wrap them).
