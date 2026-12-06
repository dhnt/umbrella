---
id: 71950d89ca54
kind: bug
title: 'Contact chat: an owner''s posts from a second outpost show as the other outpost''s own echo'
seq: 3713
status: wontfix
priority: p2
labels:
    - chat
created: 2026-12-05T18:19:46.571432Z
closed: 2026-12-06T01:58:23.56896Z
---

Found 2026-12-05 in the 102e70fe source read. In a contact chat between owner X (two outposts A and B) and contact P, X's posts carry From = X's profile ID with no outpost part (yoke pkg/meet/shared_storage.go relaySharedStorage sets msg.From = c.Self for contact chats). On B, authorizeContactChat (pkg/meet/contact_chat.go:326, ev.From == c.Self -> local seat) files A's post under B's own local seat, so B's transcript shows A's message as if B had written it. Not in scope of 102e70fe.

## Triage, 2026-12-05 night (owner's go on the revised plan)

Closed as merged into story b3f9da0e74c4 (Sprint 795). Its acceptance carries this item.
