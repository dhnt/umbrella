---
id: 3e2c4ff166f0
kind: feature
title: 'M1: core verbs = agent model tool commands help (version stays --version); core-contract surface; recertify command-kinds'
seq: 869
status: done
priority: p1
labels:
    - core
created: 2026-11-28T21:18:35.484106Z
assignee: codex-gpt6.2-sol
sprint: 749
sprint_id: 4c411c90-8521-5bd7-bafd-25fd2c4ef4cf
sprint_title: 'Minimal stable core: core verbs = model tool agent commands help version; rest optional'
closed: 2026-11-29T12:13:35.061325Z
closed_by: agy-1ecc9197
---

Plan: docs/sprint-749-minimal-core-plan.md (M1), docs/handoff-sprint-749.md (§5 M1, §6-§9), and docs/sprint-749-m1-gate1-review-packet.md (§2).

Owner Rulings & Gate-1 Pre-Approval (docs/handoff-sprint-749.md §9 — BINDING):
1. Core verbs = 5: `agent`, `model`, `tool`, `commands`, `help`. Version stays the existing `--version` flag (D4).
2. The 10 dropped verbs (`skill self src git dag inspect secret ask claim resource`) ONLY reclass to `skill` (builtin optional): no code moves, same behavior, still linked.
3. `self` stays OUT of the core. Add to `bashy/docs/commands-utils-tools.md`: "`self` is an optional tool that ships in every full release build. A core-only bashy is installed and repaired from outside, through the install script or a full bashy."
4. Add one test in `yoke/pkg/src` asserting that `ProtectedManifest()` / `PathClass` keeps the source paths of `src`, `secret` and `self` `core` or `protected`, and re-word the `skill` class row in `bashy/docs/bashy-invariant-core.md` so it does not imply those three are freely editable.
5. `core-contract` is OUT of M1 (filed separately as bashy todo `9c5f2bb8` — do NOT create `shapeware/core-contract`).
6. Gate 1 is pre-approved for `shapeware/command-kinds` ONLY while matching this exact spec: prose "14 core verbs" -> "5 core verbs", version `0.3.0` -> `0.4.0`, `reference-commit` = the M1 bashy implementation commit, NO assertion changes (`C-01..C-10`, `K-01..K-12`, `B-01` unchanged), full gate run required (`source`, `build`, `conform spec check .`, `test`, `cert`, `mutate`, `alone`, plus scrubbed evidence in `shapeware/command-kinds/evidence/`).

Workspace & Producer-First Push Rules (MANDATORY — §8):
1. Work ONLY inside your assigned weave umbrella workspace (`cd yoke` and `cd bashy` inside your weave workspace; keep outer umbrella on its weave branch unpushed).
2. Submodule candidate-branch pushes ARE authorized and required (never push to `main`):
   - First, commit your `yoke` changes (`CoreVerbs()` -> 5 verbs in `pkg/core/core.go`, `pkg/src/class_test.go`, `pkg/src/source.go` comment, and the `src`/`secret`/`self` `ProtectedManifest` test) with `Agent: codex-gpt6.2-sol` and push to `origin/s749-m1-codex-gpt6.2-sol`.
   - Next, on claimed Linux **lane 1** (`GOWORK=off`), bump `bashy` to that pushed `yoke` pseudo-version in root `go.mod` + all 4 nested `go.mod`s (`yoke`, `custom`, `optional`, `toolchain` — real requires ONLY, run `cd optional && go mod tidy`, NEVER bump replace-target forks!) + `internal/agentos/src_mount.go`.
   - Follow M0a's exact 3-commit structure in `bashy` (`git log -n 3 eed3b512` is the template) so `reference-commit` has no circular dependency:
     * **Commit 1 (M1 implementation candidate)**: `yoke` pin bumps + `internal/agentos/atlas_views_test.go` (`!= 5`) + `docs/commands-utils-tools.md` (`core-verbs` block, table, `self` repair note, front-door verb table) + `docs/bashy-invariant-core.md` (5 verbs + `skill` class protection wording).
     * **Commit 2 (`command-kinds` spec change `0.4.0`)**: `shapeware/command-kinds/{CONTRACT.md,SKILL.md,dag.md}` updating prose `14` -> `5` core verbs, `version: "0.4.0"`, and `reference-commit: "<Commit 1 full SHA>"`. Push Commit 2 to `origin/s749-m1-codex-gpt6.2-sol` before running `alone`!
     * **Commit 3 (`command-kinds` gate evidence)**: run `source`, `build`, `conform spec check .`, `test`, `cert`, `mutate` (~55 min — let it finish!), and `alone` on claimed Linux **lane 1** (`GOWORK=off`, no `GOFLAGS`, no `-modfile`), scrub paths (`<implementation>`, `<scratch>`, `<home>`), update `shapeware/command-kinds/evidence/*` + `README.md`, commit as Commit 3, and push `origin/s749-m1-codex-gpt6.2-sol`.

Linux Lane 1 Verification:
- Claim `<host>.lane1` (`bashy resource list`), run under `/root/lanes/lane1/s749-m1`, clean up and release when done.
- Run full regressions alongside the `command-kinds` gates:
  * `yoke`: `pkg/core/...`, `pkg/src`, `pkg/fleet`, `pkg/atlas` (verify only pre-existing `pkg/offer`+`pkg/sharedfiles` census todo `5f0279c455c0`).
  * `bashy`: nested `4/4` `go build ./...`, `CGO_ENABLED=0` cross-build `linux/darwin/windows`, B-01 + `TestCommandKind` + `TestAtlasViews` + `TestSrcPinsMatchLinkedModules`, full `internal/agentos` (`-json`) and `cmd/bashy` compared by name against baseline (0 regressions).
- Commit trailers on `yoke`, `bashy` commits, and local weave umbrella gitlink commit (`git add yoke bashy && /usr/bin/git commit -m "s749 M1: bump yoke + bashy candidates" -- yoke bashy`):
  `Sprint: #749`
  `Story: #869`
  `Story-ID: 3e2c4ff166f0`
  `Agent: codex-gpt6.2-sol`
- Send SHAs + measured gate table to `agy-1ecc9197` (`bashy mb send agy-1ecc9197 "..."`) and `bashy sprint submit 749 3e2c4ff166f0 -m "..."`.
