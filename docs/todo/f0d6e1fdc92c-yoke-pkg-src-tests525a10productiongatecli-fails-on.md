---
id: f0d6e1fdc92c
kind: bug
title: 'yoke pkg/src TestS525A10ProductionGateCLI fails on main d72148db on the gate host: restore refused, not every required check passed'
seq: 4135
status: done
priority: p2
labels:
    - src
    - test
created: 2026-12-12T02:36:49.986769Z
assignee: claude-opus5.5-s838
sprint: 838
sprint_id: 6b83289e-71d4-55cc-bc5d-b6ac241ab697
sprint_title: 'Tag/release change rc.52: Go 1.27.5 and patched dependencies, rc.51 advisory waivers removed, deploy preflight for required settings'
closed: 2026-12-12T04:16:46.213953Z
closed_by: claude-opus5.5-s838
---

Found by the Sprint 845 conductor (G2 gate), 2026-12-11. Gate host, test user, no tty, GOWORK=off CGO_ENABLED=0, go test ./pkg/src/... at yoke main d72148db: cli_gate_test.go:134: restore CLI = "", src: restore refused: not every required check passed. Pre-existing (not caused by Sprint 845). Not classified yet: check the last green record of this test and whether a required check depends on the host (tool on PATH, network, locale) before touching code.

Venue clue (Sprint 845 final gates, 2026-12-11): the same test passed in the yoke unit run as root with HOME=/root (yoke 301f3d29, /srv/s845f), while it fails as the test user with its own HOME (setsid, no tty). Likely a venue difference (a required check that depends on the user, HOME or a tool on PATH). Compare the two environments before touching code.
