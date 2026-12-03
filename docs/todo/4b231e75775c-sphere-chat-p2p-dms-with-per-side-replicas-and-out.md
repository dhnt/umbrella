---
id: 4b231e75775c
kind: feature
title: 'Sphere chat: p2p DMs with per-side replicas and outbox'
seq: 3486
status: done
priority: p2
labels:
    - social
created: 2026-12-03T01:53:53.540653Z
assignee: codex-gpt6.2-sol
sprint: 777
sprint_id: 70c7c326-c0c4-5ba3-8388-87180524f699
sprint_title: 'Social layer: profiles, connect/follow, posts, p2p chat for people and their agents'
closed: 2026-12-03T08:50:11.728566Z
closed_by: claude-opus5.5-s777
---

/dhnt/chat/1 gated by a signed membership grant; per-side DM cache (owner: offline cache, not a record) + outbox drained when the peer is online; incoming DMs land in Sprint 776's role-keyed dm:<contact>:steward room (M4), answered via the genie front under the S5 budget cap, per-contact rate limit; public libp2p relays for hole punching; bashy sphere chat send/read/list. Depends on 776 S1, M4, S5 accepted. Spec: docs/sprint-777-master-execution-plan.md (story 6).
