---
id: 54571d421c1b
kind: feature
title: 'M1: Fix the catalog''s Muse entry (type spelling, settings path), then separate Muse from Meta AI'
seq: 3555
status: done
priority: p0
reporter: muse
created: 2026-12-04T14:19:00.836926Z
assignee: claude-opus5.5
sprint: 801
sprint_id: 8ab842f0-f529-5477-8a09-399f1f8329d6
sprint_title: 'Vendor assistants as the primary interface: Muse and Google setup, and owner-only command tools'
closed: 2026-12-08T00:37:09.641454Z
closed_by: claude-opus5.5
---

Backlog; depends on nothing. FINDINGS (verified 2026-12-04 on the dev box, Muse 1.4.3): connect_recipes.yaml has ONE entry 'muse:' (level L0, kind assistant) that conflates two products: (a) Muse, Meta AI's consumer assistant - no custom connector by URL on any plan, Meta AI Connectors early access applied 2026-12-01 (kb connect-vendor-agent-uis); desktop row is the Meta AI app, macOS only, Windows/Linux none, local_mcp unknown, remote no. (b) Muse, Meta's terminal coding agent (the daily-driver UI of the owner's strategy) - its suggested cli block (mcpServers, streamable_http) sits inside the assistant entry. Muse surfaces verified: terminal TUI, 'muse exec' headless, 'muse serve' MSP session host over stdio with 'muse schema' export; NO muse-owned desktop/mobile/browser app exists. MCP client: streamable-HTTP entries under mcpServers in settings.json, OAuth via 'muse mcp login/logout'; stdio MCP client support unverified (help names only streamable-HTTP). Extensions: skills lifecycle incl. 'muse skills install/import --from claude|codex', plugins+marketplaces+hooks, peer-session messaging, workflows/subagents, approval modes + sandbox. Sprint 785 R1 wrote surfaces rows for Anthropic and OpenAI only; muse has none, so 785's claim that the Meta pilot costs 'one catalog row, no new code' is untested for muse. SCOPE: split into two entries (consumer assistant stays L0 blocked with a dated vendor-recheck; new Muse entry kind cli) and write R1-style surfaces rows for Muse: terminal, headless exec, MSP-embedded; per surface door, elicitation/approval mode, cards, push, install route, each with source and date. Verify Muse actually installs and runs on the Windows host and a Linux host (by role) before recording those OS rows; unknown stays 'unverified', never guessed. No Go names a vendor. ACCEPTANCE: schema test passes; 'bashy connect --gateway --list' shows both Meta entries distinctly; every Muse OS claim is backed by a dated run or marked unverified.

## Rescope, 2026-12-06 (after the M2 result on story 676c08bd0974)

No longer waits on nothing: it now carries two defects the M2 run found, and they come first because they are what stops Muse reaching the gateway today.

1. Fix the Muse command-line block in the catalog: the entry type is `streamable-http` (Muse 1.4.3 silently ignores `streamable_http`), and the settings file is `muse/settings.json` under the config home, the path the installer's writer already uses. Add a test that the catalog's file and the installer's file are the same path, so they cannot drift again.
2. Split the entry as planned: Meta AI consumer assistant (L0, blocked, dated re-check) and Muse (kind cli).
3. Record the doors as measured, with the date and the evidence on 676c08bd0974: local stdio verified, local loopback HTTP verified, remote gateway unverified until its sign-in is proven. Surfaces rows: terminal and headless only.

Moved out, not required to set Muse up: the row for Muse embedded behind its session protocol (todo 2e09ba5b5143 owns that question), and the Windows and Linux verification, which becomes a follow-up once the macOS path is green. Until then those systems stay "unverified" in the catalog.

Acceptance: schema test passes; `bashy connect --gateway --list` shows both Meta entries; `bashy connect --gateway muse` against the fake gateway writes an entry that the real Muse executable connects to (a request reaches the gateway); no vendor name in Go.

## Built on 2026-12-07

bashy `159525ba` and the two commits before it (muse-wonder; read and merged by the manager). The rescope's three items: the Muse command-line block now uses the entry type `streamable-http` and the settings file under the config home, with a test that the catalog's file and the installer's file are the same path; the entry is split into Meta AI (consumer assistant, blocked, dated re-check) and Muse (kind cli); the doors are recorded as measured, with terminal and headless surfaces, the remote gateway unverified, and Windows and Linux unverified. No Go code names a vendor. Not done here: a run of Muse on a Windows or Linux host.
