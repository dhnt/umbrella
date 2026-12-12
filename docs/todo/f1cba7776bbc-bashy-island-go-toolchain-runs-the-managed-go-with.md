---
id: f1cba7776bbc
kind: bug
title: 'bashy: island go toolchain runs the managed go with an inherited foreign GOROOT'
seq: 4160
status: done
priority: p2
labels:
    - bashy
    - bashpp
created: 2026-12-12T08:50:47.636948Z
assignee: claude-opus5.5-s838
sprint: 847
sprint_id: 11c7a64d-b824-508e-9e0c-bfde8db7e5e7
sprint_title: 'Inherited test failures: bash Bash# Go-interop suite and bashy pre-existing reds, all green'
closed: 2026-12-12T15:41:45.591477Z
closed_by: claude-opus5.5-s838
---

Found by the Sprint 838 final gate (2026-12-12, gate host, test user): TestSourceRoute failed with 'compile: version go1.27.5 does not match go tool version go1.27.4'. Immediate cause was yoke gotoolchain.DefaultVersion left at 1.27.4 by the 838 Go bump (fixed, yoke 6d2210ae). Underlying defect: internal/agentos/toolchains.go islandToolchains["go"] returns only the managed go binary (gotoolchain.Ensure's goroot is dropped), so the child inherits the caller's GOROOT; when that names a different toolchain the build mixes drivers and compilers. gotoolchain.PinGOROOT (todo 54a667814e3c) exists but this path does not use it. Masked whenever the inherited GOROOT is the same version as DefaultVersion. Fix: pin GOROOT to the managed root on this route; regression: TestSourceRoute with a foreign GOROOT of a different version.

## Root cause (Sprint 847, claude-s847-bashy)

Class: product defect (bashy). Confirmed as described: islandToolchains["go"]
dropped the GOROOT from gotoolchain.Ensure; the engine's whole-program route
(interp RunCompiledGoFile) runs `go build` with the inherited environment.
Gate host, bashy 83970ad3 built as the test user, `GOROOT=/usr/local/go`
(1.27.5) `BASHY_GO_VERSION=1.27.4 bashy x.go`: base fails with `compile:
version "go1.27.5" does not match go tool version "go1.27.4"`; with the fix
prints `compiled`, rc 0. Note: TestSourceRoute at base with
BASHY_GO_VERSION=1.27.4 passed on the gate host, so plain `go test` does not
export a GOROOT there; the Sprint 838 run got its foreign GOROOT from the
gate's environment. The regression is the unit test
TestIslandGoRowPinsManagedGOROOT (foreign GOROOT set, row must pin the
managed root).

Fix: bashy 8794d92d — the go row sets GOROOT to the managed root before the
island snapshots its child environment (as the pwsh row does).
