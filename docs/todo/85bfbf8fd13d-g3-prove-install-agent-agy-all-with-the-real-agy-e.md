---
id: 85bfbf8fd13d
kind: feature
title: 'G3: Prove install-agent agy --all with the real agy executable; fix the project skill path'
seq: 3564
status: done
priority: p1
reporter: agy
created: 2026-12-04T14:45:14.370773Z
assignee: claude-opus5.5
sprint: 801
sprint_id: 8ab842f0-f529-5477-8a09-399f1f8329d6
sprint_title: 'Vendor assistants as the primary interface: Muse and Google setup, and owner-only command tools'
closed: 2026-12-08T00:55:56.711169Z
closed_by: claude-opus5.5
---

Backlog; depends on G1 and Sprint 783 O1 (merged on bashy main 9fdd9df1; coordinate shared writer-table slot with Sprint 786 M3). FINDINGS (verified 2026-12-04 in internal/agentos/installagent.go): (1) Windows shell shim broken: shimInstaller('agy') writes POSIX #!/bin/sh scripts (bash, sh, zsh) with no Windows .cmd wrapper and prints Unix PATH syntax, failing --all --check on native Windows where agy runs cmd /c or PowerShell. (2) Project skill path bug: agentAllSpecs['agy'].SkillRoot ignores project bool and always writes ~/.gemini/config/skills instead of <workspace>/.agents/skills (documented in antigravity.google/docs/cli/gcli-migration). (3) Local approval opt-in (--app-approval-user) from Sprint 783 O1 currently targets codex only; generalizing it into the mcpWriters table lets agy stdio MCP opt in with one consent. (4) Terminal Sandbox discovery (antigravity.google/docs/sandbox): Antigravity App (Default/Auto) and agy CLI (v1.5.7+ auto mode) isolate shell commands inside OS sandboxes (Seatbelt/namespaces/AppContainer) where ~/.config and ~/.bashy are hidden by default, whereas stdio MCP servers (bashy mcp serve) run OUTSIDE the sandbox with full host access. Owner ruling: MCP + CLI preferred with minimal changes - do NOT rewrite sandbox settings; rely on bashy mcp serve as the primary bridge and emit a 1-line note for optional ~/.bashy + ~/.config/bashy rules if unsandboxed raw CLI state access is desired. SCOPE: fix agy SkillRoot(project) -> .agents/skills; write Windows .cmd shims beside POSIX shims when runtime.GOOS=='windows'; wire agy into the shared writer-table --app-approval-user slot; keep sandbox untouched. ACCEPTANCE: GOWORK=off go test ./internal/agentos/ -run 'TestInstallAgent.*' passes; on fresh homes across macOS, the Linux gate host and the Windows host, bashy install-agent agy --all --yes makes --check green and --all --uninstall restores exact prior state.

## Triage, 2026-12-04

Depends on G1 and G0 (cfe46ce6). G0 does the approval-user slot and the Windows shell part once for every agent; this story keeps the project skill path fix and adds agy's rows. Do not write a .cmd wrapper here: G0 first establishes how agy starts a command on Windows. Acceptance adds the real-executable sequence with agy in a throwaway home.

## Rescope, 2026-12-06 (after the door check on story 9a47658f9127)

The installer already wires agy's shell, skill and MCP parts, and the MCP entry was proven with the real agy executable on 2026-12-06. On the dev box `--all --check` reports "mcp: missing" only because the MCP part was never run there. What is left:

1. The project skill path: `--project` still writes the skill under the user's config, not `.agents/skills` in the workspace (seen in source at bashy 9c8e130e).
2. The real-executable sequence with agy as a test that needs no account: check, `--all --yes`, check, `agy mcp list` shows the entry enabled, uninstall, check; in a throwaway home, then again with `--project` in a scratch workspace. The same sequence as Sprint 786 story M3 (77268b53b1d9) runs for Muse: write it once, as data per agent.

Dropped: agy's row in the approval-user slot (moved with that slot to G4, 2b6a64e24816; not needed to connect), and any `.cmd` wrapper (G0). Waits on nothing; the Windows leg of the sequence waits on G0.

Acceptance: `GOWORK=off go test ./internal/agentos/ -run InstallAgent` passes; the sequence passes on macOS and the Linux gate host with the real agy executable.

## Review in the context of Sprint 808, 2026-12-07

Owner 2026-12-07: review this sprint's stories against the community requirements (docs/design-dhnt-agent-community-requirements.md) and Sprint 808.

Serves requirement 7 (cheap entry) for Google's tools. Same boundary and the same empty-home caution as M3 (77268b53b1d9): keep the Go cache settings in an isolated home; the multi-gigabyte first-use download is Sprint 808 story 2 (bashy todo a4b9d464ac09). No acceptance change. Note for whoever runs it: the agy worker was signed out on the dev box on 2026-12-07, which kept a Google model out of the Sprint 807 tests; a signed-in agy also unblocks Sprint 808 story 6.

## State on 2026-12-07

bashy `dc4e2f6a` (agy-gemini4-carbon; read and merged by the manager). Fixed: with `--project`, agy's skill was exported to the user-level directory; it now goes to `.agents/skills` in the workspace. Proven with the real agy executable in a throwaway home, with no account and no model turn: check, install --all, check, `agy mcp list`, uninstall, check, for the user form and the project form (`TestInstallAgentRealExecutableSequence`; the manager ran it and it passes). NOT proven: the turn hook reaching a running agy session. The worker wrote that as an opt-in test (`TestAgyTurnHookLive`, `BASHY_TEST_LIVE_AGY_HOOK=1`) that copies the signed-in agy token from the real home into a temp home and spends one real model turn. It has not been run: it reads a credential and uses the owner's account, so it waits on the owner's go.
