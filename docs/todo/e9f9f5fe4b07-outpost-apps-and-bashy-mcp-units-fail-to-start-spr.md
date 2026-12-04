---
id: e9f9f5fe4b07
kind: bug
title: outpost apps and bashy-mcp units fail to start (sprint board console down)
seq: 3607
status: done
priority: p0
labels:
    - outpost
created: 2026-12-04T21:11:48.42527Z
assignee: claude-opus5.5
closed: 2026-12-04T21:41:53.68524Z
---

Symptom (dev box, 2026-12-04 from 11:49 PST, after a dev bashy install):
outpost units `apps` (the web console that serves the sprint board) and
`bashy-mcp` are `failed`.

Root causes (product defects, both in yoke pkg/fleet baseline units):
1. apps: the unit runs `bashy apps serve`. Sprint 781 B10 (bashy 2c67ecac)
   retired `apps` as the hidden alias of `app`, so `apps` is now the
   vendor-apps skill-script: "bashy: apps: command not found", exit 127.
   The unit test pinned the old argv, so nothing failed when the alias went.
2. bashy-mcp (since yoke 514b209f, Nov 15): the unit passes
   `--listen {bind}:{port}` and `{bind}` expands to the fleet word
   "loopback"; mcp's loopback check resolves only IPs and "localhost", so it
   refuses "loopback:22750" and exits 2.

Fix: apps unit runs `bashy app serve`; mcp accepts host "loopback" as
127.0.0.1 (same as localhost). Tests: TestAppsUnitExecMatchesServeFlags,
transport test adds loopback:0.

Dev box bridge until bashy updates: exec overrides in the local service
overlays apps.yaml and bashy-mcp.yaml under the user's bashy config dir.
Remove both exec lines after `bashy update` to a build with this fix.
Not in scope: brainstorm-link binds a stale fixed LAN IP (user unit).

Landed 2026-12-04: yoke 93bda4cd (fix + tests), ycode 271496c, outpost
ba88b79, bashy 30362379. Verified on the dev box: yoke mcp, pkg/fleet and
TestAppsUnitExecMatchesServeFlags pass; GOWORK=off builds of ycode,
outpost, bashy cmd/bashy and the outpost adapter; TestSiblingPinsAgree and
agentos TestSrcPins/TestApps pass. Live on the dev box through the
temporary overlays: apps active (healthz 200), bashy-mcp listening on
127.0.0.1:22750. Open: remove the overlay exec lines after `bashy update`.

Closed 2026-12-04: bashy ece0b21 installed on the dev box by the agent (BASHY_UPDATE_ALLOW_AGENT=1); overlay exec lines removed; apps and bashy-mcp active with health ok on the built-in units (bashy service status).
