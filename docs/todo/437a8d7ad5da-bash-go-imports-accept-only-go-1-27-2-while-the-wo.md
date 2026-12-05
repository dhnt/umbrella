---
id: 437a8d7ad5da
kind: bug
title: 'Bash# Go imports accept only Go 1.27.2 while the workspace baseline is 1.27.4: two bashsharp tests fail, and so would a person on 1.27.4'
seq: 3593
status: done
priority: p1
created: 2026-12-04T19:07:15.744232Z
assignee: codex-gpt6-astra
sprint: 790
sprint_id: 106604b3-d324-531c-b894-93c89303d44b
sprint_title: 'Green suites after the pin sync: reviewed Go toolchain, two bashy tests, gate-lane leftovers'
closed: 2026-12-05T01:04:33.976613Z
closed_by: claude-opus5.5
---

Found 2026-12-04 during a pin sync; root cause established the same day.

**What fails.** In bashsharp, run the documented way (umbrella workspace,
`go test ./...`), two tests fail on a machine whose Go is 1.27.4:
`TestSourceRoute` (cmd/bashsharp) and `TestGoSourceWarmSessionEnvironment`
(cli). Messages: `compile: version "go1.27.4" does not match go tool version
"go1.27.2"` and `selected Go toolchain: Go toolchain go1.27.4 darwin/arm64
is not reviewed`. Both pass under `GOTOOLCHAIN=go1.27.2`.

**Root cause (product).** `bashPPReviewedGoVersion` in the bash repository,
`interp/bashpp_import.go`, is `go1.27.2`, with a table of reviewed digests
per platform. The workspace baseline moved to toolchain go1.27.4. The
product refuses any other toolchain, and when the caller's environment
carries a different one (as a `go test` process does) it mixes the two.
The same happens to a person whose Go is 1.27.4.

**Fix, where the cause lives.** In the bash repository: move the reviewed
version to the baseline, with digests authenticated from the official
release archives for every platform in the table, and regenerate the
reviewed standard-library inventory (`syntax/gen_go127stdlib.go`). Also make
the child build independent of the caller: set the reviewed toolchain and
clear an inherited `GOROOT` for it. This is a security-reviewed table in the
interpreter, so it is its own story, not a drive-by change. Done when both
tests pass under the baseline toolchain with no environment override.

**Correction of my earlier record.** I first wrote that one test failed,
then that 62 did. Sixty of those failed only because I ran the suite with
`GOWORK=off`; the cli tests build the sibling bash module's `cmd/bash`,
which is not available standalone. Whether the suite should also pass
standalone is a separate question, not answered here. The correction is
also recorded in bashsharp as an empty commit after 6bde304.

## Sprint 790 story F1

Priority p1. Repository: bash (the interpreter), then a pin bump in its consumers. Depends on: none. This is a security-reviewed table: take each digest from the official Go release archive for that platform, record where it came from, and have a second agent check the digests before merge. Acceptance: with Go 1.27.4 and no environment override, `cd bashsharp && go test ./...` (umbrella workspace) passes TestSourceRoute and TestGoSourceWarmSessionEnvironment on the dev box and on the Linux gate lane; a toolchain that is not in the table is still refused.

## Work brief for F1 (written so any agent can pick it up)

**Reproduce first** (dev box or gate lane, Go 1.27.4, umbrella workspace, so
no `GOWORK=off`):

    cd bashsharp
    go test ./cli -run '^TestGoSourceWarmSessionEnvironment$' -count=1
    go test ./cmd/bashsharp -run '^TestSourceRoute$' -count=1

Expected today: both fail with the two messages quoted above. Control:
prefix either command with `GOTOOLCHAIN=go1.27.2` and it passes.

**Where the code is** (repository `bash`, file `interp/bashpp_import.go`):

- line 241: `const bashPPReviewedGoVersion = "go1.27.2"`. Every use site
  reads this constant.
- lines 249 to 256: `bashPPGoReviews`, six rows (darwin, linux, windows by
  amd64 and arm64). Each `SHA256` is the digest of the `bin/go` file
  (`bin/go.exe` on Windows) inside the official Go toolchain for that
  platform. The comment above the table states how they were authenticated.
- `bashPPReviewedGoIdentity` (about line 897): finds a bootstrap `go`, runs
  it with `GOTOOLCHAIN` set to the reviewed version, hashes the resulting
  `bin/go`, and checks it with `validateBashPPGoIdentity` (line 1117).
- about line 1075: the module-cache path
  `golang.org/toolchain@v0.0.1-<version>.<os>-<arch>/bin/go`.
- line 653: where "selected Go toolchain" is raised.
- `internalBuildGo` and `internalBuildEnv` (lines 126 and 133): the program
  and environment of the child build.
- Tests that name the constant: `interp/gosource_s281_intrinsics_perf_test.go`.

**Step 1, the table (required).**

1. Set the constant to `go1.27.4`.
2. For each of the six platforms get the digest the documented way: download
   the official archive from go.dev, verify the archive's SHA-256 against
   `https://go.dev/dl/?mode=json`, extract it, hash `bin/go` (or
   `bin/go.exe`). Record in the commit message the archive name and its
   SHA-256 for each row.
3. Cross-check two rows against machines we have, as a sanity check only,
   never as the source:
   `shasum -a 256 ~/go/pkg/mod/golang.org/toolchain@v0.0.1-go1.27.4.darwin-arm64/bin/go`
   on the dev box, and the linux-amd64 equivalent on the gate lane. Known
   reference for the method: the same command on the 1.27.2 directory gives
   `516c1fbb...`, which is the current darwin-arm64 row. On 2026-12-04 the
   1.27.4 darwin-arm64 file on the dev box hashed to `d4f87582...`; treat
   that as a value to confirm, not to copy.
4. A second agent, from a different vendor than the author, repeats step 2
   independently and compares all six digests before merge.

**Step 2, the child build (required for the first failure).** The
`compile: version "go1.27.4" does not match go tool version "go1.27.2"`
message means the child `go` ran as one version with another version's
`GOROOT` inherited from the caller. After step 1 the versions agree on a
1.27.4 machine, but the mix returns at the next bump or for a caller on
another version. In `internalBuildEnv`, make the child's `GOROOT` and
`GOTOOLCHAIN` come from the verified identity (its `Root` and `Version`),
never from the caller's environment. Add a test that sets a wrong `GOROOT`
in the request environment and shows the child still builds.

**Step 3, check, do not assume.** `syntax/gen_go127stdlib.go` holds a
separate reviewed inventory of the public standard-library packages, pinned
to `go1.27.1` with its own source and inventory checksums. It is a different
table from the one above. (An earlier note on this todo said to regenerate
it; that was not established.) Decide by running it:
`cd syntax && GOTOOLCHAIN=go1.27.4 go run gen_go127stdlib.go`. If the public
package inventory is unchanged, leave that file alone and say so in the
commit. If it panics on a checksum, stop and report: bumping that table is a
separate review.

**Also check** `coreutils/go.mod` and `coreutils/third_party/goawk/go.mod`
inside the bash repository: both say `toolchain go1.27.2`. Change them only
if a build needs it; say what you found.

**Verify.**

    cd bash && go test ./interp -run 'BashPP|GoSource|Identity' -count=1
    cd bashsharp && go test ./cli ./cmd/bashsharp -count=1     # workspace mode

Both bashsharp tests pass with no `GOTOOLCHAIN` override on the dev box and
on the gate lane. A toolchain that is not in the table is still refused
(there is a test for that next to the table; keep it green, and add one if
it is missing).

**Deliver.** Commit and push in `bash` first. Then bump its pin in every
consumer in this order: coreutils, bashsharp, yoke (root and `pkg/core`),
bashy (root, the eight nested modules, and the `sh` row in
`internal/agentos/src_mount.go`), outpost, ycode; then the umbrella gitlinks.
`bashy mod sync` covers a root module only. Finish with `bashy mod drift`
showing nothing stale, and announce the bash merge on the board.

**Do not.** Do not widen the check to "any Go at or above 1.27.0": that rule
already exists for a toolchain the embedder names through `BASHPP_GO` and is
a deliberate, separate path. Do not skip or delete either failing test.

## Conductor notes for the F1 worker (Sprint 790, 2026-12-04)

- Your scope is the `bash` repository only: Steps 1 to 3 and the checks.
  Commit there with this story's trailers, rebase onto the current
  `origin/main` of `bash`, and push it yourself. Do NOT bump pins in any
  consumer and do not touch the umbrella gitlinks: the conductor runs that
  cascade after the second agent has checked your six digests.
- Put the six archive names, each archive's SHA-256 from go.dev's JSON, and
  each `bin/go` digest in the commit message, one line per platform, so the
  checker can compare line by line.
- Download the archives into a temporary directory outside the repository
  and delete it afterwards; nothing downloaded is committed.
- Dev box venue rule: only the targeted tests named in this brief
  (`go test ./interp -run ...`). No full suites, no `bashy dag build`.
- Verify before submitting:
  `cd bash && GOWORK=off go test ./interp -run 'BashPP|GoSource|Identity' -count=1`
