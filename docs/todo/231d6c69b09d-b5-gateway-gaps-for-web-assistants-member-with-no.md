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

**Owner steer, 2026-12-07 (replaces item 2 below; no owner decision is pending):** no new posting path is built over the hosted gateway. On every surface (Duet, dots, desktop, terminal) the person uses the same bashy app to chat, post and view: an out-of-band channel beside the vendor assistant's own chat. Chat and meet were built in earlier sprints (the meet web app, the hosted room page, the room card). The work here is to check, with fakes, that each surface leads the person to that same app, and to fix only what fails. The room card stays a view with a link to the app.

1) hostedDeliveryBufferSeat is a stub on the outpost door (bashy internal/agentos/mcp_gateway_chat.go): confirm the hosted path covers a member with no outpost, by test. 2) room_post_as_person over the hosted gateway: owner decision, required or read-only. 3) rendered in-chat card check (a6bf3ddd covers a fake host only). 4) remove the stale expected-failure guard in tests/circle-chat-e2e/mcp_smoke_test.go if 71b47dca made it pass. Plan: docs/sprint-813-master-execution-plan.md.
