---
id: b77105107fc9
kind: feature
title: 'F1: general MCP client, attach any MCP server and call its tools as a bashy command'
seq: 892
status: todo
priority: p1
labels:
    - mcp
reporter: claude-fable5.2
created: 2026-11-29T11:22:01.697264Z
sprint: 756
sprint_id: 7890e2f6-a70b-5111-9008-9ca57a43d8eb
sprint_title: 'bashy front door: any popular MCP server, skill or tool through one toolbox'
---

Problem: bashy serves MCP but cannot consume a third-party server, so 18 of the top 50 MCP servers (Figma, Atlassian, Notion, Linear, Sentry, Datadog and others) have no route. Code inspected 2026-11-29 at bashy 41d2d05c: the only clients are satellite-bound (internal/agentos/mcp_connect.go:154, which bridges stdio to a satellite site URL) and help or hash probes (skillhelp.go:388, mcp_site.go:735, yoke mcp/policy.go:280); outpost cmd/outpost/mcpclient.go dials only its own daemon. The Go MCP SDK and its streamable HTTP client transport are already dependencies. Behaviour: add a server by name with a URL or a local command; list its tools; call one with JSON output; tokens come from the secret store, never from a config file; each tool carries declared effects and honours dry-run. Reuse the registered-command store and dispatch (mcp_registered.go) rather than a second registry. Verification: unit tests against an in-process fake server over both transports; a call without a granted effect is refused. Not in MVP: OAuth browser flows beyond what one real server needs, resources and prompts.
