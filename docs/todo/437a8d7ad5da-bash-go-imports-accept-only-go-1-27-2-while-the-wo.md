---
id: 437a8d7ad5da
kind: bug
title: 'Bash# Go imports accept only Go 1.27.2 while the workspace baseline is 1.27.4: two bashsharp tests fail, and so would a person on 1.27.4'
seq: 3593
status: todo
priority: p1
created: 2026-12-04T19:07:15.744232Z
sprint: 790
sprint_id: 106604b3-d324-531c-b894-93c89303d44b
sprint_title: 'Green suites after the pin sync: reviewed Go toolchain, two bashy tests, gate-lane leftovers'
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
