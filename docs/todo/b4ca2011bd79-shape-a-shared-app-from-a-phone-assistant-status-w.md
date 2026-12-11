---
id: b4ca2011bd79
kind: feature
title: 'Shape a shared app from a phone assistant: status, wish and approve on the one dhnt connector seat (Duet, dots, minis)'
seq: 4061
status: done
priority: p1
labels:
    - shaping
    - team-space
    - gateway
created: 2026-12-11T06:27:13.214882Z
assignee: claude-fable5.2-s837
sprint: 837
sprint_id: f5467ac6-d791-57fd-bfcf-f2cd3bff78f5
sprint_title: 'Every shipped starter works as designed and advertised: start, create, shape, share, today (six starters, one evidence record)'
closed: 2026-12-11T07:37:27.579173Z
closed_by: claude-fable5.2-s837
---

Sprint 837, from the typical team case (790c0f68, row 4). B (dots) and C (Gemini minis) want to file a wish on A's team app from the phone assistant, and A (Claude Duet) wants to see and approve a candidate. Today the gateway seat of a phone assistant carries chat, room and room card tools only. The app's site MCP (shape_wish, shape_approve and the rest) is reachable from a laptop through the member's outpost; from a phone it needs the app's own MCP URL added as a remote connector, which no test covers and vendor plans restrict.

Behaviour: a person signed in on a phone assistant, through the one dhnt connector already connected, can for an app shared with them: list it, read its shape status, file a wish, and (with approve scope) approve or refuse a candidate. The call is carried to the app's host by the existing routes (the caller's own outpost when it is online, else the gateway task route to the owner's host); scopes are checked on the owner's host as they are today. When no route is up, the answer names the cause and the fix. Consent stays with the person: approval is shown and confirmed through the approval chain.

Bounds (standing owner rulings): no hosted bashy and no app data or app features on the hub; the hub stays an untrusted relay for anything that executes on a machine; gateway calls keep the one gate (no delete, permissions or secrets from a gateway call; a dry run before approval). Public wire protocol only in this repo; any hosted-side change is a separate private item that rides the release train.

Inspect first: what the gateway seat already exposes (run_tool reach to the caller's outpost, the task route, Sprint 813 B7 to B10 tools, Sprint 822 gate) and bashy internal/agentos/mcp_site.go. The smallest link may be a verb that already exists and only needs listing on the seat. Report the finding and the proposed link on the story before building if it needs a hosted change or a new wire message.

Acceptance: fake-gateway clients named duet, dots and minis: wish from dots and minis, approve from duet, each PASS against a shared starter app on a fake owner host; refusal rows for no route, no scope and a non-member, each with cause and fix. Real accounts are post go-live.
