---
id: 676c08bd0974
kind: spike
title: 'M2: Prove which bashy doors Muse can use (remote HTTP, local stdio or localhost HTTP)'
seq: 3556
status: todo
priority: p0
reporter: muse
created: 2026-12-04T14:19:18.836195Z
sprint: 786
sprint_id: ee0d607f-8a2b-5a7c-bbcf-4c86021eb0da
sprint_title: 'Meta Muse pilot: bashy gateway behind Muse'
---

Backlog; time-boxed spike; depends on M1. Run FIRST: its outcome sizes M3-M6. FINDINGS: bashy has two doors - remote https://ai.dhnt.io/mcp (Streamable HTTP, OAuth 2.1 PKCE + DCR) and local 'bashy mcp serve' over stdio (kb connect-vendor-agent-uis, doors table). Muse's MCP help (1.4.3) documents only streamable-HTTP entries under mcpServers in settings.json plus 'muse mcp login <server>' OAuth; whether its client can spawn a stdio server is unverified. On the dev box today muse uses bashy via CLI+skill only (bashy skill installed and active; settings.json has NO mcpServers entry), and a bare initialize/tools-list probe against 'bashy mcp serve' returned nothing in the probe window - handshake needs confirming with the real client, not a hand probe. SCOPE: (1) add the remote gateway as an mcpServers entry by hand (spike only), run 'muse mcp login', then the kb step-5 verification from inside a muse session: call the hosts tool read-only and report exactly what it returned. (2) determine from muse docs/help/behaviour whether stdio MCP servers are supported; if yes test local 'bashy mcp serve'; if no, record that the local door for muse would need a localhost streamable-HTTP mode - do NOT build it here. (3) record results per door in the M1 catalog rows with dates, including failures verbatim. ACCEPTANCE: each door is 'verified <date>' with the hosts-tool output as evidence, or 'no/unverified' with the concrete blocker named; if a localhost-HTTP serve mode is required, a separate story is filed and flagged core-Go (stop-and-report per Sprint 785 directive 1) instead of being built inside this spike.

## Triage, 2026-12-04

Sprints 783 and 785 are closed, so nothing here waits on them. Closure is on automated evidence (owner rule, 2026-12-04; kb page working-rules-for-agents-who-decides-what): prove each door from inside Muse against the loopback fake gateway that the pairing test already uses, in a throwaway home, with the real Muse executable. A sign-in to the live gateway needs the owner's account, which is a credentials go or no-go: ask once, do not wait on it, and record it as an optional live check.
