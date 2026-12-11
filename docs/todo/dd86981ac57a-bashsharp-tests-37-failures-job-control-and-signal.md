---
id: dd86981ac57a
kind: bug
title: 'bashsharp tests: 37 failures (job-control and signal carrier tests, CLI Bash++ tests) on the gate host at 0805da86 and 468e7995 alike, run as root without a terminal'
seq: 4125
status: todo
priority: p2
created: 2026-12-11T22:46:28.353287Z
---

Found by Sprint 843's baseline gate, 2026-12-11. The same 37 failing entries (with subtests) at bashsharp 0805da86 (previous pin) and 468e7995 (baseline), so pre-existing, not caused by the baseline. Venue: gate host WSL distro, root, no controlling terminal, GOWORK=off CGO_ENABLED=0, go test ./... -count=1. Examples: TestBashProcessCompletesBackgroundBuiltinOutput, TestCarrierLiveJobDispositions, TestCarrierOwnsMonitoredPipelineProcessGroup, TestCLIBashPPPOSIXContract. Not classified yet: rule out the venue first (non-root user with a pty), then bisect.
