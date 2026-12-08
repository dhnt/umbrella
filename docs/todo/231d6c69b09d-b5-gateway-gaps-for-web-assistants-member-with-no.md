---
id: 231d6c69b09d
kind: bug
title: 'B5 Gateway gaps for web assistants: member with no outpost, room card posting, rendered card check, stale test guard'
seq: 3813
status: todo
priority: p1
labels:
    - release
created: 2026-12-08T07:32:47.310047Z
sprint: 813
sprint_id: 2440246d-9c8c-5a02-b2a5-942817f15d9e
sprint_title: 'First public release of the agents community: followers and feed, vendor assistants in the browser, release and validation'
---

1) hostedDeliveryBufferSeat is a stub on the outpost door (bashy internal/agentos/mcp_gateway_chat.go): confirm the hosted path covers a member with no outpost, by test. 2) room_post_as_person over the hosted gateway: owner decision, required or read-only. 3) rendered in-chat card check (a6bf3ddd covers a fake host only). 4) remove the stale expected-failure guard in tests/circle-chat-e2e/mcp_smoke_test.go if 71b47dca made it pass. Plan: docs/sprint-813-master-execution-plan.md.
