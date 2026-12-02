---
id: 96a726bcab59
kind: task
title: 'V13 follow-up: sanctioned one-click install routes per vendor (no UI automation needed). (1) Catalog: add an install_link per recipe and render badges on the landing page: VS Code vscode:mcp/install?{json} (web: vscode.dev/redirect?url=...), Cursor cursor://anysphere.cursor-deeplink/mcp/install?name=&config=base64, Goose goose://extension?url=&type=streamable_http, LM Studio lmstudio://add_mcp. (2) One public repo serving Claude Code plugin (.mcp.json), Gemini CLI extension (gemini-extension.json) and Agent Plugins 1.0 (plugin.json + mcp.json + skills/). (3) Gateway OAuth checks: redirect allowlist covers VS Code (http://127.0.0.1:33418, https://vscode.dev/redirect) and Codex/Gemini CLI loopback; offline_access refresh tokens for ChatGPT; CIMD (V4) for Claude''s published client identity. (4) Admin route in the kb page: Claude Team/Enterprise owner adds once (Organization settings > Connectors), ChatGPT Business admin publishes for the workspace. (5) Directory submissions stay owner-approved (todo 3df13882b716). Research 2026-12-01: no hosted chat vendor offers a prefilled add-connector link.'
seq: 3410
status: todo
priority: p1
labels:
    - vendor-assistants
created: 2026-12-01T15:37:54.920438Z
sprint: 767
sprint_id: 4c0e3cf7-4b86-59d3-ae49-0c077e352ddf
sprint_title: 'One world: a mesh of vendor agent UIs on cloudbox/bashy for chat, collaboration and group shaping'
---

## Review (conductor, 2026-12-02): public half merged; hosted half open

Merged: bashy `1cad03a7` (`install_link` per recipe with generic placeholders, refused when unknown or
carrying credentials; `bashy connect --gateway <client> --install-link`; the Claude Code `.mcp.json` and
Gemini CLI `gemini-extension.json` beside the Agent Plugins 1.0 package) and the umbrella docs
(`docs/gateway-connect.md`, the connect kb page). Gate: PASS on a Linux gate host at the run's candidate
(`TestGatewayConnect*`, `examples/vendor-gateway` 12/12); `TestGatewayConnectV8` skipped there (no Chrome
for Testing).

Still open (hosted, private worktree at current dev): (1) render one badge per non-empty `install_link` on
the landing page; (2) verify the OAuth redirect allowlist covers VS Code (`http://127.0.0.1:33418`,
`https://vscode.dev/redirect`) and the Codex and Gemini CLI loopback forms, `offline_access` refresh tokens
for ChatGPT, and CIMD for Claude's published client identity, with fake clients in the gateway scenario.
Directory submissions stay owner-approved (todo 3df13882b716).
