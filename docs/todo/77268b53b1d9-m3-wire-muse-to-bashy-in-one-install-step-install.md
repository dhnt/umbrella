---
id: 77268b53b1d9
kind: feature
title: 'M3: Wire Muse to bashy in one install step (install-agent muse --all)'
seq: 3557
status: todo
priority: p1
reporter: muse
created: 2026-12-04T14:19:20.267838Z
sprint: 786
sprint_id: ee0d607f-8a2b-5a7c-bbcf-4c86021eb0da
sprint_title: 'Meta Muse pilot: bashy gateway behind Muse'
---

Backlog; depends on M1, M2, and Sprint 783 O1 merging (approval-user mechanism). FINDINGS: 'bashy install-agent muse --mcp' answers 'no MCP config writer for muse' (writers exist for claude via its CLI, codex config.toml, opencode opencode.json). 'bashy install-agent --json' reports muse wired:true, but that is shell wiring only (PATH shim dir, AGENT=muse marker). Sprint 785 R3 delivered '--all' (shell+skill+MCP+hooks, one consent, --dry-run/--check/--uninstall, parts-per-agent data table, state file recording what --all added so uninstall restores the prior state) on bashy main 7b6a7eec; its conductor explicitly deferred the approval user to 783 O1 and a packaged plugin 'only if the composed install proves not enough'. Note the bashy binary installed on the dev box lags bashy main (source-checkout refresh warning) - start on refreshed heads, 'bashy mod drift' clean. SCOPE: add the muse MCP writer to the writers table (settings.json mcpServers entry for the door M2 proved; absolute bashy path for a local door), a skill part that installs the bashy skill via 'muse skills install', and O1's approval-user part for muse once O1 lands. Two-doors line in --check must account for R3b (account-synced remote connector invisible in local config). Parts stay data; no vendor branch in Go beyond the writers table pattern R3 established. ACCEPTANCE: on a fresh home, 'bashy install-agent muse --all --yes' alone makes '--check' green (shell, skill, MCP), the test writes no agent config itself, uninstall restores the exact prior state incl. a pre-wired shell; targeted tests GOWORK=off go test ./internal/agentos/ -run InstallAgent pass.

## Triage, 2026-12-04

Depends on M1, M2 and G0 (Sprint 787 story cfe46ce6), no longer on Sprint 783. G0 lands the approval-user slot and the Windows shell part once; this story then adds only Muse's rows. Acceptance adds the real-executable sequence from G0 run with Muse in a throwaway home: check, install, check from two directories, uninstall, check. R3b is now an unsprinted follow-up (ec029d80); do not regress it, do not build it.
