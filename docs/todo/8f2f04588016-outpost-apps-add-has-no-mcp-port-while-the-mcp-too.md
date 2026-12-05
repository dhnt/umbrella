---
id: 8f2f04588016
kind: bug
title: outpost apps add has no --mcp-port while the MCP tool outpost_add_app does
seq: 3701
status: done
priority: p1
labels:
    - outpost
created: 2026-12-05T15:24:58.029948Z
sprint: 795
sprint_id: 5e960a5b-3a65-51be-be6f-12329464a109
sprint_title: Shape button to the director, shown on Riverside Bikes
---

Found in Sprint 794 R2k (2026-12-05): cmd/outpost/apps.go appsAddCmd has no flag or field mapping for the app's MCP port, while the MCP tool outpost_add_app accepts mcp_port. CLI/MCP parity gap: registering a site MCP (needed for shape_wish and site_request on a website-layer site) is possible only through MCP. Fix: add --mcp-port to outpost apps add, mapped to the same field.
