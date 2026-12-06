---
id: 6a1328985dae
kind: bug
title: bashy MCP and outpost MCP both expose chat_send/chat_read/chat_list with different transports
seq: 3722
status: done
priority: p1
labels:
    - mcp
created: 2026-12-05T19:56:26.671306Z
assignee: agy-gemini4-carbon
sprint: 795
sprint_id: 5e960a5b-3a65-51be-be6f-12329464a109
sprint_title: Chat and meet between vendor assistants
closed: 2026-12-06T02:17:56.716838Z
closed_by: claude-opus5.5
---

Found 2026-12-05. bashy MCP (internal/agentos/mcp_social.go:66-69) chat_send/chat_read/chat_list run bashy chat (contact chat and owner outposts over the circle Git store); the outpost's own MCP (outpost internal/agent/mcpapi/tools_chat.go) registers chat_send/chat_read/chat_list for the mesh direct-message path. An assistant connected to both servers sees the same names and cannot tell which transport it called. Fix: distinct names (e.g. the outpost's mesh tools renamed with a mesh_ or outpost_ prefix) with the old names kept as refusing aliases that name the right tool.

## Triage, 2026-12-05 night (owner's go on the revised plan)

Closed as merged into story 71b47dcab16e (Sprint 795). Its acceptance carries this item.

Reopened 2026-12-05 night as its own Sprint 795 story: it lives in the outpost repository, and a story takes one worker claim; same acceptance as written in 71b47dca.
