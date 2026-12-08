---
id: 9a47658f9127
kind: test
title: 'G2: Fake-gateway sign-in test for the Gemini and Antigravity redirects (local doors proven 2026-12-06)'
seq: 3563
status: done
priority: p0
reporter: agy
created: 2026-12-04T14:45:12.572868Z
assignee: claude-opus5.5
sprint: 801
sprint_id: 8ab842f0-f529-5477-8a09-399f1f8329d6
sprint_title: 'Vendor assistants as the primary interface: Muse and Google setup, and owner-only command tools'
closed: 2026-12-08T00:37:13.447916Z
closed_by: claude-opus5.5
---

Backlog; depends on G1. Time-boxed verification spike (sister to Sprint 786 M2). FINDINGS (2026-12-04): (1) Live check 2026-12-01 showed Gemini Custom Connected Apps registers a per-account DCR redirect https://oauth-redirect.googleusercontent.com/r/user_bound_custom-mcp-<user>-<host>, rejected until the hosted allowlist release ships. (2) antigravity.google/docs/mcp documents TWO distinct OAuth clients/callbacks: local surfaces (App/CLI) use client_name 'Google Antigravity', redirect https://antigravity.google/oauth-callback, and support CIMD (https://antigravity.google/oauth/client-metadata.json); Remote Agents (antigravity.google.com / agy --remote-agent) uses client_name 'Google Antigravity Remote', redirect https://antigravity.google.com/oauth/callback, and requires DCR or pre-registered client (no CIMD). (3) Google Workspace business/school accounts are blocked from consumer + Custom MCP in gemini.google.com/apps, whereas Antigravity App/CLI supports Business/GCP SSO with mcp_config.json. (4) Two surface door questions are undocumented by Google: whether Gemini Desktop (macOS/Windows) sees Connected Apps added on Web, and whether Antigravity Remote Agents connects to https://ai.dhnt.io/mcp directly or requires a minimal .antigravity-plugin/plugin.json wrapper in examples/vendor-gateway/plugin/. SCOPE: add loopback fake-gateway OAuth callback/DCR coverage in examples/vendor-gateway for Gemini and both Antigravity redirect URIs (filing a hosted train item if any gateway allowlist entry is still absent); verify Gemini Desktop Connected Apps visibility and Antigravity Remote Agents MCP door; add .antigravity-plugin/plugin.json + mcp_config.json (serverUrl, timeoutSeconds) ONLY if Remote Agents requires a plugin wrapper; document Workspace account routing to Antigravity App/CLI in kb connect-vendor-agent-uis. ACCEPTANCE: fake-gateway OAuth test passes GOWORK=off; each Google remote/desktop/web door is either verified with hosts output or recorded with its concrete dated blocker in connect_recipes.yaml.

## Triage, 2026-12-04

Closure is on the fake-gateway test: the three redirect shapes accepted, a look-alike refused. Its result feeds G2h (bd8d4071), the hosted allowlist change, which is now its own story because the live rejection of 2026-12-01 already shows it is needed. Checks that need the owner's Google account are a credentials go or no-go: ask once, do not wait, record as optional live checks.

## Local doors proven, 2026-12-06; this story reduced to the remote sign-in

Run on the dev box (macOS arm64) with the real agy executable, 1.5.25; bashy main 9c8e130e. One real print-mode turn per door, each asked to call the read-only tool `contacts_list` on the server named `bashy`.

| Door | Entry | Result |
|---|---|---|
| Local stdio, project level | written by `bashy install-agent agy --mcp --project` into `.agents/mcp_config.json` of a scratch workspace | verified 2026-12-06. agy started the server and sent `server/discover` (protocol 2026-07-28), `subscriptions/listen`, `tools/list`, then `tools/call contacts_list`; the turn reported the tool returned, exit code 0. |
| Local stdio, user level | written by `bashy install-agent agy --mcp` in a throwaway home | handshake verified 2026-12-06 (`agy mcp list` shows the entry enabled; `server/discover` and `tools/list` answered). No model turn: agy's sign-in does not carry into a throwaway home. |
| Loopback HTTP | `{"serverUrl":"http://127.0.0.1:PORT/mcp"}`, the shape of the catalog's `agy.cli.entry`, against `bashy mcp serve --transport http` | verified 2026-12-06, same turn, same result. |
| Remote gateway sign-in (Gemini per-user redirect, Antigravity local and remote callbacks) | not run | unverified; this is what the story still owes. |

No defect found in the installer's entry or in the catalog's agy entry. One note: `agy mcp list` does not show a project-level entry that agy does load.

What remains of this story: the fake-gateway sign-in test for the three redirect shapes, a look-alike refused, feeding G2h (bd8d4071). Moved out, not required to set Google's tools up with bashy: the Gemini desktop app's view of connected apps, the Antigravity remote-agents plugin question, and the account-routing page; each stays "unverified" in the catalog (G1) until someone needs it.

## The fixture test, 2026-12-07

bashy `d7a64c7a`: `examples/vendor-gateway/oauth_test.go` (a codex worker). A loopback stand-in models the public registration request and the authorization redirect; Gemini's per-user redirect and both Antigravity redirects are accepted, and a look-alike host is refused with the redirect named. It passes with `GOWORK=off`.

What it is and is not: the stand-in and its allowlist live in the test itself, so this records the expected wire behaviour. It exercises no bashy code and says nothing about what the hosted gateway accepts today. That remains unverified and is story G2h (`bd8d4071`), where the rejection seen on 2026-12-01 still stands.
