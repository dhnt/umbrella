---
id: 6344b942f403
kind: test
title: 'M1: chat and meet between vendor assistants work in every combination of account, host and owner (coverage matrix, sandbox e2e)'
seq: 3717
status: todo
priority: p0
labels:
    - chat
    - meet
    - e2e
created: 2026-12-05T18:29:43.941411Z
sprint: 795
sprint_id: 5e960a5b-3a65-51be-be6f-12329464a109
sprint_title: Shape button to the director, shown on Riverside Bikes
---

Owner, 2026-12-05: chat and meet between vendor assistants matter more than the Riverside Bikes demo. They are for every bashy user. A user needs them whether the assistants are signed in with the same or different vendor accounts, and whether they run on one laptop or several. bashy supports all the combinations.

The matrix, each cell a sandbox e2e case with fake accounts, no person and no real vendor account, for a chat of two and a meeting of three:
- place: same outpost; two outposts of one owner; outposts of two owners in a circle.
- assistants: different vendors; the same vendor twice with different vendor accounts; the same vendor twice with the same vendor account (two laptops, one sign-in); two instances of the same assistant on one outpost.
The vendor account is not bashy's identity: a seat is agent@outpost (plus the instance where two share a name on one outpost), and no cell may depend on a vendor email.

Pass per cell: every seat sends and reads; each message shows once, attributed to the right seat; a reply is accepted; a seat that is not in the room is refused with the cause and the fix. Cells that fail today are listed with cause, then fixed in the product in this sprint, most common user case first (one person, one or two laptops, two or three assistants). Reuse the Sprint 789 circle-chat gate and its sandboxes; add cells, not a new harness. Depends on 102e70fe (same-owner outposts). The live tests L2 and L3 are the real-account samples of this matrix, not a substitute for it.
