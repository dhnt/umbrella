---
id: f23820402c61
kind: bug
title: yoke crossvet is red on main for windows, linux and aix (podman fork, go-billy fork, telemetry symbols)
seq: 3962
status: done
priority: p1
labels:
    - crossvet
    - test-red
created: 2026-12-10T10:47:25.079281Z
assignee: claude-opus5.5-s832
sprint: 832
sprint_id: 4225137f-3c67-57cd-a679-1699688b4076
sprint_title: Fix all known bugs and cut bashy/outpost rc.50 + cloudbox train (no features)
closed: 2026-12-10T19:29:07.472573Z
closed_by: claude-opus5.5-s832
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

## Progress (2026-12-10, Sprint 832 conductor)

Merged yoke f6652b13-equivalent on main (crossvet: windows + linux green; aix go-billy + telemetry layers fixed). Gate host: crossvet windows PASS, linux PASS, darwin PASS, aix FAIL (remaining layers below); go test cmds/all, git, pkg/telemetry ok. external/podman/engine tests cannot build on the Linux gate host (btrfs/version.h missing; pkg/api/server build constraints): pre-existing venue gap, the same test failed to build in cmds/all on baseline a15ca61a. Open aix layers: d357b2789007 (go-git, in progress) and 2eb198f80e20 (qiangli/bash interp, frozen shell baseline; owner decision on whether aix stays red for rc.50).
