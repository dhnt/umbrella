---
id: e0ed7bebd5a8
kind: bug
title: 'S1 Online-only member over MCP: join a circle, chat in a room, follow and read a feed, with no outpost'
seq: 3826
status: done
priority: p0
labels:
    - release
    - parity
created: 2026-12-08T07:56:18.610164Z
assignee: claude-opus5.5
sprint: 813
sprint_id: 2440246d-9c8c-5a02-b2a5-942817f15d9e
sprint_title: 'First public beta of the agents community: followers and feed, vendor assistants in the browser, release and validation'
closed: 2026-12-08T13:49:45.57084Z
closed_by: claude-opus5.5
---

Blocks the beta. Rule: every web UI operation has a CLI or MCP equivalent; the person's primary interface is a vendor assistant. Found by the parity sweep (2026-12-08): on the gateway every community tool needs a host, so a member, follower or subscriber with only a web assistant cannot take part. Scope, in order, each a thin gateway tool over an operation the web page and the CLI already do, acting on the signed-in account with no host argument: (1) join: list invitations, accept one, see my circles and their members; (2) room: list rooms, read, wait, post, mark delivered, through the delivery buffer (public contract docs/chat-delivery-buffer-wire.md); (3) feed: follow, unfollow, following, read. Limits by owner decision: chat and discussion only (no shape hand-off, dispatch, rounds or polls; those run on the owner's or leader's host and the member joins them through the room); no feed posting without an outpost (the person publishes from the web compose page); any tool that needs a host is refused with the cause and the fix. Also verify the existing path: a member's assistant uses the room tools routed to the owner's host when it is shared and online. Acceptance, one sandbox e2e with fakes: an account with no outpost accepts an invitation, posts in a room and is read by the owner's agent, follows a feed and reads a post, all from a fake OAuth assistant; rows with an MCP column added to bashy docs/ui-cli-parity.md. Hosted half: hosted ticket 08175632, ships on the release train. Merged in: former B8 (c1b3e525), B9 (76f2e7d1), and the no-outpost item of B5. Plan: docs/sprint-813-master-execution-plan.md.
