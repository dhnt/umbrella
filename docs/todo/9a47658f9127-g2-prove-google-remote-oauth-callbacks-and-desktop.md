---
id: 9a47658f9127
kind: spike
title: 'G2: Prove Google remote OAuth callbacks and desktop/web MCP doors (Gemini, Spark, Antigravity)'
seq: 3563
status: todo
priority: p0
reporter: agy
created: 2026-12-04T14:45:12.572868Z
sprint: 787
sprint_id: dd73f5d9-4779-5a23-b8e7-0b8f100871d0
sprint_title: 'Google native pilot: bashy gateway behind Antigravity and Gemini'
---

Backlog; depends on G1. Time-boxed verification spike (sister to Sprint 786 M2). FINDINGS (2026-12-04): (1) Live check 2026-12-01 showed Gemini Custom Connected Apps registers a per-account DCR redirect https://oauth-redirect.googleusercontent.com/r/user_bound_custom-mcp-<user>-<host>, rejected until the hosted allowlist release ships. (2) antigravity.google/docs/mcp documents TWO distinct OAuth clients/callbacks: local surfaces (App/CLI) use client_name 'Google Antigravity', redirect https://antigravity.google/oauth-callback, and support CIMD (https://antigravity.google/oauth/client-metadata.json); Remote Agents (antigravity.google.com / agy --remote-agent) uses client_name 'Google Antigravity Remote', redirect https://antigravity.google.com/oauth/callback, and requires DCR or pre-registered client (no CIMD). (3) Google Workspace business/school accounts are blocked from consumer + Custom MCP in gemini.google.com/apps, whereas Antigravity App/CLI supports Business/GCP SSO with mcp_config.json. (4) Two surface door questions are undocumented by Google: whether Gemini Desktop (macOS/Windows) sees Connected Apps added on Web, and whether Antigravity Remote Agents connects to https://ai.dhnt.io/mcp directly or requires a minimal .antigravity-plugin/plugin.json wrapper in examples/vendor-gateway/plugin/. SCOPE: add loopback fake-gateway OAuth callback/DCR coverage in examples/vendor-gateway for Gemini and both Antigravity redirect URIs (filing a hosted train item if any gateway allowlist entry is still absent); verify Gemini Desktop Connected Apps visibility and Antigravity Remote Agents MCP door; add .antigravity-plugin/plugin.json + mcp_config.json (serverUrl, timeoutSeconds) ONLY if Remote Agents requires a plugin wrapper; document Workspace account routing to Antigravity App/CLI in kb connect-vendor-agent-uis. ACCEPTANCE: fake-gateway OAuth test passes GOWORK=off; each Google remote/desktop/web door is either verified with hosts output or recorded with its concrete dated blocker in connect_recipes.yaml.

## Triage, 2026-12-04

Closure is on the fake-gateway test: the three redirect shapes accepted, a look-alike refused. Its result feeds G2h (bd8d4071), the hosted allowlist change, which is now its own story because the live rejection of 2026-12-01 already shows it is needed. Checks that need the owner's Google account are a credentials go or no-go: ask once, do not wait, record as optional live checks.
