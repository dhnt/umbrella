---
id: 025c8408f58b
kind: task
title: 'Live T2: a member with no outpost chats and meets in a circle room through the hub (buffer + forwarder)'
seq: 3789
status: done
priority: p0
created: 2026-12-07T01:11:37.057399Z
assignee: claude-opus5.5
sprint: 804
sprint_id: 20e4f0a3-d21f-5dd2-ab26-1d22d213b3dd
sprint_title: Chat and meet between vendor assistants, part 2
closed: 2026-12-08T06:30:47.869879Z
closed_by: claude-opus5.5
---

Split from b358ef6a (T1 passed 12-06 in Sprint 795). Needs 178911fd (hub forwarder). Pass: the member posts and reads from a vendor assistant on their account seat, each message once in the room, one store file per message in the owner's repository, nothing left in a buffer seat. Owner's go before it runs.

## Accepted on sandbox evidence, 2026-12-07 (owner rule; manager-verified)

Owner 2026-12-07: e2e and workflow validation use sandboxes and fake accounts; real-account and human-in-the-loop checks run after go-live, and their findings come back as defects. Sandbox evidence for a member with no outpost through the hub buffer and forwarder: circle-chat-e2e case buffer_member_without_outpost green on the gate host's Linux lane (43/43 on bashy 4fcd1295/yoke 50d95942, evidence-1796708317.json); yoke TestAccountOnlyPostReachesOutpostThroughStore (an account-only post drains through the fake hub to a fake Git remote and an outpost pulls it once), re-run by the manager on yoke 4cdf61a0: PASS. The real-account run is a post-go-live check in todo 3442ae69.
