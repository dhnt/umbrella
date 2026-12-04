---
id: 437a8d7ad5da
kind: bug
title: 'bashsharp TestSourceRoute fails on the macOS dev box: child build mixes Go 1.27.4 with a 1.27.2 tool directory'
seq: 3593
status: todo
priority: p2
created: 2026-12-04T19:07:15.744232Z
---

Found 2026-12-04 during a pin sync, macOS dev box, bashsharp main.
`GOWORK=off go test ./...` fails 62 tests in two packages (`cli` and
`cmd/bashsharp`); every other package passes. The same 62 names fail on the
commit before the pin bump (6bde304~1) and after it, so the bump caused
none of them.

Established for one: TestSourceRoute's child build prints
`compile: version "go1.27.4" does not match go tool version "go1.27.2"`.
The dev box has toolchains 1.26.1, 1.27.0, 1.27.2 and 1.27.4 in the module
cache and the test still fails with GOROOT and GOTOOLCHAIN=local pinned to
1.27.4. Not established: whether the other 61 share that cause.

Correction to the record: the commit message of bashsharp 6bde304 says one
test fails. That was written before the full run was read; the count is 62.

Next step: run the same command on the Linux gate host at the same commit.
Green there means a dev-box venue problem to fix in the venue; red there
means a product or test defect to bisect.
