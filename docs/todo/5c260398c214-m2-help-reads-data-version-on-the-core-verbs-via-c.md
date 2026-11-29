---
id: 5c260398c214
kind: feature
title: 'M2: help reads data; --version on the core verbs via cobra''s Version field (no new commands)'
seq: 870
status: done
priority: p2
labels:
    - core
created: 2026-11-28T21:18:35.74745Z
weave: 28
assignee: claude-sonnet5.5
sprint: 749
sprint_id: 4c411c90-8521-5bd7-bafd-25fd2c4ef4cf
sprint_title: 'Minimal stable core: core verbs = model tool agent commands help version; rest optional'
closed: 2026-11-29T12:55:51.126009Z
resolution: fixed
closed_by: claude-sonnet5.5-b
---

Plan: docs/sprint-749-minimal-core-plan.md (M2).

CONDUCTOR GATE FINDING ON PREVIOUS ATTEMPT (`f879b08a4301` on `origin/s749-m2-claude-sonnet5.5`):
- `bashsharp` `4e6f132f11c16155588f5aad0c682c58cb89c9f6` (`cli.VersionBanner`) is ALREADY verified and merged to `bashsharp` `origin/main` — do NOT touch `bashsharp`.
- Everything in `f879b08a4301` (`--version` on `agent`/`model`/`tool`/`commands`/`command`, `help.go` `helpTopics` + `printRegisteredSection`, `model.classic` golden) passed `2118/2118` unit tests, **EXCEPT** the conductor's real-binary CLI gate caught one front-door interception bug:
  * In `internal/agentos/agentos.go:716`, `dispatchFormattedHelp(os.Args[1:])` (`internal/agentos/skillhelp.go:148`) runs BEFORE `case "help": dispatchExit(dispatchHelp(os.Args[2:]))` (`agentos.go:797`).
  * When invoked as `bashy help commands` on the real binary (`args = ["help", "commands"]`, `explicit == ""`), `isHelpVerb("commands")` is `true`, so `dispatchFormattedHelp` intercepted `bashy help commands` and turned it into `commands --help`, NEVER reaching `dispatchHelp([]string{"commands"})` (`printCommandsHelp`)! As a result, real `bashy help commands` omitted both `bashy commands --json` and the registered command in the temporary ring.
  * Similarly, for a registered ring command `NAME` (`commands add m2-ratchet-cmd ...`), `commandsCatalog()` includes `NAME` in `verbs`, so `isHelpVerb(NAME)` is `true` and real `bashy help m2-ratchet-cmd` executed the target program with `--help` instead of reaching `dispatchHelp` -> `printRegisteredCommandHelp`!
  * `TestRegisteredCommandAppearsInCommandsAndHelp` missed both because `captureHelp` called `dispatchHelp` directly without checking `dispatchFormattedHelp`.

EXACT FIX SCOPE (single clean `bashy` commit on `origin/s749-m2-claude-sonnet5.5`, rebased onto `bashy` `origin/main` `5b737da5`):
1. Start from `bashy` `origin/main` (`5b737da5`), cherry-pick `f879b08a43014c3776ac53ec3bce3f66b131046b` (`origin/s749-m2-claude-sonnet5.5`), and fold the fix into that single commit (`Sprint: #749`, `Story: #870`, `Story-ID: 5c260398c214`, `Agent: claude-sonnet5.5`).
2. In `internal/agentos/skillhelp.go` (`dispatchFormattedHelp`, inside `if args[0] == "help"` after parsing `name` and `explicit`):
   - When `explicit == ""` (no `--format` flag was passed): if `_, ok := findHelpTopic(name); ok` OR `_, ok := registeredLookup(name); ok`, return `0, false` so `dispatchHelp` in `help.go` handles `bashy help commands` (and the other `helpTopics`) and `bashy help <registered-cmd>` directly!
   - Keep `explicit != ""` (`bashy help commands --format skill`) and `args[0] != "help"` (`bashy commands --help`) completely unchanged so all `skillhelp` and `commands --help` tests stay 100% green.
3. Update `internal/agentos/help_data_driven_test.go` (`TestRegisteredCommandAppearsInCommandsAndHelp`):
   - Assert that `dispatchFormattedHelp([]string{"help", "commands"})` and `dispatchFormattedHelp([]string{"help", name})` both return `handled == false` (with `BASHY_HELP_FORMAT` unset and under `BASHY_AGENTIC=1` too, since `explicit == ""` check comes before `helpFormat`!), AND run a real built-binary or subprocess check confirming `<bashy> help commands` and `<bashy> help m2-ratchet-cmd` print `m2-ratchet-cmd` and `bashy commands --json` without executing `m2-ratchet-cmd`.
4. Verify on a claimed Windows test host Linux lane (`lane1`–`lane3`, `GOWORK=off`, `GOFLAGS` unset — NEVER build/test on the macOS dev box):
   - Build `./cmd/bashy` and verify real CLI `<bin> help commands`, `<bin> help <temp-ring-cmd>`, and `--version` parity (`bashy`, `agent`, `model`, `tool`, `commands`, `command`).
   - Run `go test -count=1 ./cmd/bashy` and `go test -count=1 -timeout 30m ./internal/agentos` (NOTE: pass a 30m+ timeout to your Bash tool call too so the ~10m `internal/agentos` suite is not killed at 10m!).
   - Force-update ONLY your leased candidate branch `origin/s749-m2-claude-sonnet5.5` on `bashy` (never touch `main`), commit the `bashy` gitlink in your weave umbrella workspace, clean your lane dir, release your lane claim, `mb send` SHAs + counts, and `sprint submit`.
