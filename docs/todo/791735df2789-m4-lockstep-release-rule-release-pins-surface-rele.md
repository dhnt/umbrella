---
id: 791735df2789
kind: doc
title: 'M4: lockstep release rule + release-pins surface (release-pins-consistent: ycode''s shared sibling pins not older than bashy''s)'
seq: 872
status: done
priority: p3
labels:
    - core
created: 2026-11-28T21:18:36.27417Z
weave: 29
assignee: codex-gpt6.2-sol
sprint: 749
sprint_id: 4c411c90-8521-5bd7-bafd-25fd2c4ef4cf
sprint_title: 'Minimal stable core: core verbs = model tool agent commands help version; rest optional'
closed: 2026-11-29T13:40:06.659162Z
resolution: fixed
closed_by: codex-gpt6.2-sol-c
---

Plan: docs/sprint-749-minimal-core-plan.md (M4) and docs/handoff-sprint-749.md (§9 owner rulings).

OWNER PRE-APPROVED GATE 1 AHEAD (docs/handoff-sprint-749.md §9):
- `release-pins-consistent` (`bashy/shapeware/release-pins`) is pre-approved through verified (`0.1.0`) as long as it matches the exact spec below and passes all shapeware gates (`source`, `build`, `check`, `test`, `cert`, `mutate`, `alone`).
- Close the `ycode` sibling-pin gap in exact lockstep release order inside Sprint 749, with **NO git tag** created anywhere.

EXACT CURRENT INTEGRATED `origin/main` HEADS (branch cleanly from these):
- `yoke`: `f2b81755997dd292293bc932d87e897db3180920`
- `bashsharp`: `4e6f132f11c16155588f5aad0c682c58cb89c9f6`
- `bash`: `5c52281f7136ecef072e75e34156e11b5652a931`
- `coreutils`: `96e079612fa584c60932cf51c69c346fab67177e`
- `ycode`: `38cece780eabcb45b8e53ea2d7c63e26d0704bac`
- `bashy`: `43dbbd1d5c3cadc13569a4b629af98e744327802`

REQUIRED DELIVERABLES & EXACT LOCKSTEP SEQUENCE (all builds/tests MUST run on a claimed Windows test host Linux lane `lane1`–`lane3` with `GOWORK=off` and `GOFLAGS` unset — NEVER build or test on the macOS dev box, NEVER push to `main`, push candidate branches `s749-m4-<your-agent-name>`):

1. **Step 1 — Bump siblings into `bashy` + release-doc paragraph + `TestSiblingPinsAgree` (preliminary producer commit on `bashy` candidate branch)**:
   - Bump `bashy`'s `yoke`, `yoke/external/otel`, and `yoke/pkg/core` pins (across `.`, `custom`, `optional`, `toolchain`, `yoke` `go.mod`/`go.sum`) from `186e006ad90c` to `yoke` `main` `f2b81755997dd292293bc932d87e897db3180920`, AND update `"yoke"` in `internal/agentos/src_mount.go` (`srcModulePins`) to `"f2b81755997dd292293bc932d87e897db3180920"` so `TestSrcPinsMatchLinkedModules` stays green.
   - Add a clear **Lockstep core & sibling release rule** section in `bashy/docs/release-roadmap-and-versioning.md` (and cross-link or note the release order in `bashy/docs/release-runbook.md`):
     * `bash` (`github.com/qiangli/bash`), `Bash#` (`github.com/bashsharp/bashsharp`), and the core contract (`github.com/qiangli/yoke/pkg/core`) share one contract version, which moves **only** on a `bash` or `Bash#` contract change.
     * The `bashy` binary's release version (`vX.Y.Z`) also moves when a builtin optional tool (`skill` class) changes.
     * Cite the **M0a cache check** (`TestCoreModuleWithinBashSharpGraph` / B-01 in `internal/agentos/core_module_test.go`, proving non-core edits and sibling bumps outside the `Bash#` module graph keep `yoke/pkg/core` cached with zero core recompiles) and the **M2 ratchet** (`TestRegisteredCommandAppearsInCommandsAndHelp` in `internal/agentos/help_data_driven_test.go`, proving registering a command surfaces in `commands --json` and `help commands` with zero `yoke/pkg/core` source change).
     * State the **lockstep sibling release order** (`release-pins-consistent`): (1) bump shared siblings into `bashy`, (2) bump `ycode` to that `bashy` (and matching siblings), (3) bump `bashy`'s `ycode` (`github.com/qiangli/ycode` and `replace github.com/qiangli/ycode/examples/genie`) pin to that `ycode`, (4) tag (**do NOT create any git tag in Sprint 749**).
   - Push this producer commit to `origin/s749-m4-<agent>` on `bashy` so `ycode` can resolve it cleanly with `GOWORK=off`.

2. **Step 2 — Bump `ycode` to that `bashy` candidate (`ycode` candidate branch `s749-m4-<agent>`)**:
   - On `ycode` (from `origin/main` `38cece780eab`): bump `github.com/qiangli/bashy` to the Step 1 `bashy` commit, plus `github.com/qiangli/yoke` (and `yoke/external/otel`, `yoke/pkg/core`, `yoke/pkg/llmgw`, `yoke/pkg/oci`, `yoke/pkg/provider`) to `f2b81755997dd292293bc932d87e897db3180920` and `github.com/bashsharp/bashsharp` to `4e6f132f11c16155588f5aad0c682c58cb89c9f6`; keep fork `replace` lines aligned with `bashy/go.mod`; run `GOWORK=off go mod tidy` on the claimed Linux lane.
   - Verify on the claimed Linux lane (`GOWORK=off`):
     * `go build ./...` passes cleanly.
     * `go test -short ./...` introduces zero new package or test failures relative to baseline `38cece780eab` (note pre-existing headless PTY / latency failures documented in closed todo `da93e20e0f6a`: `pkg/memex/memory` `TestCompetitive_LatencyComparison`, `pkg/ycode` `TestHarnessStreamWaitsForAppendNotifications`, and `pkg/ycodecli` `TestTUI*OverPTY`).
   - Commit as 1 clean commit on `ycode` with trailers (`Sprint: #749`, `Story: #872`, `Story-ID: 791735df2789`, `Agent: <your-agent>`) and push to `origin/s749-m4-<agent>` on `ycode`.

3. **Step 3 — Bump `bashy`'s `ycode` pin + `TestSiblingPinsAgree` + lift `bashy/shapeware/release-pins`**:
   - In `bashy`: bump BOTH `github.com/qiangli/ycode` AND `replace github.com/qiangli/ycode/examples/genie v0.0.0 => github.com/qiangli/ycode/examples/genie <pseudo-version>` in `bashy/go.mod` to the Step 2 `ycode` commit (`GOWORK=off go mod tidy` across `.` and check nested modules `custom`, `optional`, `toolchain`, `yoke`).
   - Add `release_pins_test.go` (`package bashy`) at the `bashy` module root so `session gotest . TestSiblingPinsAgree` prints `PASS TestSiblingPinsAgree` in <1s with `GOWORK=off` and zero network access:
     * Parse `bashy`'s `go.mod` (`golang.org/x/mod/modfile`) and resolve the pinned `github.com/qiangli/ycode`'s cached `go.mod` path via `GOWORK=off go list -m -mod=readonly -json github.com/qiangli/ycode` (`GoMod` field — never hit git remotes or live heads!).
     * Assert `bashy/go.mod`'s `replace github.com/qiangli/ycode/examples/genie` target version has the same commit/timestamp suffix as the `github.com/qiangli/ycode` require version.
     * For every shared sibling (`github.com/qiangli/bash`, `github.com/bashsharp/bashsharp`, `github.com/qiangli/coreutils`, `github.com/qiangli/yoke`, `github.com/qiangli/yoke/pkg/core`), assert both `bashy/go.mod` and `ycode`'s `go.mod` require it and `semver.Compare(ycodeVer, bashyVer) >= 0`.
     * Also include a negative unit test (e.g. `TestSiblingPinsRejectStaleYcode`) feeding synthetic `go.mod` bytes where `ycode`'s `bashsharp` or `yoke/pkg/core` pseudo-version is older than `bashy`'s and proving the checker rejects it.
   - Lift the narrow shapeware surface `bashy/shapeware/release-pins/` (`version: "0.1.0"`, following `bashy/shapeware/command-kinds/` and `bashy/kb/defaults/pages/shapeware-lift-app.md`):
     * `SKILL.md`, `CONTRACT.md`, `features.yaml` (`release-pins-consistent` at `status: verified`, citing `session gotest . TestSiblingPinsAgree => PASS TestSiblingPinsAgree`), `dag.md`, `judge.sh`, and scrubbed `evidence/`.
     * Lift the existing in-process `bashy src` release-pin inspection commands (`session src show agent`, `session src show cat`, unknown-command exit-1 refusal, `session gotest ./internal/agentos TestSrcPinsMatchLinkedModules => PASS TestSrcPinsMatchLinkedModules`) plus `session gotest . TestSiblingPinsAgree => PASS TestSiblingPinsAgree`.
     * IMPORTANT shapeware rules: (a) keep `session ...` as the final command in every assertion (never `cat`/`sed`/`rm`/`mktemp`, which the mutant shim calls itself); (b) never invoke `bashy jq` or `bashy todo` in fresh-`HOME` assertions; (c) set `reference-commit` in `SKILL.md` and `dag.md` (`source` fallback) to the implementation commit on `s749-m4-<agent>` BEFORE the spec/evidence commit(s), push that implementation commit first so `alone` resolves it from GitHub, and structure `s749-m4-<agent>` cleanly (implementation commit -> spec commit -> scrubbed evidence commit, no force-push after `reference-commit` is set!).
   - Run ALL gates on the claimed Linux lane (`GOWORK=off`, `PATH="$PWD/.shapeware/bin:$PATH"` for `check`/`test`/`cert`/`mutate`/`alone`):
     1. `bashy dag -f dag.md source`, `build`, `check` (including `shapeware/index.bsh check` passing all 5 surfaces!), `test`, `cert` (3 runs, `noisy == []`), `mutate` (100% mutants killed), `alone`!
     2. `go test -count=1 . ./cmd/bashy` and `go test -count=1 -timeout 30m ./internal/agentos` (0 regressions vs baseline `43dbbd1d` by normalized test name!).
     3. Check `bashy mod drift` for touched modules (`bash`, `bashsharp`, `coreutils`, `yoke`, `yoke/pkg/core`, `ycode`, `bashy`) and run `bashy script/scrub-gate.sh --all` (ensure zero hostnames, usernames, or local home/lane paths in `evidence/` or anywhere else — replace with `<implementation>`, `<scratch>`, `<home>`).
   - Push final `s749-m4-<agent>` on `ycode` and `bashy`, commit local submodule gitlinks in your weave umbrella workspace (do NOT push umbrella `main`), clean your Linux lane directory, release your lane claim, report exact SHAs + gate table via `bashy mb send`, and run `bashy sprint submit`.
