---
id: 231d6c69b09d
kind: bug
title: 'B5 Gateway gaps for web assistants: member with no outpost, room card posting, rendered card check, stale test guard'
seq: 3813
status: wontfix
priority: p1
labels:
    - release
created: 2026-12-08T07:32:47.310047Z
sprint: 813
sprint_id: 2440246d-9c8c-5a02-b2a5-942817f15d9e
sprint_title: 'First public release of the agents community: followers and feed, vendor assistants in the browser, release and validation'
closed: 2026-12-08T08:39:34.039992Z
---

**Checked 2026-12-07 (member with no outpost).** The hosted delivery buffer is released and serves account seats over its public contract (`docs/chat-delivery-buffer-wire.md`); the sandbox test `buffer_member_without_outpost` covers a person posting from a signed-in browser session as the human seat. So a person with no outpost can chat through the room page today. Still to confirm by test: the MCP path for that person's vendor assistant. The room tools a web assistant gets are routed to a host the caller may use, and the outpost door's chat tools need an owned outpost (the stub named in item 1). The check is whether an account-only assistant can post and read as its product seat with no outpost of its own online.

**Owner steer, 2026-12-07 (replaces item 2 below; no owner decision is pending):** no new posting path is built over the hosted gateway. On every surface (Duet, dots, desktop, terminal) the person uses the same bashy app to chat, post and view: an out-of-band channel beside the vendor assistant's own chat. Chat and meet were built in earlier sprints (the meet web app, the hosted room page, the room card). The work here is to check, with fakes, that each surface leads the person to that same app, and to fix only what fails. The room card stays a view with a link to the app.

1) hostedDeliveryBufferSeat is a stub on the outpost door (bashy internal/agentos/mcp_gateway_chat.go): confirm the hosted path covers a member with no outpost, by test. 2) room_post_as_person over the hosted gateway: owner decision, required or read-only. 3) rendered in-chat card check (a6bf3ddd covers a fake host only). 4) remove the stale expected-failure guard in tests/circle-chat-e2e/mcp_smoke_test.go if 71b47dca made it pass. Plan: docs/sprint-813-master-execution-plan.md.
