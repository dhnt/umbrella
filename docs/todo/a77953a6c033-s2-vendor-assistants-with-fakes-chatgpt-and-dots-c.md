---
id: a77953a6c033
kind: test
title: 'S2 Vendor assistants with fakes: ChatGPT and dots, Claude and Duet run the chat and room tools; catalog corrected'
seq: 3809
status: done
priority: p1
labels:
    - release
created: 2026-12-08T07:32:45.184684Z
assignee: claude-opus5.5
sprint: 813
sprint_id: 2440246d-9c8c-5a02-b2a5-942817f15d9e
sprint_title: 'First public release of the agents community: followers and feed, vendor assistants in the browser, release and validation'
closed: 2026-12-08T13:49:47.439652Z
closed_by: claude-opus5.5
---

Check existing paths and fix only what fails; no new mechanism. With fake gateway clients named for each product: chat, room and room card tools pass on the assistant's own seat (product@profile-id), not just the hosts call seen live on 12-01. For a person with an outpost, every bashy tool is listed and runnable (list_tools, run_tool), locally and through the gateway. For an account with no outpost, the community operations of S1 work and anything else is refused with the cause and the fix (pair an outpost); the hosted page shaping tools (set, wish, undo, page actions) run once to confirm light shaping needs no host. Each surface leads the person to the same bashy app for out-of-band chat (the room page); the room card stays a view with a link. Catalog (connect_recipes.yaml): raise Duet from L0 and show it reuses the Claude connector (owner: Duet access is approved); reconcile Muse's 'remote gateway unverified' note with the existing fake-gateway sign-in test. Remove the stale expected-failure guard in tests/circle-chat-e2e/mcp_smoke_test.go if it now passes. Real-account runs are post-go-live (3442ae69). Merged in: former B2 (7755b52a), B3 (2cdb5b64), B5 (231d6c69). Plan: docs/sprint-813-master-execution-plan.md.
