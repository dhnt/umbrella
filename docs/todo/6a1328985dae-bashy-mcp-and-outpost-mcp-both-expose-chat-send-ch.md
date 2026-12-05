---
id: 6a1328985dae
kind: bug
title: bashy MCP and outpost MCP both expose chat_send/chat_read/chat_list with different transports
seq: 3722
status: todo
priority: p1
labels:
    - mcp
created: 2026-12-05T19:56:26.671306Z
---

Found 2026-12-05. bashy MCP (internal/agentos/mcp_social.go:66-69) chat_send/chat_read/chat_list run bashy chat (contact chat and owner outposts over the circle Git store); the outpost's own MCP (outpost internal/agent/mcpapi/tools_chat.go) registers chat_send/chat_read/chat_list for the mesh direct-message path. An assistant connected to both servers sees the same names and cannot tell which transport it called. Fix: distinct names (e.g. the outpost's mesh tools renamed with a mesh_ or outpost_ prefix) with the old names kept as refusing aliases that name the right tool.
