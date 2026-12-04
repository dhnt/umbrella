---
id: 05c001dd93da
kind: feature
title: 'G1: Record Google native non-IDE surfaces (agy, gemini, spark) and exclusions as catalog data'
seq: 3562
status: todo
priority: p0
reporter: agy
created: 2026-12-04T14:45:10.781674Z
sprint: 787
sprint_id: dd73f5d9-4779-5a23-b8e7-0b8f100871d0
sprint_title: 'Google native pilot: bashy gateway behind Antigravity and Gemini'
---

Backlog; depends on nothing. OWNER RULINGS (2026-12-04): (1) Disregard legacy tools (@google/gemini-cli) - support only latest durable Google tools that will not be phased out soon, preferring MCP + CLI with minimal changes. (2) Google native tools only - NO IDEs (exclude Antigravity IDE, third-party IDE extensions, ACP, Firebase Studio). FINDINGS (verified 2026-12-04 against antigravity.google/docs, gemini.google/desktop, support.google.com/gemini/answer/17209137, and internal/agentos/connect_recipes.yaml): (a) agy in connect_recipes.yaml is L0 kind:cli with no desktop block, no launch URL, no R1 surfaces, no not_targeted rows, and a stale note claiming url loads no tools (mcp.md confirms both serverUrl and url work for Streamable HTTP; only legacy httpUrl and SSE fail). Yet Antigravity App (v2.38, standalone desktop app independent of any IDE) ships on macOS 13+ (arm64/x64), Windows 10/11 (x64/arm64), Linux (glibc 2.28+, x64/arm64) and Googlebook, with two native layouts (Knowledge Work for everyday users and Software Engineering) sharing ~/.gemini/config/mcp_config.json and rendering io.modelcontextprotocol/ui cards (v2.34+); Antigravity CLI (agy v1.5+) ships natively on macOS/Linux/Windows with agy mcp add; Antigravity Web (antigravity.google.com) offers Remote Agents and Remote Control PWA. (b) gemini in connect_recipes.yaml has no R1 surfaces or not_targeted rows and retains a stale cli: [gemini, mcp, add, ...] block pointing to superseded gemini-cli; Gemini Desktop ships on macOS 15+ Apple Silicon and Windows 10+ (Linux: none) with local_mcp and remote custom apps undocumented. (c) docs/client-setup-gemini.md lists only vertexaisearch.cloud.google.com/oauth-redirect and local agy callback, omitting Gemini's live per-user oauth-redirect.googleusercontent.com callback and Antigravity Remote's antigravity.google.com/oauth/callback. SCOPE: update connect_recipes.yaml for agy (terminal, desktop-chat [Knowledge Work], desktop-agent [SWE], web, plus desktop/launch/not_targeted), gemini (web, mobile, desktop-chat if verified or honest unknown, remove legacy gemini-cli cli block, add not_targeted rows for gemini-cli [superseded], Antigravity IDE [superseded], IDE extensions/ACP [third-party host], Firebase Studio/Jules/Gemini in Chrome/Workspace [closed], Mariner [preview], SSE/httpUrl [deprecated]), and spark (reuse: gemini); update docs/client-setup-gemini.md redirect table. No Go names a vendor. ACCEPTANCE: GOWORK=off go test ./internal/agentos/ -run 'TestGatewayConnectCatalog.*' passes; bashy connect --list [--json] prints Google surface profiles and exclusions.
