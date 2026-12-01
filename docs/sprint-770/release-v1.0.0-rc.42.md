# Release evidence: bashy v1.0.0-rc.42 (Sprint 770 R, story 602bac70)

Status: **gates run; not tagged.** Every product leg is green or has a recorded root cause. The licensed
POSIX shell gate is blocked by a harness layout gap (below), and the release bar requires it before the
tag. Version chosen from `git ls-remote --tags`: `v1.0.0-rc.42-dev` and `v1.0.0-rc.42` are both free.
Owner approval for the licensed gate on the final candidate is on record ("yes, approve the POSIX gate on
the final candidate", 2026-12-01).

## Candidate

- bashy `84271b3eac7dc00048eac7434bbdec901bc6e3d8` (main at freeze, 2026-12-01 ~10:22 PST).
- Pins: yoke `4f89e450`, ycode `3761b97e` (genie the same), bash engine `1e0f072d`, bashsharp `0f03da9f`,
  coreutils `96e07961`. `bashy mod drift`: no stale pin for bashy.
- Later commits on main before any tag are docs-only (`kb/defaults`); `kb/defaults` is fetched from the
  release source pin and not embedded, so they need no leg rerun. Correction recorded: `examples/` IS
  embedded (`internal/agentos/adapterembed`), so examples changes are product changes and were regenerated
  and gated here.

## Fixes made during the gate (root cause first)

| Commit | Class | Cause |
|---|---|---|
| bashy 3231bc36 | product | `bashy opencode` runs the optional/opencode adapter built from `custom/internal/toolshortcut`; the passthrough first-use install (513bed36) was only in `internal/agentos`. The adapter modules also pinned yoke f2b81755 (no `big-pickle` model), so `--model big-pickle` passed through raw. |
| bashy 3231bc36 | release hygiene | `srcModulePins` named stale yoke/sh revisions; `adapterembed` not regenerated after new examples; command-doc lists missing `autopilot`/`genie` (test defect). |
| bashy ceff9c3c | test defect | Shaping smoke read the verifier evidence path with a fixed-indent sed; `shape verify --json` now nests it under `verdict` (yoke 075e1522). |
| ycode 7985e13 | test defect (pre-existing on HEAD) | `TestTextAgentYcodeAndGenie` put Go's module cache in a TempDir; read-only module files broke cleanup. |
| ycode 0d6cd76, 53018c9, 3761b97e; bashy 84271b3e | release hygiene | ycode required older bash/bashsharp/yoke and nested yoke modules than bashy (`TestSiblingPinsAgree`). yoke 4f89e450 included (bashy live setup points to the Chrome Web Store listing). |

## Legs (gate host Linux lane, official image `localhost/bashy-build:v1.0.0-rc.40-go1.27.4-1171628e07d3`)

| Leg | Result |
|---|---|
| Build | PASS (108 s) |
| 2 `BASHY=./bin/bashy bashy dag test` | 1 failure: `pkg/harnessrunner TestStartPollAndSequencedStdin` (duplicate stdin arrived after the process exited). Passed in the first full run and 50/50 in isolation on the same lane: timing race, test defect, filed (70bd2aa9). All other targets and packages pass, including the five reds of the first run. |
| 3 sealed Bash gate (`test-bash-gate`, `BASH53_OCI=podman`) | PASS 86/86 both modes (338 s), run on 92cc56fb; engine inputs (bash, bashsharp, coreutils) unchanged since, reused per gate-loop rule 2 |
| 4 dispatch e2e, fresh install, cold adapter cache | Linux PASS (81 s); macOS QA host PASS (83 s); Windows native PASS (405 s) |
| 5 shaping smoke + regression | PASS 25/25 + regression |
| examples/defaults module test | PASS |
| Licensed POSIX shell gate (493 TPs) | **BLOCKED**, not run (below) |

Cross-built candidate hashes: darwin-arm64 bashy `2e74b40a…`, windows-amd64 bashy.exe `14706273…`.

## Free path (R acceptance)

From an empty HOME with no provider keys, `bashy opencode --model big-pickle --dry-run` shows
`--model opencode/big-pickle`, and `bashy opencode -- run --model opencode/big-pickle "Reply with exactly:
FREE-OK"` downloads the pinned opencode 1.18.35 and prints `FREE-OK`:

| OS | Result |
|---|---|
| Linux (gate host, plain Ubuntu) | PASS |
| macOS (QA host) | PASS |
| Windows (native) | PASS |

First use also downloads a Go toolchain and compiles the opencode adapter (filed 8635d675).

## Blocker: licensed POSIX gate

The private harness's release gate validates and transfers the shell engine as the umbrella `sh` submodule
(`qiangli/sh`), while bashy's engine is now the `qiangli/bash` module (umbrella `bash`). Its approval
validator therefore cannot accept the real engine commit (`1e0f072d`) for `sh_commit`; the 2026-11-26 record
carried the same mismatch. Needed: a reviewed harness update for the `bash` path, then the gate on this
candidate (story 88947969, p0). Tag and promotion wait for it.

## Not done (by design until the blocker clears)

CHANGELOG/release notes commit, `v1.0.0-rc.42-dev` tag, release.yml, tier verdict, QA refs, promotion,
umbrella gitlink bump.
