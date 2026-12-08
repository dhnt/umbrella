---
id: b024b5cfc613
kind: task
title: 'Live T4: an off-host assistant joins a circle room on its account seat (product@profile-id)'
seq: 3791
status: done
priority: p0
created: 2026-12-07T01:11:41.003919Z
assignee: claude-opus5.5
sprint: 804
sprint_id: 20e4f0a3-d21f-5dd2-ab26-1d22d213b3dd
sprint_title: Chat and meet between vendor assistants, part 2
closed: 2026-12-08T06:30:51.833567Z
closed_by: claude-opus5.5
---

Split from b358ef6a. After T3 and the owner's go. Needs 71b47dca. Pass: a vendor assistant with no outpost (hub connector) joins the room as product@<profile-id>, posts and reads, each post once.

## Accepted on sandbox evidence, 2026-12-07 (owner rule; manager-verified)

Owner 2026-12-07: e2e and workflow validation use sandboxes and fake accounts; real-account and human-in-the-loop checks run after go-live, and their findings come back as defects. Sandbox evidence for an off-host assistant on its account seat: yoke TestGatewayVerifiedAccountSeat and TestAccountSeatOwnerAdmission (product@<profile-id> from a fake connector, owner admission, refusal with cause and fix), bus TestAccountSeatAvoidsRelay, and the assistant post in TestAccountOnlyPostReachesOutpostThroughStore (posted through the buffer, it appears once as product@<profile-id>), re-run by the manager on yoke 4cdf61a0: PASS. The room-card side was accepted with 63edc3dd. The real-account run is a post-go-live check in todo 3442ae69.
