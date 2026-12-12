---
id: f0d6e1fdc92c
kind: bug
title: 'yoke pkg/src TestS525A10ProductionGateCLI fails on main d72148db on the gate host: restore refused, not every required check passed'
seq: 4135
status: todo
priority: p2
labels:
    - src
    - test
created: 2026-12-12T02:36:49.986769Z
sprint: 845
sprint_id: 59d54cbd-44d3-5c99-815b-5d98839f51fa
sprint_title: 'dhnt/bashy: rename the umbrella and set bashy up for software shaping (one contribution route for everyone)'
---

Found by the Sprint 845 conductor (G2 gate), 2026-12-11. Gate host, test user, no tty, GOWORK=off CGO_ENABLED=0, go test ./pkg/src/... at yoke main d72148db: cli_gate_test.go:134: restore CLI = "", src: restore refused: not every required check passed. Pre-existing (not caused by Sprint 845). Not classified yet: check the last green record of this test and whether a required check depends on the host (tool on PATH, network, locale) before touching code.

Venue clue (Sprint 845 final gates, 2026-12-11): the same test passed in the yoke unit run as root with HOME=/root (yoke 301f3d29, /srv/s845f), while it fails as the test user with its own HOME (setsid, no tty). Likely a venue difference (a required check that depends on the user, HOME or a tool on PATH). Compare the two environments before touching code.
