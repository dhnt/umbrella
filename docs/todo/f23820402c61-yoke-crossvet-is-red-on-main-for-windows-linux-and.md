---
id: f23820402c61
kind: bug
title: yoke crossvet is red on main for windows, linux and aix (podman fork, go-billy fork, telemetry symbols)
seq: 3962
status: todo
priority: p1
labels:
    - crossvet
    - test-red
created: 2026-12-10T10:47:25.079281Z
sprint: 826
sprint_id: a4189ffc-28ba-549a-bfb2-29623b8ee500
sprint_title: 'Red mains and dev box disk: yoke crossvet, kb token-lean test, stale go-build temp'
---

Seen 2026-12-10 while gating Sprint 825 L2. scripts/crossvet.sh (GOWORK=off) on yoke main b5f3656d, before L2, fails the same way as with L2 merged (identical error lines), so L2 is not the cause. darwin passes.

external/podman/src/pkg/util/rlimit.go:49:18: undefined: unix.Rlimit
external/podman/src/pkg/util/rlimit.go:50:17: undefined: unix.Getrlimit
crossvet: GOOS=windows FAIL
crossvet: GOOS=linux FAIL
crossvet: GOOS=darwin PASS
external/go-billy/osfs/os_posix.go:17:14: undefined: unix.Flock
external/go-billy/osfs/os_posix.go:24:14: undefined: unix.Flock
pkg/telemetry/command_name.go:17:5: undefined: looksLikeSecretValue
pkg/telemetry/history.go:117:25: undefined: allowedVerb
pkg/telemetry/history.go:120:26: undefined: allowedStage
pkg/telemetry/history.go:123:7: undefined: allowedDoor
crossvet: GOOS=aix FAIL (fail-closed-lock canaries)
crossvet: FAIL — windows linux aix

Not yet done (root-cause rule): find the last green crossvet, bisect per OS, and classify. Likely separate causes: the podman fork's pkg/util/rlimit.go on windows; gpgme build constraints on linux; on aix the go-billy fork's unix.Flock and pkg/telemetry files that lack an aix variant (looksLikeSecretValue, allowedVerb/Stage/Door). Note crossvet is half of yoke's gate (CLAUDE.md), so merges are currently gated on darwin only.
