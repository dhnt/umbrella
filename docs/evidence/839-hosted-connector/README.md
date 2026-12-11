# Hosted MCP connector: clean-client first call (Sprint 839)

2026-12-10/11, dev box, OpenCode v2.4.1 with a scratch HOME and only docs/listings/opencode/opencode.json (remote https://ai.dhnt.io/mcp). OAuth: `opencode mcp auth bashy` -> ai.dhnt.io /authorize -> /cloud/signin (return path kept in cloudbox_login_next) -> GitHub sign-in with the owner's personal (non-admin) account -> consent -> 'Connected to bashy'. Server: the current hosted release.

First call: `opencode run --model opencode/big-pickle` asked for server_info/list_tools; finished in 66 s; result below (host names redacted to roles).

~~~text
total 33024
> build · big-pickle
I tried the requested lookup, and here's what the bashy MCP server actually reports:
**No `server_info` tool exists**
- Calling `bashy.server_info` fails: `Unknown tool 'bashy.server_info'`.
**Fallback `list_tools` is not a server-info call**
- It requires a `host`, so I ran it against `<dev box>`.
- It returned `{"tools":[...]}` only — **455 commands** listed — with no server name, version, or tool-count metadata.
**What the MCP surface itself exposes**
- Server (configured name): `bashy` (`https://ai.dhnt.io/mcp`)
- Version: **not reported by any available tool** (the endpoint's `initialize` requires a bearer token; the `outpost_version` values in `hosts`, e.g. `v1.0.0-rc.48`, are machine releases, not the MCP server version)
- Tools available in this session from `bashy`: **57** (`app_open`, `run`, `hosts`, `list_tools`, `kb_search`, … `today`)
So: name `bashy`, version unavailable, 57 MCP tools (455 host commands on `<dev box>`).
HOSTED-OK
~~~

Result: PASS (57 MCP tools; list_tools on a paired host returned 455 commands). Findings: no server_info tool on the hosted surface (version not readable by a client); the sign-in step mid-OAuth shows the marketing landing page with no context.
