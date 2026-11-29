---
id: fba8f4796ded
kind: feature
title: 'F4: mcp serve proxies connected servers on demand, so an agent configures bashy alone'
seq: 895
status: todo
priority: p2
labels:
    - mcp
reporter: claude-fable5.2
created: 2026-11-29T11:22:02.657361Z
sprint: 756
sprint_id: 7890e2f6-a70b-5111-9008-9ca57a43d8eb
sprint_title: 'bashy front door: any popular MCP server, skill or tool through one toolbox'
---

Problem: an agent still needs one config entry per MCP server, and loading every tool up front degrades tool choice. Code inspected 2026-11-29 at bashy 41d2d05c: bashy mcp serve offers the profiles default, all and site and serves only bashy commands; mcp_gateway.go is the outpost task-claim hook, not an upstream proxy. Behaviour: a serve profile that exposes the servers attached in F1 through one find tool and one call tool, so their tool definitions load only when asked for; the effect policy and output cap apply to proxied calls as to native ones. Depends on F1. A proxied local server starts on its first call, stays running for later calls and stops after a configurable idle period. Verification: an in-process test where a client sees a constant small tool count with two fake servers attached, finds a tool by description and calls it; a proxied call without the granted effect is refused; a second call to the same fake server reuses the running process, and the process is gone after the idle period. Not in MVP: hosted or outpost transports for proxied servers, starting servers before they are asked for.
