---
id: 4b231e75775c
kind: feature
title: 'Sphere chat: p2p DMs with per-side replicas and outbox'
seq: 3486
status: todo
priority: p2
labels:
    - social
created: 2026-12-03T01:53:53.540653Z
sprint: 777
sprint_id: 70c7c326-c0c4-5ba3-8388-87180524f699
sprint_title: 'Social layer: profiles, connect/follow, posts, p2p chat for people and their agents'
---

/dhnt/chat/1 gated by a signed membership grant; each outpost keeps a replica, sends drain from an outbox when the peer is online; public libp2p relays for hole punching; bashy sphere chat send/read/list. Amends the hosting-outpost record ruling for 1:1 DMs (owner to confirm). Spec: docs/sprint-777-master-execution-plan.md (story 6).
