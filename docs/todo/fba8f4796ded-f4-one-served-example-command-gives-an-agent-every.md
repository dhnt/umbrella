---
id: fba8f4796ded
kind: feature
title: 'F4: one served example command gives an agent every attached server on demand'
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

Delivery (owner ruling 2026-11-29): a custom command under bashy/examples, a Bash# skill-script with a Go fence and its own go.mod where it needs Go, registered with bashy commands add; every tool it reaches stays external (executed or connected, never linked into bashy); no change to core Go unless the example cannot do it, and then stop and ask first. Problem: an agent still needs one config entry per MCP server, and loading every tool up front degrades tool choice. Code inspected 2026-11-29 at bashy 41d2d05c: bashy mcp serve offers the profiles default, all and site and serves only bashy commands; mcp_gateway.go is the outpost task-claim hook, not an upstream proxy. Behaviour: an example command with a find and a call subcommand over the servers attached in F1, served alone with the existing bashy mcp serve --tools NAME selection, so their tool definitions load only when asked for; the effect policy and output cap apply to proxied calls as to native ones. Depends on F1. A proxied local server starts on its first call, stays running for later calls and stops after a configurable idle period. Verification: an in-process test where a client sees a constant small tool count with two fake servers attached, finds a tool by description and calls it; a proxied call without the granted effect is refused; a second call to the same fake server reuses the running process, and the process is gone after the idle period. Not in MVP: hosted or outpost transports for proxied servers, starting servers before they are asked for.
