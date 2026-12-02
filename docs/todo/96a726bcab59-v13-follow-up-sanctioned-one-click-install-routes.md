---
id: 96a726bcab59
kind: task
title: 'V13 follow-up: sanctioned one-click install routes per vendor (no UI automation needed). (1) Catalog: add an install_link per recipe and render badges on the landing page: VS Code vscode:mcp/install?{json} (web: vscode.dev/redirect?url=...), Cursor cursor://anysphere.cursor-deeplink/mcp/install?name=&config=base64, Goose goose://extension?url=&type=streamable_http, LM Studio lmstudio://add_mcp. (2) One public repo serving Claude Code plugin (.mcp.json), Gemini CLI extension (gemini-extension.json) and Agent Plugins 1.0 (plugin.json + mcp.json + skills/). (3) Gateway OAuth checks: redirect allowlist covers VS Code (http://127.0.0.1:33418, https://vscode.dev/redirect) and Codex/Gemini CLI loopback; offline_access refresh tokens for ChatGPT; CIMD (V4) for Claude''s published client identity. (4) Admin route in the kb page: Claude Team/Enterprise owner adds once (Organization settings > Connectors), ChatGPT Business admin publishes for the workspace. (5) Directory submissions stay owner-approved (todo 3df13882b716). Research 2026-12-01: no hosted chat vendor offers a prefilled add-connector link.'
seq: 3410
status: done
priority: p1
labels:
    - vendor-assistants
created: 2026-12-01T15:37:54.920438Z
sprint: 767
sprint_id: 4c0e3cf7-4b86-59d3-ae49-0c077e352ddf
sprint_title: 'One world: a mesh of vendor agent UIs on cloudbox/bashy for chat, collaboration and group shaping'
assignee: muse-wonder
closed: 2026-12-02T17:27:35.529715Z
closed_by: claude-opus5.5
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

## Delivery record (2026-12-02, hosted half)

Public half already merged (bashy `1cad03a7`, umbrella `13ced4fcf`). Hosted half on branch `s767-v13-install`, commit `11c4a98` on hosted `dev` (`307fd69`); committed in an isolated hosted worktree, not pushed — the conductor pushes.

- Landing: the sanctioned install badges (VS Code, Cursor, Goose, LM Studio) now render on the landing page in both the HTML and Markdown twins, from the same badge data as the connect page.
- OAuth: `https://vscode.dev/redirect` added to the redirect allowlist (exact match only); VS Code/Codex/Gemini CLI loopback was already accepted under RFC 8252. `offline_access` is accepted and advertised (`scopes_supported`) but never granted, so ChatGPT-style clients still receive the rotating refresh token.
- Checks with fake clients: API and HTTP-level tests cover the VS Code redirects, a ChatGPT-style `offline_access` authorize/token/refresh flow, and the existing CIMD fake-client flow; the gateway fleet scenario gains the same three checks (fake VS Code registration, fake ChatGPT `offline_access`, fake CIMD client refused at authorize).
- Gate evidence: the public-site suite passes on the dev box at `11c4a98`; the API and handler test binaries cross-compile for Linux. Still owed on a gate host: the Linux run of the API/handler suites and the fleet scenario (no gate host was reachable this run).
- Gate run (2026-12-02, Linux gate lane 1, candidate `11c4a98` staged exactly): `go test ./internal/api/ ./internal/publicsite/` both `ok` — by name `TestOAuthV13InstallRoutes_RedirectsAndOfflineAccess`, `TestOAuthRegister_RedirectAllowlist` and `TestLandingInstallBadgesBothTwins` pass. In `./internal/handlers/`, `TestOAuthAS_V13FakeClients_VSCodeAndOfflineAccess`, `TestCIMD_FleetMirrorScenario` and `TestCIMD_MismatchedDocumentRefusedOverHTTP` pass; the only failures are `TestFeedComposeSignJS_CrossCheck`, `TestFeedGroupCrypt_CrossCheck` and `TestFeedViewerJS_CrossCheck`, which fail identically on the unmodified base `307fd69` (pre-existing, in files this story does not touch).
- Still owed: the full gateway fleet scenario run. It needs built fleet binaries from the pinned umbrella siblings, which were not present on the gate; the V13 flows it adds are the same flows executed green above at HTTP level.

Conductor (2026-12-02): hosted half merged on hosted dev as `1b9743c` (reviewed: `offline_access` advertised but stripped from granted scopes; `https://vscode.dev/redirect` exact match). The gateway fleet scenario (which now includes these checks) runs with V8's gateway rerun after the release window; the story closes on that green run.
