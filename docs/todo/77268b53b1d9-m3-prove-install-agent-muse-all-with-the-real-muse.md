---
id: 77268b53b1d9
kind: test
title: 'M3: Prove install-agent muse --all with the real Muse executable (install, check, uninstall)'
seq: 3557
status: done
priority: p0
reporter: muse
created: 2026-12-04T14:19:20.267838Z
assignee: claude-opus5.5
sprint: 801
sprint_id: 8ab842f0-f529-5477-8a09-399f1f8329d6
sprint_title: 'Vendor assistants as the primary interface: Muse and Google setup, and owner-only command tools'
closed: 2026-12-08T00:55:54.864512Z
closed_by: claude-opus5.5
---

Backlog; depends on M1, M2, and Sprint 783 O1 merging (approval-user mechanism). FINDINGS: 'bashy install-agent muse --mcp' answers 'no MCP config writer for muse' (writers exist for claude via its CLI, codex config.toml, opencode opencode.json). 'bashy install-agent --json' reports muse wired:true, but that is shell wiring only (PATH shim dir, AGENT=muse marker). Sprint 785 R3 delivered '--all' (shell+skill+MCP+hooks, one consent, --dry-run/--check/--uninstall, parts-per-agent data table, state file recording what --all added so uninstall restores the prior state) on bashy main 7b6a7eec; its conductor explicitly deferred the approval user to 783 O1 and a packaged plugin 'only if the composed install proves not enough'. Note the bashy binary installed on the dev box lags bashy main (source-checkout refresh warning) - start on refreshed heads, 'bashy mod drift' clean. SCOPE: add the muse MCP writer to the writers table (settings.json mcpServers entry for the door M2 proved; absolute bashy path for a local door), a skill part that installs the bashy skill via 'muse skills install', and O1's approval-user part for muse once O1 lands. Two-doors line in --check must account for R3b (account-synced remote connector invisible in local config). Parts stay data; no vendor branch in Go beyond the writers table pattern R3 established. ACCEPTANCE: on a fresh home, 'bashy install-agent muse --all --yes' alone makes '--check' green (shell, skill, MCP), the test writes no agent config itself, uninstall restores the exact prior state incl. a pre-wired shell; targeted tests GOWORK=off go test ./internal/agentos/ -run InstallAgent pass.

## Triage, 2026-12-04

Depends on M1, M2 and G0 (Sprint 787 story cfe46ce6), no longer on Sprint 783. G0 lands the approval-user slot and the Windows shell part once; this story then adds only Muse's rows. Acceptance adds the real-executable sequence from G0 run with Muse in a throwaway home: check, install, check from two directories, uninstall, check. R3b is now an unsprinted follow-up (ec029d80); do not regress it, do not build it.

## Rescope, 2026-12-06 (after the M2 result on story 676c08bd0974)

The finding this story was filed on is stale. The Muse MCP writer and the skill part have been on bashy main since 2026-12-03 (235b7d2c); `install-agent muse --all` already has shell, MCP and skill parts, and the entry the writer produces was proven with the real Muse executable on 2026-12-06 (a real turn called a bashy tool through it). The dev box binary that reported "no MCP config writer for muse" lagged main.

What is left, and all this story now is:

1. The real-executable sequence in a throwaway home, as a test that needs no account: check, `--all --yes`, check, then Muse started with the echo provider must start the local server and list its tools, uninstall, check. The uninstall must restore the prior state, a pre-wired shell included.
2. Fix only what that sequence shows broken. `--check` on the dev box today reports "mcp: missing" because the MCP part was never run there, not because it is unsupported.

Dropped from this story: writing a new writer or skill part (exist), and the approval-user part (it belongs with G0, Sprint 787 story cfe46ce6, and is not needed to connect Muse). The story no longer waits on G0 or on M1; it waits on nothing. Hooks stay out (M5).

Acceptance: the sequence above passes on the gate host with the real Muse executable; `GOWORK=off go test ./internal/agentos/ -run InstallAgent` passes.

## Note, 2026-12-06

The approval-user part named above moved from G0 to Sprint 787 story G4 (2b6a64e24816), with Sprint 786 story M4 using it for Muse. Sprint 787 story G3 (85bfbf8fd13d) runs the same install sequence for agy: write it once, as data per agent.

## Review in the context of Sprint 808, 2026-12-07

Owner 2026-12-07: review this sprint's stories against the community requirements (docs/design-dhnt-agent-community-requirements.md) and Sprint 808.

Serves requirement 7 (cheap entry): this is the entry path of a person's assistant. Boundary with Sprint 808 story 2 (bashy todo a4b9d464ac09): that story measures bashy's own starter commands in an empty home; this one proves the assistant's setup. Caution for the 'fresh home' acceptance: in Sprint 807 a first bashy command in an empty home with no Go settings inherited fetched the release source and more than 3 GB of Go modules and build cache (bashy todo 7100d31b). Keep the Go module and build cache settings when the test isolates the home (yoke testenv.IsolateHome does), and do not count that download against this story; its cause is 808 story 2's to find. No acceptance change. The skill this installs now names the official dhnt sentence list in its first hop, so a set-up Muse can find the sentences with nothing more to do.

## State on 2026-12-07

bashy `bad76e09` (muse-wonder), merged: TestInstallAgentMuseRealExecutableSequence runs the real muse executable in a throwaway home with its echo provider: check, install --all, check from two directories, muse starts the local bashy server and lists its tools, uninstall restores the earlier state including a pre-wired shell. No account and no model. It skips where muse or bashy is not on the PATH, and it uses the bashy found on the PATH as the server binary.
