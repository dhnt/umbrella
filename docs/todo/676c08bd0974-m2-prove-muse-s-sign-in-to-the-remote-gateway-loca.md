---
id: 676c08bd0974
kind: spike
title: 'M2: Prove Muse''s sign-in to the remote gateway (local stdio and loopback HTTP proven 2026-12-06)'
seq: 3556
status: done
priority: p0
reporter: muse
created: 2026-12-04T14:19:18.836195Z
assignee: claude-opus5.5
sprint: 801
sprint_id: 8ab842f0-f529-5477-8a09-399f1f8329d6
sprint_title: 'Vendor assistants as the primary interface: Muse and Google setup, and owner-only command tools'
closed: 2026-12-08T01:17:04.279346Z
closed_by: claude-opus5.5
---

Backlog; time-boxed spike; depends on M1. Run FIRST: its outcome sizes M3-M6. FINDINGS: bashy has two doors - remote https://ai.dhnt.io/mcp (Streamable HTTP, OAuth 2.1 PKCE + DCR) and local 'bashy mcp serve' over stdio (kb connect-vendor-agent-uis, doors table). Muse's MCP help (1.4.3) documents only streamable-HTTP entries under mcpServers in settings.json plus 'muse mcp login <server>' OAuth; whether its client can spawn a stdio server is unverified. On the dev box today muse uses bashy via CLI+skill only (bashy skill installed and active; settings.json has NO mcpServers entry), and a bare initialize/tools-list probe against 'bashy mcp serve' returned nothing in the probe window - handshake needs confirming with the real client, not a hand probe. SCOPE: (1) add the remote gateway as an mcpServers entry by hand (spike only), run 'muse mcp login', then the kb step-5 verification from inside a muse session: call the hosts tool read-only and report exactly what it returned. (2) determine from muse docs/help/behaviour whether stdio MCP servers are supported; if yes test local 'bashy mcp serve'; if no, record that the local door for muse would need a localhost streamable-HTTP mode - do NOT build it here. (3) record results per door in the M1 catalog rows with dates, including failures verbatim. ACCEPTANCE: each door is 'verified <date>' with the hosts-tool output as evidence, or 'no/unverified' with the concrete blocker named; if a localhost-HTTP serve mode is required, a separate story is filed and flagged core-Go (stop-and-report per Sprint 785 directive 1) instead of being built inside this spike.

## Triage, 2026-12-04

Sprints 783 and 785 are closed, so nothing here waits on them. Closure is on automated evidence (owner rule, 2026-12-04; kb page working-rules-for-agents-who-decides-what): prove each door from inside Muse against the loopback fake gateway that the pairing test already uses, in a throwaway home, with the real Muse executable. A sign-in to the live gateway needs the owner's account, which is a credentials go or no-go: ask once, do not wait on it, and record it as an optional live check.

## Result, 2026-12-06 (local doors proven; remote door still open)

Run on the dev box (macOS arm64) with the real Muse executable, Muse Code 1.4.3, in a throwaway config home; bashy main 9c8e130e. One real headless turn per door (`muse exec`), each asked to call the read-only tool `contacts_list` on the server named `bashy`.

| Door | Entry in Muse's `mcpServers` | Result |
|---|---|---|
| Local stdio | written by `bashy install-agent muse --mcp`: `{"type":"stdio","mode":"optional","command":"<bashy>","args":["mcp","serve"]}` | verified 2026-12-06. Muse started the server and sent `initialize`, `notifications/initialized`, `tools/list` (113 tools returned), then `tools/call contacts_list`; the turn reported `mcp__bashy.contacts_list` returned, exit code 0. |
| Local loopback HTTP | `{"type":"streamable-http","url":"http://127.0.0.1:PORT/mcp"}` against `bashy mcp serve --transport http` | verified 2026-12-06, same turn, same result. The mode already exists in bashy; no core story is needed. |
| Remote gateway (OAuth through `muse mcp login`) | not run | unverified. The transport is the one proven above; what is unproven is the OAuth sign-in (PKCE and client registration) against the fake gateway. |

Findings:

1. Muse accepts stdio MCP servers although its help names only streamable-HTTP entries. The installer's existing entry works unchanged.
2. Muse silently ignores an entry whose type is spelled `streamable_http` (underscore): no request reaches the server, no warning is printed, and the turn sees no tool. `streamable-http`, `http` and an entry with no type all connect. The catalog's `muse.cli.entry` uses the underscore spelling.
3. Muse reads its user settings from `muse/settings.json` under the config home (the path the installer's writer uses). A `.muse/settings.json` in the workspace was not read (trusted workspace, same probe that connects from the config home). The same file under the home directory was not contacted either, in a weaker probe that also replaced the home directory. The catalog's `muse.cli.settings_file` names `.muse/settings.json`, so `bashy connect --gateway muse` writes a file Muse does not read, with a type Muse ignores.
4. A hand probe of `bashy mcp serve` recorded earlier as "returned nothing" was a probe defect: the real client's handshake succeeds.

What remains of this story: the remote door's sign-in against the fake gateway, after M1 corrects the entry (finding 2 and 3). Findings 2 and 3 go to M1; the install proof goes to M3.

## Manager brief, 2026-12-07 (Sprint 801, claude-opus5.5)

What is left: Muse's sign-in to the remote door, proven against a loopback fake gateway with the real Muse executable, in a throwaway home, with no account and no model (use `muse exec --provider echo`).

- Start from `TestGatewayConnectCatalogMuseFakeGateway` in bashy `internal/agentos/connect_gateway_test.go`. It already shows that the entry written by `bashy connect --gateway muse --cli` reaches a fake `/mcp`. Add a test, or extend that one, so the fake gateway requires a bearer token and serves what an OAuth 2.1 client needs: protected-resource metadata, authorization-server metadata, dynamic client registration, `/authorize` (it approves automatically and redirects to the client's loopback callback) and `/token` with a PKCE check. If a loopback fake gateway already exists elsewhere in the repository, such as the pairing test's, reuse it.
- Drive `muse mcp login <server>` with no person present. Find out how Muse opens the authorization URL (a browser opener variable, a printed URL, a callback port) and follow it over HTTP from the test. Then a `muse exec` turn must reach `/mcp` with the issued token. Assert on what the fake gateway saw: registration, a PKCE challenge, the token exchange, and an authorised `initialize` and `tools/list`.
- If Muse cannot complete the sign-in without a person, the story closes by naming that blocker with evidence: the exact command, its output, and Muse's version. In that case write no workaround.
- Skip with a logged reason when muse is not on PATH. No vendor name in Go product code; test data may name muse.

Verify: `GOWORK=off go test -count=1 ./internal/agentos/ -run 'TestGatewayConnectCatalogMuse'`.
