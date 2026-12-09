---
id: cbda200af4bd
kind: spike
title: Measure the per-call cost of the bashy subprocess behind MCP chat tools before any in-process change
seq: 3889
status: todo
priority: p3
labels:
    - chat
    - mcp
    - perf
created: 2026-12-09T14:11:50.025819Z
---

Proposal P4c in docs/design-chat-responsiveness-no-satellite.md. bashy internal/agentos/mcp_verbs.go mcpExecVerb spawns bashy per call. Record p50/p95 for chat_send, chat_read and room tools on the default laptop profile; propose in-process dispatch only if the numbers justify it.
