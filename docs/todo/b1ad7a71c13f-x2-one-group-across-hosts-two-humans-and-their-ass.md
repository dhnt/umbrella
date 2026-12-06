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
