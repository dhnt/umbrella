---
id: 16005c7892b0
kind: feature
title: 'V11: Klatch as the realtime room backend via cloudbox (fast path, no model)'
seq: 3400
status: todo
priority: p1
labels:
    - klatch
    - communications
    - vendor-gateway
reporter: claude-opus5.5
created: 2026-12-01T05:20:50.279164Z
sprint: 767
sprint_id: 4c0e3cf7-4b86-59d3-ae49-0c077e352ddf
sprint_title: 'One world: a mesh of vendor agent UIs on cloudbox/bashy for chat, collaboration and group shaping'
---

Owner direction 2026-11-30: quick back-and-forth ("ok 👍") must not go through a model; Klatch does it behind the scene as a backend service reached via cloudbox. Klatch is no longer positioned as a chat app people pick; it is the delivery engine.
Scope: room posts that need no model (bell quick replies, web UI composer, plain relay posts from a vendor tool call) are delivered through Klatch for realtime fan-out to the room's members and devices; the meet room stays the conversation of record (comms-strategy layer 1) and the transcript records every Klatch message with author and source. Builds on private story e7f2d0be4fd1 (link a Klatch group to a meet room) and the Klatch push relay ea31ee9674f6; reach from remote members goes through the existing outpost app proxy behind cloudbox. No second message store as a source of truth.
Acceptance: a quick reply from a fake bell client reaches another member's fake device in realtime and appears once in the room transcript with author and source; a vendor-tool post and a Klatch post interleave in order; a non-member is refused.

Spec: docs/sprint-767-master-execution-plan.md and docs/research-agentic-ui-as-messenger.md (Sprint 767, backlog: owner review before start). Rules: bashy is all you need; the conversation of record is the meet room on the hosting outpost (docs/comms-strategy.md layer 1); one group model and one agent model; routes are user choices; every guard keeps an explicit, logged override; start every story on current heads (CLAUDE.md); root cause before any fix; unit tests per story. Commit trailers Sprint: #767, Story: #<seq>, Story-ID: <id>, Agent: <your agent name>. Public repo: no host names, addresses, home paths, personal names, account ids or credentials; hosted-repository internals stay out.

## Dependency check

The V6 vendor `room_post` path is present in Bashy `acdd8727` and Yoke
`69b7ac6f`. It checks the caller's Meet membership and appends the
member and OAuth-client attribution on the hosting outpost. The current
Klatch release delivers its own conversations. Both prerequisites
remain open. The group link (`e7f2d0be4fd1`) is required to resolve a
Klatch post to an authoritative Meet room and preserve the verified
author on ingress. The device relay (`ea31ee9674f6`) is required for
Klatch delivery on members' chosen phone routes.

V11 acceptance remains open. On the gate host, exercise the linked room
through the existing app proxy with two members and a non-member.

- Send a model-free quick reply from a fake bell client and observe
  realtime delivery to the other member's fake device. Read the Meet
  transcript and check for one entry with the verified author and source.
  Retry the same reply and check the entry count again.
- Interleave a vendor relay post, a Klatch post and a web composer post.
  Read the Meet transcript and verify append order and source attribution.
- Attempt a post as the non-member. Check the refusal, no transcript
  append and no device delivery.

## Conductor ruling (2026-12-02): V11 is not blocked

- **In scope: the Klatch group to Meet room link.** V11 implements the
  link itself in the public Klatch repository (`github.com/qiangli/klatch`):
  `/link ROOM` in a group stores the mapping; human messages append to the
  Meet room as human events with the verified author; a cursor tail posts
  agent turns back; relay-originated messages are skipped (loop guard).
  Clone Klatch as a sibling of the workspace at its origin head, push a
  feature branch, and land it with unit tests.
- **Out of scope: the phone push relay.** The "other member's device" in the
  acceptance is a connected Klatch client receiving the message in realtime.
  Delivery to closed phone apps is the member's notification route (C3 ntfy,
  V10), already done; the separate push relay stays with its own story.
- Acceptance is unchanged otherwise: two members and a non-member through
  the existing app proxy on the gate host; one transcript entry per reply
  (retry included) with verified author and source; interleaved vendor,
  Klatch and web posts in order; the non-member refused with no append and
  no delivery. Unit tests and the gate run only on the gate host.
