---
id: 4cccb0968caa
kind: feature
title: 'toolbox: easy management of attached MCP servers (update, show, check, registry find, import from vendor tools, enable/disable)'
seq: 4066
status: todo
priority: p1
labels:
    - toolbox
    - mcp
created: 2026-12-11T06:53:47.997562Z
---

Owner, 2026-12-10, after the comparison with Google's Gemini agent (which advertises 300+ MCP connectors): "we should add support for easy management (CRUD) to bashy so bashy could connect to those mcp services and still stay true to: bashy is all you need."

What exists (Sprint 756, bashy examples/toolbox, read at source 2026-12-10): `bashy toolbox find QUERY [--add N]`, `add NAME -- CMD` (a local MCP server), `add ADDRESS [--name N]` (a remote MCP endpoint), `list`, `signin NAME` (browser OAuth with PKCE, tokens in `bashy secret`), `grant NAME`, `call NAME [TOOL [JSON]]`, `rm NAME`. An attached server becomes a registered bashy command, so every agent connected to `bashy mcp serve` reaches it through bashy, with declared effects and approval. So create, read (list), delete and use are there.

Gaps against "easy management (CRUD)":
1. Update: no way to change an attachment's address, command, secret names, scopes or name in place; it is rm then add, which drops the grant and the sign-in.
2. Read one: no `toolbox show NAME` with its address or command, sign-in state, grant state, the tools it offers and their effects.
3. Health: no `toolbox check [NAME]` that connects, lists the tools and reports what changed or broke (a tool removed upstream, an expired token), with the fix as the next command.
4. Find: `find` searches GitHub. It does not search the official MCP Registry, where the vendors' connector catalogs are listed, so a connector a person sees in their assistant's catalog is not found by name.
5. Bring what you have: no import of the MCP servers already configured in the person's vendor tools (the tool's own MCP config), so a person re-adds each one by hand.
6. Enable and disable without removing.

Bounds: stays one example command (a Bash# skill-script, every reached server external, nothing linked into bashy); tokens only in the secret store; every new error names the cause and the next command; each verb has --json. Deletion and credential changes follow the existing approval path.

Not started. Reuse first: `bashy commands set|show|verify` already edit and show a registered command record; some of the above may be thin verbs over those. Wants a small sprint with the spec folder (CONTRACT.md, features.yaml) updated first, as Sprint 756 did.
