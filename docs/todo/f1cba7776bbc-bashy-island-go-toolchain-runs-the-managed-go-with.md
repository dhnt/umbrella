---
id: f1cba7776bbc
kind: bug
title: 'bashy: island go toolchain runs the managed go with an inherited foreign GOROOT'
seq: 4160
status: todo
priority: p2
labels:
    - bashy
    - bashpp
created: 2026-12-12T08:50:47.636948Z
sprint: 847
sprint_id: 11c7a64d-b824-508e-9e0c-bfde8db7e5e7
sprint_title: 'Inherited test failures: bash Bash# Go-interop suite and bashy pre-existing reds, all green'
---

Found by the Sprint 838 final gate (2026-12-12, gate host, test user): TestSourceRoute failed with 'compile: version go1.27.5 does not match go tool version go1.27.4'. Immediate cause was yoke gotoolchain.DefaultVersion left at 1.27.4 by the 838 Go bump (fixed, yoke 6d2210ae). Underlying defect: internal/agentos/toolchains.go islandToolchains["go"] returns only the managed go binary (gotoolchain.Ensure's goroot is dropped), so the child inherits the caller's GOROOT; when that names a different toolchain the build mixes drivers and compilers. gotoolchain.PinGOROOT (todo 54a667814e3c) exists but this path does not use it. Masked whenever the inherited GOROOT is the same version as DefaultVersion. Fix: pin GOROOT to the managed root on this route; regression: TestSourceRoute with a foreign GOROOT of a different version.
