---
id: 48526f24b3f2
kind: bug
title: mb and meet adapters dropped the cross-host relay and audience seams
seq: 3580
status: wontfix
priority: p1
labels:
    - comms
reporter: claude-fable5.2
created: 2026-12-04T17:53:53.414241Z
closed: 2026-12-06T01:58:39.267997Z
---

Failing behavior (read from source, reproduced as failing unit tests in the adapter module):
- `bashy mb send name@host` never asks the session roster (bus.RemoteResolve nil), so the address falls to local resolution.
- `bashy mb send` with an audience selector is refused: "selector resolver is unavailable" (bus.FleetSelect nil).
- `bashy meet open --shared` is refused: "needs the relay bashy wires" (meet.SharedSessionID nil).
- a post to an already shared room stays on the local host with no error (meet.RelayShared nil).

Venue: not environment. The same result on any host, since the hooks are unset in the adapter binaries that `bashy mb` and `bashy meet` run.

Bisect: bashy a7492018 (mb) and f93171dc (meet), 2026-11-21, converted the verbs to standalone adapters. The hand-made copies of the wiring left these seams out; the in-process wiring and the inbox and sprint adapters kept them. The adapter tests asserted only some hooks, so nothing failed.

Class: product defect.

Fix: one internal package, bashy yoke/internal/commswire, used by both adapters; tests assert every seam after wiring.

Remaining: cross-host check on two paired sandbox hosts (mail to name@host; a shared-room post seen on the second host) at the next gate run. Follow-up: fold the copies in yoke/inbox, yoke/sprint and internal/agentos into the same package.

## Triage, 2026-12-05 night (owner's go on the revised plan)

Closed as merged into story 6344b942f403 (Sprint 795). Its acceptance carries this item.
