---
id: 0a2c2d96895f
kind: task
title: 'MCP Registry: publish io.dhnt/bashy (public beta)'
seq: 4071
status: todo
priority: p1
labels:
    - discovery
    - store
created: 2026-12-11T07:47:35.834889Z
sprint: 839
sprint_id: 9d741984-c54d-57c4-a4ba-d666dd7e18e6
sprint_title: 'Agent store distribution: bashy MCP in Claude Code, OpenCode and the MCP Registry (public beta); other stores held'
---

Package docs/listings/mcp-registry/server.json lists only the hosted remote https://ai.dhnt.io/mcp (the registry holds remotes or npm/pypi/oci/nuget/mcpb packages; bashy has none of those today). Namespace io.dhnt proven by DNS 2026-12-08; key in the vault (mcp-registry-dhnt-io-ed25519-pem). Publish only after the hosted connector has a passing clean-client first call.

## Published 2026-12-11 00:02 PST

`io.dhnt/bashy` version `1.0.0-rc.51` is ACTIVE in the official MCP Registry (registry.modelcontextprotocol.io; mcp-publisher v1.8.24; validate PASS; DNS login with the vault key, logged out after, no token kept). Remote: streamable-http https://ai.dhnt.io/mcp. Precondition met: hosted-connector clean-client first call PASS (docs/evidence/839-hosted-connector/README.md).
