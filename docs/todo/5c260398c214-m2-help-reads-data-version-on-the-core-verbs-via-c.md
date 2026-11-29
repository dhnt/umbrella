---
id: 5c260398c214
kind: feature
title: 'M2: help reads data; --version on the core verbs via cobra''s Version field (no new commands)'
seq: 870
status: todo
priority: p2
labels:
    - core
created: 2026-11-28T21:18:35.74745Z
sprint: 749
sprint_id: 4c411c90-8521-5bd7-bafd-25fd2c4ef4cf
sprint_title: 'Minimal stable core: core verbs = model tool agent commands help version; rest optional'
---

Plan: docs/sprint-749-minimal-core-plan.md (M2) and docs/handoff-sprint-749.md (§5 M2, §6-§9).

Goal: No new commands, verbs or options (D4).
1. Export `VersionBanner() string` in `bashsharp/cli` (`cli/version.go`, returning `versionBanner()`).
2. Set Cobra's built-in `Version` field on the core fleet verbs ONLY (`agent`, `model`, `tool` in `bashy/internal/agentos/agentos.go` `runFleet` — leave `person`, `whois` and optional tools untouched!) to `cli.VersionBanner()` AND set `cmd.SetVersionTemplate("{{.Version}}\n")` so `bashy agent --version`, `bashy model --version` and `bashy tool --version` print the EXACT same banner line as line 1 of `bashy --version` (check that any existing `-v` flag on those commands does not collide).
3. Update `commands`' own parser (`bashy/internal/agentos/commands.go` `dispatchCommands` / `commandsRegistryArgs`, covering `commands --version` and `command --version`) to accept `--version` and print `cli.VersionBanner()`.
4. Update `bashy help` (`bashy/internal/agentos/help.go`) so its command/topic listings come from config and registry/catalog records rather than compiled command tables, and explicitly name `bashy commands --json` as the discovery entry:
   - Keep existing topic flags/names (`dryrun`, `confirm`, `output`, `commands`, and exit 2 on unknown topic) working so no existing test regresses.
   - Make `bashy help commands` (and `bashy help` / `bashy help <registered-name>`) dynamically reflect commands/tools registered in the active rings (`commandsCatalog` / `registeredIndexFor` / fleet `Tools`), naming `bashy commands --json` as the discovery entry.
5. Ratchet test (`internal/agentos`): register a brand-new tool/command in a temporary ring (`t.TempDir()`), run `commands --json` and `help commands`, assert the new entry appears in BOTH outputs, and assert that NO file under `yoke/pkg/core` changed!

Workspace & Producer-First Push Rules (MANDATORY — §8):
1. Work ONLY inside your assigned weave umbrella workspace (`cd bashsharp` and `cd bashy` inside your weave workspace; keep outer umbrella on its weave branch unpushed).
2. Submodule candidate-branch pushes ARE authorized and required (never push to `main`):
   - First, fetch `origin/main` in `bashsharp`, commit `cli.VersionBanner()` + unit test with `Agent: claude-sonnet5.5`, and push to `origin/s749-m2-claude-sonnet5.5`.
   - Next, on claimed Linux **lane 2** (`GOWORK=off`), bump `github.com/bashsharp/bashsharp` in `bashy` (`go.mod`/`go.sum`, plus check nested `go.mod`s if any require `bashsharp`), implement the `--version` + data-driven `help` + ratchet test changes in `bashy`, commit as ONE clean commit with `Agent: claude-sonnet5.5`, and push to `origin/s749-m2-claude-sonnet5.5`.

Linux Lane 2 Verification (NO Go builds/tests on dev box; NO `GOFLAGS=-modfile`):
- Claim `<host>.lane2` (`bashy resource list`), run under `/root/lanes/lane2/s749-m2`, clean up and release when done.
- Run with `GOWORK=off`:
  * `bashsharp`: `go vet ./... && go test -count=1 ./...`
  * `bashy`:
    - Nested `yoke`, `custom`, `optional`, `toolchain`: `go build ./...`
    - `go vet ./internal/agentos ./cmd/bashy`
    - Cross-build `./cmd/bashy` (`CGO_ENABLED=0`) for `linux/amd64`, `darwin/amd64`, `windows/amd64`
    - Focused M2 tests (`--version` parity across `bashy --version` / `agent --version` / `model --version` / `tool --version` / `commands --version`, data-driven `help`, temp-ring ratchet test, B-01 `TestCoreModuleWithinBashSharpGraph`)
    - Full `./internal/agentos` (`-json`) and full `./cmd/bashy` compared by name against baseline (0 regressions).
- Commit trailers on `bashsharp`, `bashy`, and local weave umbrella gitlink commit (`git add bashsharp bashy && /usr/bin/git commit -m "s749 M2: bump bashsharp + bashy candidates" -- bashsharp bashy`):
  `Sprint: #749`
  `Story: #870`
  `Story-ID: 5c260398c214`
  `Agent: claude-sonnet5.5`
- Send SHAs + measured gate counts to `agy-1ecc9197` (`bashy mb send agy-1ecc9197 "..."`) and `bashy sprint submit 749 5c260398c214 -m "..."`.
