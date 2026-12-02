# Release evidence: bashy v1.0.0-rc.42 (Sprint 770 R, story 602bac70)

Status: **published as the `v1.0.0-rc.42-dev` pre-release; not promoted; superseded by rc.43.** Every gate
passed on the candidate, including the licensed POSIX shell gate (493/493 PASS group, identical by name to the
baseline). QA on the published bytes found four reds (below). Red 1 (the Linux installer) is fixed outside
the release bytes. Red 3 is an upgrade regression in rc.42 itself, so the manager decided (2026-12-01): no
promotion; the fixes ship in rc.43. Owner approval for the licensed gate on the final candidate is on record
("yes, approve the POSIX gate on the final candidate", 2026-12-01).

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
| Licensed POSIX shell gate (493 TPs) | PASS 493/493 PASS group, 0 blockers (below) |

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

## Licensed POSIX shell gate (493 TPs)

Owner approval on record ("yes, approve the POSIX gate on the final candidate", 2026-12-01), relayed with
"update the harness and finish the release … do it the right way". Separate approval record on the private
approval branch, issued by the manager, not the target.

Harness fixes, root cause first (private harness; story 88947969):

| Harness commit | Class | Cause |
|---|---|---|
| c126deb | harness defect | The release gate validated and transferred the shell engine as the umbrella `sh` submodule; bashy's engine is the `qiangli/bash` module (umbrella `bash`). The engine path now resolves from the candidate's `go.mod`. |
| 8b5e9379 | venue | The pinned host `binutils` build (2.42-4ubuntu2.10) left the Ubuntu archive; pin moved to 2.42-4ubuntu2.11 (manager go). |
| 27b94ec7 | harness defect | Build/prepare hard-coded `go1.27.2` (candidate requires `go1.27.4`: `productgo: requires go1.27.4`) and silently dropped the production link stamps. One sweep now derives the toolchain and the stamp packages from the candidate (`go.mod`, `dag.md`), verifies the SUT `--version` stamp, and fails early on a stale host package pin. |

Run on bashy 84271b3e (the code of C; C adds only notes and `kb/defaults`): arm `shell-release-20261201-rc42-r1`,
ephemeral team host (deleted by ID after sealed retrieval, within the approved USD 75 ceiling).

| Metric | Result |
|---|---|
| test purposes | 493 |
| PASS group | **493** (blockers 0, manual resolution 0) |
| FAIL / UNRESOLVED / UNINITIATED / UNREPORTED / INSPECT | 0 / 0 / 0 / 0 / 0 |
| non-execution (220) | 10 |
| vs. baseline (s561) | identical by TP name and result code (the same 70 PASS-group non-PASS codes) |

## Docs-only check for the notes commit

`git diff --stat 84271b3e 1839c5e8` = 5 files: `kb/defaults/index.md`, `kb/defaults/pages/start-here.md`,
`kb/defaults/pages/what-is-dhnt-and-bashy.md` (conductor commits 4e17d452, a5943002, 85e515a4),
`CHANGELOG.md`, `docs/releases/v1.0.0-rc.42.md`. `kb/defaults` is fetched from the release source pin and not
embedded, so the gates on 84271b3e stand for C = `1839c5e8ceb42183968f3a42f2e93a348099c6e4`.

## Dist and receipt (gate host Linux lane, official image)

- Cold run: TimeoutError at `linux/arm64-bashy` (583 s of 300 s). Root cause: venue, a cold build cache for the
  new module graph. One non-evidence warm-up build (996 s, budget 1800 s; a first attempt was rejected for
  `--budget-seconds 3600` over the 1800 s maximum), then the measured run under the unchanged 300 s budget: rc 0 (budget check passed), 311 s wall clock,
  34 assets.
- Receipt `scripts/local-release-gate.sh`: **PASS** (license strict; govulncheck: 0 reachable), 392 s;
  `evidence.json` committed as git note on C, notes commit N = `3e716c17d2ff1fa612534018892044100e94e74f`.
- Offline preflight `verify-local-release-gate.sh`: PASS. All 34 asset digests match `release-assets.json`.

## release.yml: four dispatches, three preflight failures (nothing published before run 4)

| Run | Failed at | Root cause | Class | Remedy |
|---|---|---|---|---|
| 46744070408 | `gh release download` of the draft (3.4 GB) | `stream error: stream ID 5; PROTOCOL_ERROR` from GitHub: transient HTTP/2 stream reset. rc.41 passed the same step; the draft's digests verified; a single-asset download then took 7.6 s and matched. | environment | re-dispatch (manager go) |
| 46744412722 | `verify-release-asset-set.sh` | The release manager (this agent) uploaded `release-assets.json` to the draft as a 35th asset; `docs/release-runbook.md:40` puts that manifest inside the receipt. | release procedure (draft preparation) | extra asset deleted; asset-set PASS locally on the 34 receipt-bound files |
| 46744791013 | `release-signing-status.py read-note` | Draft notes lacked the single `Signing: darwin.signed=… windows.signed=…` line (rc.41's draft carried it). `docs/release-runbook.md:66` still says the workflow writes it; the workflow reads it. | release procedure + doc defect | line generated by `release-signing-status.py` from the dist's `signature-status` (darwin `{"signed":false}`; no Windows signer ran): `darwin.signed=false windows.signed=false` |

Follow-up so failures 2 and 3 cannot recur: bashy todo `6c43aae5` (draft preparation generates the Signing line
and refuses extra assets; runbook :66 corrected).

Before the fourth (final) dispatch every preflight step was rehearsed locally against the live draft and the
receipt-bound bytes, with the workflow's own scripts, in workflow order:

| # | Step (release.yml) | Result |
|---|---|---|
| 1 | `REF_TYPE` = tag | PASS |
| 2 | tag pattern `-dev` | PASS |
| 3 | `verify-local-release-gate.sh` (notes commit N, receipt) | PASS |
| 4 | `gh release view` (draft visible) | PASS |
| 5 | draft = exact candidate (draft, prerelease, target C) | PASS |
| 6 | `gh release download` (34 files) | PASS |
| 7 | `verify-release-asset-set.sh` | PASS (34 files, 33 checksums) |
| 8 | `local-release-evidence.py verify --dist` | PASS |
| 9-10 | `read-note` darwin / windows | PASS (false / false) |
| 11-12 | evidence copy; upload-artifact inputs present | PASS |
| 13 | signature-qa darwin (`verify-signatures.sh`) | PASS (UNSIGNED as declared) |
| 14 | signature-qa windows (`verify-signatures.ps1 -Signed false`) | PASS by read-through (exits 0 at line 6) |
| 15 | publish: `verify-release-remote-assets.py` on the server digest listing | PASS |
| 16 | `register-product-release.sh` with `VALIDATE_ONLY=1` | PASS (outpost 4e1555a1dc0d, 5 artifacts) |
| - | provenance `attest` and publish's `verify-release-provenance.sh` | not rehearsable (need this run's attestation); inputs present |

Rehearsal venue note: the first pass of step 7 stopped on `sha256sum: command not found` (the macOS rehearsal
PATH lacked it; the Ubuntu runner has it); re-run with a `sha256sum` on PATH.

Run 46745664359 published `v1.0.0-rc.42-dev` (2026-12-01 21:16Z): preflight, signature-qa (darwin, windows),
provenance and publish all green, development release registered. 34 assets; every published digest equals
the receipt-bound bytes; `checksums.txt` sha256 `a48c6a77…`.

## QA on the published bytes

Each lane installs with the documented installer from an empty HOME (`curl -fsSL https://dhnt.io/install.sh |
sh -s -- --no-service --version v1.0.0-rc.42-dev`; Windows `install.ps1 -NoService -Version …` with a scratch
profile, the user Path restored after), checks `bashy --version` names C, then runs the free agent
(`bashy opencode -- run --model opencode/big-pickle`, no keys).

| Lane | Install | Version = C | Free agent |
|---|---|---|---|
| macOS QA host | PASS | PASS | PASS (`FREE-OK`) |
| Windows host (native) | PASS; defaults partly applied (red 2) | PASS | PASS (`FREE-OK`) |
| Linux (WSL lane) | FAIL (red 1); PASS after the installer fix | PASS | PASS (`FREE-OK`, opencode 1.18.35) |

Reds, root cause first:

| # | Red | Root cause | Class | Since | Outcome |
|---|---|---|---|---|---|
| 1 | Linux one-liner: `Error: probe bash: exit status 127` | `install.sh` extracted only `bashy outpost bash sh`; the Linux archive's `bash`/`sh` are launchers whose payloads `bash.real`/`sh.real` ship beside them, and `bashy self install` probes every member. Reproduced: four members give `exec …/bash.real: No such file`; the whole archive installs (rc 0). | product (installer) | pre-existing (rc.41 has the same archive; its QA installed by hand) | **fixed** in outpost e99867a (extract the whole verified archive, as `install.ps1` does; `install_test.sh` red without the fix, green on the darwin and linux branches; macOS install byte-identical). The hosted installer serves the fixed file (sha256 `9c8f225b…`). Umbrella pin 64a9d6217. Linux QA then PASS. |
| 2 | Windows: `defaults: not applied (exit status 1)` | `bashy-defaults.bsh` hands the child `bashy.exe tool add` the shell's `/c/...` path; the Windows binary cannot open it (native path: rc 0). | product | pre-existing (f0fab4ac, 2026-11-12; in rc.41) | known limitation in the rc.42-dev release notes; bashy todo 25e32ec6 (p1, rc.43) |
| 3 | After an upgrade rc.41 → rc.42 with the documented one-liner, `bashy podman --version` fails (`go: go.mod file not found`) | bashy 0b3e0733 moved 47 adapters `custom/` → `optional/`, so rc.41's cached adapter builds no longer match; rebuilding needs this release's source, but the upgrade keeps the rc.41 source checkout (`defaults: already set up … skipped`) and the adapter source fetch refuses a checkout at another commit (visible only with debug), then falls through to a bare `go build`. Reproduced in a clean Ubuntu 24.04 container (rc.41 podman OK → rc.42 podman FAIL) and on the macOS QA host's own HOME (rc.41 binary OK, rc.42 FAIL). | product | **regression in rc.42** | umbrella todo a06182ca (p0, rc.43). Not promoted. |
| 4 | WSL in-place upgrade refuses: `running outpost is at ; install into its directory to upgrade the pair` | `self install` asks the default admin address whether an outpost runs; inside WSL that address is shared with the Windows host's own outpost, which answers with an empty `binary_path`. | product (edge) | pre-existing (`self_pair.go` unchanged since rc.41) | umbrella todo 15e46935 (p1) |

Tier 1-3 smoke, tier verdict, QA refs, the bare tag and promotion were not run: the verdict is **not
promoted**. The `v1.0.0-rc.42-dev` pre-release stays published unchanged (release notes gained red 2 as a known
limitation; assets and the Signing line untouched). rc.43 supersedes it; release QA gains the upgrade step
(install N-1 with the one-liner, upgrade to N, run a moved adapter).

## Correction (2026-12-02, rc.43/rc.44 QA)

The Linux QA rerun above (after red 1 was fixed) reported defaults applied in full. That pass was **masked**: the
WSL QA host had an older bashy in `/usr/local/bin` (from rc.41's hand install), and `bashy self install` ran the
defaults step through the first `bashy` on PATH, so the older binary did the registering. On a clean machine the
same step fails (`bashy-defaults.bsh: bashy: command not found`, `defaults: not applied`), found in rc.43 QA in a
clean Ubuntu container. Root cause and fix: rc.43 evidence (C3, bashy `c9343248` + `23989d63`, released as rc.44;
umbrella todo 49055f66). Red 2 (Windows `/c/...` path) was real and separate.

## Follow-ups

- bashy todo 6c43aae5 (p1): draft preparation generates the Signing line and refuses extra assets.
  `docs/release-runbook.md` corrected in bashy 8b909f6d.
- Umbrella todos a06182ca (p0, red 3), 15e46935 (p1, red 4), 88947969 (harness), 70bd2aa9 (harnessrunner
  flake), 8635d675 (first-use Go toolchain cost); bashy todo 25e32ec6 (p1, red 2).
