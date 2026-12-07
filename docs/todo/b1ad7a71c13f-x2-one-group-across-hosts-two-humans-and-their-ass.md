---
id: b1ad7a71c13f
kind: test
title: 'X2 One group across hosts: two humans and their assigned agents on two outposts shape one item and steer each other''s agents'
seq: 582
status: todo
priority: p1
labels:
    - group-shaping
created: 2026-11-20T21:43:12.833961Z
sprint: 803
sprint_id: 063b166d-6a9a-5f7e-b17d-82aa99782315
sprint_title: 'Team space: A/O/C for any team style'
---

The group e2e on the fleet-mirror venue (throwaway instance, several fake accounts, satellite owner not equal to host owner). Human A on outpost 1 and human B on outpost 2 are in one circle; each assigns an agent (G5). Run the Sprint 684 group-shape skill-script on one shared item with all four participants, then: A steers B's agent through the X1 path and B approves a pending prompt of A's agent remotely; an outsider and a removed member are refused; history shows owner and agent for every revision; every action used has its CLI verb. Evidence tied to the candidate commits. Depends on G4, G5 and X1. Contract: docs/plan-group-participation.md.

## Review in the context of Sprint 808, 2026-12-07

Owner 2026-12-07: review this sprint's stories against the community requirements (docs/design-dhnt-agent-community-requirements.md) and Sprint 808.

Serves requirement 3 (reach) and exchange, across machines. It is the across-host counterpart of Sprint 808 story 4 (bashy todo 5de216d9f8fa), which shows a first outside contribution inside one store and leaves across-machine work out. Two cautions. (1) Its stated dependencies G4, G5 and X1 come from the older group-participation plan; check their state at source before starting, as this story was moved here without them. (2) The reach it needs between two outposts is what Sprint 804 proves live; run this after Sprint 804's hub forwarder and seat stories unless the fleet-mirror venue gives both outposts a direct path. No acceptance change.
