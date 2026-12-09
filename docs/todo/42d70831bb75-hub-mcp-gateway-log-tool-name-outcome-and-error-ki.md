---
id: 42d70831bb75
kind: enhancement
title: 'hub MCP gateway: log tool name, outcome and error kind per call (no arguments, no content)'
seq: 3868
status: todo
priority: p1
labels:
    - cloudbox
    - observability
    - mcp
created: 2026-12-09T05:25:02.646133Z
---

2026-12-08: dots reported 'api: invalid argument' for 'what is my today'; the hub's run log shows only 'POST /mcp 200 3.29s' (MCP errors ride inside a 200), the account audit route answered 404 to the owner's account token, and no tool name or error kind was visible to us, so diagnosis needed the person to copy the tool call out of ChatGPT. Add one structured line per tools/call: tool, client (OAuth client name), outcome, error kind (invalid_argument/forbidden/not_found/...), duration, route (sync/pull), host name. Never arguments, output or user content. Also make the caller's own audit readable (GET /api/v1/audit currently 404 for a personal account bearer).
