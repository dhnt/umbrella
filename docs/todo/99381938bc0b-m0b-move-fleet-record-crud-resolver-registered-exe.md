---
id: 99381938bc0b
kind: refactor
title: 'M0b: move fleet record CRUD + resolver/registered exec into yoke/core (binmgr behind an interface)'
seq: 875
status: done
priority: p1
labels:
    - core
created: 2026-11-28T21:28:39.606491Z
assignee: codex-gpt6.2-sol
sprint: 749
sprint_id: 4c411c90-8521-5bd7-bafd-25fd2c4ef4cf
sprint_title: 'Minimal stable core: core verbs = model tool agent commands help version; rest optional'
closed: 2026-11-29T10:09:22.428705Z
closed_by: agy-1ecc9197
---

Plan: docs/sprint-749-minimal-core-plan.md (M0b) and docs/handoff-sprint-749.md (§4, §5 M0b, §6-§8).

Goal: MOVE ONLY. Move the 9 named fleet record/CRUD files from `yoke/pkg/fleet` plus bashy's `commandResolverFor` and `registeredHandler` into `github.com/qiangli/yoke/pkg/core` (putting `binmgr` installation behind an interface outside the core). Preserve behavior, on-disk YAML, and middleware order. No new commands, verbs or options.

Workspace & Base Rules (MANDATORY — read docs/handoff-sprint-749.md §8):
1. Work ONLY inside your assigned weave umbrella workspace (`cd yoke` and `cd bashy` inside your weave workspace). NEVER create an external worktree outside your weave workspace.
2. DO NOT copy diffs from prior weave runs (#18/#22): those moved 50+ optional files into `pkg/core` and are discarded. Start cleanly:
   - In `yoke`: fetch `origin main s749-m0b`. Start from `origin/s749-m0b` (`3e94ae7c442b79296b3829cc2ac015209c0daed0`, 1 commit ahead of `origin/main` `9a8cf9c7` that already moved `pkg/assetring` and `pkg/ref` into `pkg/core/assetring` and `pkg/core/ref` with thin aliases). Squash `3e94ae7c` + your M0b changes into ONE clean commit on `origin/main` (`9a8cf9c7`) with `Agent: codex-gpt6.2-sol` so all M0b commits carry your assigned worker identity!
   - In `bashy`: fetch `origin main` and start cleanly from `origin/main`.

Strict Scope Ruling — Which Files Move vs Which Files Stay (§8.6):
1. MOVE into `yoke/pkg/core` (e.g. `pkg/core/fleet` + `pkg/core/registered`, plus minimal pure-stdlib `pkg/core/atlas` vocabulary constants referenced by `commands.go`, updating `yoke/pkg/atlas/packages.go` census for any new `pkg/core/...` package):
   - ONLY the **9 named files** from `yoke/pkg/fleet`:
     `types.go`, `catalog.go`, `write.go`, `setpath.go`, `overlay.go`, `resolve.go`, `kind_records.go`, `kind_verbs.go`, `commands.go`
   - Plus `commandResolverFor` (`bashy/internal/agentos/dagmake.go:437`) and `registeredHandler` (`bashy/internal/agentos/registered.go:331` + minimal registered lookup/argv execution helper) using `github.com/qiangli/bash/interp` (allowed in the Bash# module graph per B-01 `TestCoreModuleWithinBashSharpGraph`).
2. STAY in `yoke/pkg/fleet` (optional — MUST NOT move into `pkg/core`):
   - Cloud overlay/sync, live probes, `spacetime`, `binmgr`, `person`/`whois`, `acpadapter.go`, `active.go`, `adapters.go`, `apps.go`, `bsh.go`, `catalog_memo.go`, `clipin.go`, `clone.go`, `command_applicability.go`, `decorate.go`, `events*.go`, `integration.go`, `managed.go`, `offer.go`, `reader_*.go`, `retire.go`, `service.go`, `toolcommand.go`, `usage*.go`, `verify.go`, `workers.go`, and the 200-YAML embedded baseline.
   - How to bridge cleanly in Go without moving those files:
     * Embed `*corefleet.Catalog` inside `fleet.Catalog` (or delegate) and wire optional catalog extensions (memo, seeds/BSH/cloud rings, validation hooks, `binmgr` Ensure installer callback) via narrow option/hook functions on `corefleet`.
     * Keep `download.url` as data in `corefleet`; `binmgr` performs installation outside `pkg/core` via an installer interface/callback.
     * Where Go forbids declaring receiver methods on aliased `Tool`/`Model`/`Agent`/`Command` in `yoke/pkg/fleet` (`managed.go`, `active.go`, `acpadapter.go`, `toolcommand.go`, `command_applicability.go`, etc.), either dispatch optional behavior via hook functions registered by `pkg/fleet` or convert those few optional helpers to `pkg/fleet` package functions and update their ~15 call sites inside `yoke/pkg/{agentlaunch,bus,chat,cligw,fleet}` in the same commit — NEVER pull optional files into `pkg/core`!

Producer-First Push & Linux Lane Verification (NO Go builds/tests on the dev box; NEVER use `GOFLAGS=-modfile` on `bashy` tests):
1. Claim Linux **lane 2** on the Windows test host (`bashy resource list` shows `<host>.lane2`; claim with `bashy claim <host>.lane2 --story 749/99381938bc0b --intent "s749 M0b gates"`, run under `/root/lanes/lane2/s749-m0b`, clean up and release when done).
2. Push producer candidate branch FIRST: push `yoke` to `origin/s749-m0b-codex-gpt6.2-sol` (NEVER push to `main`).
3. On the Linux lane (`GOWORK=off`), bump `bashy` to that exact pushed `yoke` commit pseudo-version in root `go.mod` AND all 4 nested `go.mod`s (`yoke`, `custom`, `optional`, `toolchain` — bump ONLY real requires: `yoke`, `external/otel`, `pkg/llmgw`, `pkg/oci`, `pkg/provider`, `pkg/core`; NEVER bump replace-target forks!) AND update the yoke SHA in `internal/agentos/src_mount.go`.
4. Push `bashy` candidate branch `origin/s749-m0b-codex-gpt6.2-sol` (NEVER push to `main`).
5. Run full gates on the Linux lane with `GOWORK=off` (NO `GOFLAGS`, NO `-modfile`, NO local replaces — `-modfile` leaks into child `go` commands in `agentos` tests!):
   - `yoke`: `cd pkg/core && go vet ./... && go test -count=1 ./...`; `cd ../.. && go vet ./pkg/src ./pkg/fleet && go test -count=1 ./pkg/src ./pkg/fleet` (note `pkg/atlas` has pre-existing `pkg/offer`+`pkg/sharedfiles` census todo `5f0279c455c0`; verify no new census failure).
   - `bashy`:
     * B-01 `TestCoreModuleWithinBashSharpGraph`, `TestCommandKind`, `TestAtlasViews`, `TestSrcPinsMatchLinkedModules`
     * Negative probe: adding `github.com/google/uuid` to `yoke/pkg/core` fails `TestCoreModuleWithinBashSharpGraph` naming `google/uuid`
     * Cache probe (§4.2): after optional-package touch AND upgrading `github.com/ProtonMail/go-crypto@latest`, `go test` of `github.com/qiangli/yoke/pkg/core/...` reports `(cached)` AND `go build -x` compiles 0 core packages (while control `pkg/fleet` recompiles)
     * Nested `yoke`, `custom`, `optional`, `toolchain`: `go build ./...`
     * Cross-build `./cmd/bashy` (`CGO_ENABLED=0`) for `linux/amd64`, `darwin/amd64`, `windows/amd64`
     * Full packages: `go test -count=1 -timeout 30m -json ./internal/agentos` and `go test -count=1 -timeout 30m ./cmd/bashy` (compare failing test names with baseline: 0 regressions allowed).
6. Commit trailers required on `yoke`, `bashy`, and your weave umbrella gitlink commit (`git add yoke bashy && /usr/bin/git commit -m "s749 M0b: bump yoke + bashy candidates" -- yoke bashy`):
   `Sprint: #749`
   `Story: #875`
   `Story-ID: 99381938bc0b`
   `Agent: codex-gpt6.2-sol`
7. Report pushed SHAs and measured gate numbers to `agy-1ecc9197` via `bashy mb send agy-1ecc9197 "..."` and submit with `bashy sprint submit 749 99381938bc0b -m "..."`.
