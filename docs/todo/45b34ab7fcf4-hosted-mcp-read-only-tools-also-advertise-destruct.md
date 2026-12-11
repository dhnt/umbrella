---
id: 45b34ab7fcf4
kind: task
title: 'hosted MCP read-only tools also advertise destructive (Gemini shows app_open, apps_list, apps_discover, apps_host_list as Destructive + Read-only): set destructiveHint=false explicitly on read-only tools; Google Connected Apps review checks readOnlyHint/destructiveHint'
seq: 4098
status: todo
priority: p2
created: 2026-12-11T17:15:15.394867Z
sprint: 839
sprint_id: 9d741984-c54d-57c4-a4ba-d666dd7e18e6
sprint_title: 'Agent store distribution across all vendors: Anthropic, OpenAI, Google, Meta, OpenCode, ZCode and the MCP Registry (public beta tracking)'
---

Found 2026-12-11 in Gemini Developer Mode (Tool schemas tab, 57/57 tools synced): tools whose descriptions say Read-only carry both labels. MCP's destructiveHint defaults to true when omitted, so read-only tools must send destructiveHint=false. Needed before the Google Connected Apps review.
