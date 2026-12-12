---
id: dd86981ac57a
kind: bug
title: 'bashsharp tests: 37 failures (job-control and signal carrier tests, CLI Bash++ tests) on the gate host at 0805da86 and 468e7995 alike, run as root without a terminal'
seq: 4125
status: done
priority: p2
created: 2026-12-11T22:46:28.353287Z
assignee: claude-fable5.2
sprint: 844
sprint_id: ee2034a4-9f8c-559b-b767-9b8b976d4bef
sprint_title: 'Baseline follow-ups: pre-existing gate-host failures and conducting slips from Sprint 843'
closed: 2026-12-12T01:02:11.178261Z
closed_by: claude-opus5.5-s844
---

Found by Sprint 843's baseline gate, 2026-12-11. The same 37 failing entries (with subtests) at bashsharp 0805da86 (previous pin) and 468e7995 (baseline), so pre-existing, not caused by the baseline. Venue: gate host WSL distro, root, no controlling terminal, GOWORK=off CGO_ENABLED=0, go test ./... -count=1. Examples: TestBashProcessCompletesBackgroundBuiltinOutput, TestCarrierLiveJobDispositions, TestCarrierOwnsMonitoredPipelineProcessGroup, TestCLIBashPPPOSIXContract. Not classified yet: rule out the venue first (non-root user with a pty), then bisect.
