---
id: 05c001dd93da
kind: feature
title: 'G1: Record Google''s doors as measured, remove the superseded Gemini command block, list exclusions'
seq: 3562
status: done
priority: p0
reporter: agy
created: 2026-12-04T14:45:10.781674Z
assignee: claude-opus5.5
sprint: 801
sprint_id: 8ab842f0-f529-5477-8a09-399f1f8329d6
sprint_title: 'Vendor assistants as the primary interface: Muse and Google setup, and owner-only command tools'
closed: 2026-12-08T00:37:11.46375Z
closed_by: claude-opus5.5
---

Backlog; depends on nothing. OWNER RULINGS (2026-12-04): (1) Disregard legacy tools (@google/gemini-cli) - support only latest durable Google tools that will not be phased out soon, preferring MCP + CLI with minimal changes. (2) Google native tools only - NO IDEs (exclude Antigravity IDE, third-party IDE extensions, ACP, Firebase Studio). FINDINGS (verified 2026-12-04 against antigravity.google/docs, gemini.google/desktop, support.google.com/gemini/answer/17209137, and internal/agentos/connect_recipes.yaml): (a) agy in connect_recipes.yaml is L0 kind:cli with no desktop block, no launch URL, no R1 surfaces, no not_targeted rows, and a stale note claiming url loads no tools (mcp.md confirms both serverUrl and url work for Streamable HTTP; only legacy httpUrl and SSE fail). Yet Antigravity App (v2.38, standalone desktop app independent of any IDE) ships on macOS 13+ (arm64/x64), Windows 10/11 (x64/arm64), Linux (glibc 2.28+, x64/arm64) and Googlebook, with two native layouts (Knowledge Work for everyday users and Software Engineering) sharing ~/.gemini/config/mcp_config.json and rendering io.modelcontextprotocol/ui cards (v2.34+); Antigravity CLI (agy v1.5+) ships natively on macOS/Linux/Windows with agy mcp add; Antigravity Web (antigravity.google.com) offers Remote Agents and Remote Control PWA. (b) gemini in connect_recipes.yaml has no R1 surfaces or not_targeted rows and retains a stale cli: [gemini, mcp, add, ...] block pointing to superseded gemini-cli; Gemini Desktop ships on macOS 15+ Apple Silicon and Windows 10+ (Linux: none) with local_mcp and remote custom apps undocumented. (c) docs/client-setup-gemini.md lists only vertexaisearch.cloud.google.com/oauth-redirect and local agy callback, omitting Gemini's live per-user oauth-redirect.googleusercontent.com callback and Antigravity Remote's antigravity.google.com/oauth/callback. SCOPE: update connect_recipes.yaml for agy (terminal, desktop-chat [Knowledge Work], desktop-agent [SWE], web, plus desktop/launch/not_targeted), gemini (web, mobile, desktop-chat if verified or honest unknown, remove legacy gemini-cli cli block, add not_targeted rows for gemini-cli [superseded], Antigravity IDE [superseded], IDE extensions/ACP [third-party host], Firebase Studio/Jules/Gemini in Chrome/Workspace [closed], Mariner [preview], SSE/httpUrl [deprecated]), and spark (reuse: gemini); update docs/client-setup-gemini.md redirect table. No Go names a vendor. ACCEPTANCE: GOWORK=off go test ./internal/agentos/ -run 'TestGatewayConnectCatalog.*' passes; bashy connect --list [--json] prints Google surface profiles and exclusions.

## Rescope, 2026-12-06 (after the door check on story 9a47658f9127)

Reduced to what a person setting Google's tools up with bashy meets:

1. Record the doors as measured, dated, with the evidence on 9a47658f9127: agy local stdio verified, agy loopback HTTP verified, remote sign-in unverified until G2 and G2h. Surfaces rows only for what was measured (agy terminal) or is documented by Google (Gemini web and mobile); everything else stays "unverified", never guessed.
2. Remove the Gemini entry's command block that calls the superseded Gemini command line (`gemini mcp add`), so `bashy connect --gateway gemini` no longer points a person at a tool the owner ruled out.
3. Correct the redirect list in `client-setup-gemini.md` once G2 names the shapes.
4. The `not_targeted` rows for the excluded tools, as planned.

Moved out: rows for the two Antigravity app layouts, Antigravity Web, the Gemini desktop app and Spark beyond what the catalog already says. They are added when measured, by whoever measures them.

Acceptance: schema test passes; `bashy connect --gateway --list` shows the Google entries and exclusions; no Go names a vendor.

## State on 2026-12-07

bashy `07c5a862` and `e6413a5a` (a codex worker), merged with a review fix: agy's doors recorded as measured, the superseded Gemini command block removed, exclusions listed. Six exclusion rows were left out because their cited sources are in neither this story nor the earlier catalog and nothing shows they were read: IDE extensions and ACP, Firebase Studio, Jules, Gemini in Chrome, Google Workspace, Project Mariner. Add each when a source is confirmed. Not done: the redirect table in docs/client-setup-gemini.md.
