---
id: 16005c7892b0
kind: feature
title: 'V11: Klatch as the realtime room backend via cloudbox (fast path, no model)'
seq: 3400
status: done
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
assignee: codex-gpt6.2-sol
closed: 2026-12-02T15:11:30.107941Z
closed_by: claude-opus5.5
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

## Worker candidate

- Yoke `f1e2d025` records room-wide relays directly in Meet. The bell and
  Klatch paths accept a stable retry key. Plain vendor posts retain their
  OAuth client attribution. Signed web posts retain the verified author.
  The Klatch read cursor projects the Meet transcript in append order.
- Bashy `badae2fa` calls that append path from `notify reply`. The caller
  can reuse `--request-id` when recovering a lost receipt. The gate built
  against the exact Yoke candidate using a temporary local module
  replacement. Update the standalone Bashy dependency after publishing Yoke.
- Klatch `0226c30a` is available as `s767-v11-meet-relay` in the
  isolated sibling checkout `../issue-116-klatch`. The worker contract
  leaves publication to the conductor. The group owner sends `/link ROOM` to
  `POST /meet/groups/GROUP/messages`. Send linked posts there as JSON with
  `text` and `request_id`. Connected devices resume with
  `GET /meet/groups/GROUP/messages?after=CURSOR&wait=1`. A linked group
  uses that endpoint for new messages. The older topic endpoint refuses
  linked writes so it cannot create a parallel conversation.
- `KLATCH_MEET_URL` points Klatch at the hosting Meet service. The service
  checks the exact Klatch proxy prefix from `BASHY_MEET_KLATCH_PREFIX`
  and the corresponding app key from `BASHY_MEET_KLATCH_SECRET`. The
  existing Meet app identity verification uses its own key. Provision
  those settings with the existing outpost app proxy.

The Linux gate passed the Yoke relay, gateway membership, and web post
tests at `f1e2d025`. It passed the Bashy member notification suite at
`badae2fa` against that Yoke candidate. During Klatch validation, a
separate link SELECT put a legacy native post into a SQLite read
transaction before its first write. A concurrent writer could prevent
the read transaction from upgrading, producing `SQLITE_BUSY`. The
candidate checks the link as part of the first write in the transaction.

Klatch unit tests `TestMeetGroupLinksThroughVerifiedIdentity` and
`TestSSOTeamMessaging` passed fresh at `0226c30a`. The Linux gate also
passed `TestV11ActualOutpostAppProxy` with Outpost `0ce49745`, Yoke
`f1e2d025`, and Klatch `0226c30a`. The fixture used fake cloud ingress
and the real Outpost app proxy with separate signing keys. A device
held an open read until the bell reply arrived. The retry yielded one
transcript entry, and the bell, vendor, Klatch and web entries arrived
in append order with source attribution. A host member outside the
linked group received 403 for reads and posts. The fixture is retained
in the worker's scratch directory. Live cloudbox provisioning and
verification remain release work.

## Integrated (conductor, 2026-12-02)

Producers merged to their main branches: yoke `f1e2d025` (Meet relay for room-wide posts without a model;
Klatch verified with its own outpost signing key), bashy `d3e06475` (bell quick replies through the Meet
relay), klatch `0226c30a` (deliver linked group messages from the Meet transcript; links stay consistent
when groups move or close; the link check in the first SQLite write). Gate: PASS on the Linux gate host
through the real outpost app proxy (waiting device got the reply, a retry made one transcript entry, four
sources in order, a non-member got 403). Bashy's standalone yoke and ycode pins move together at the next
release integration (the sibling-pin rule); live cloudbox provisioning and verification are release-train
items. V11 accepted.

## Correction (conductor, 2026-12-02): bashy half reverted until the pin moves

Bashy `d3e06475` was reverted on main (`ecb8a8cc`): it calls `meet.PostRoomRelay`, `RoomRelayOrigin` and
`RoomRelayBell` from yoke `f1e2d025`, while bashy still pins yoke `69b7ac6f`, so a standalone
(`GOWORK=off`) build of `internal/membernotify` failed on main. Root cause: the conductor merged the consumer
without the producer pin; the run's workspace `go.work` hid it. The yoke (`f1e2d025`) and klatch (`0226c30a`)
halves stay merged. The bashy half re-lands with the coupled yoke/ycode pin move (with D9), verified with a
standalone build. V11 stays accepted on its gate evidence; delivery completes with that re-land.

Conductor (2026-12-02): bashy half re-landed on main as `145e9464` together with the yoke/ycode pin move (`825ca13b`); standalone `internal/membernotify` green.
