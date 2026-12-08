---
id: 1047ba9f9ed7
kind: task
title: '803 Step 2 item 1: a member who joins the circle after a room opened cannot post until a seated member runs meet invite; rooms opened for a team should admit the team''s members'
seq: 3795
status: todo
priority: p1
created: 2026-12-08T02:30:57.211504Z
sprint: 803
sprint_id: 063b166d-6a9a-5f7e-b17d-82aa99782315
sprint_title: 'Team space: A/O/C for any team style'
---

Plan: docs/sprint-803-master-execution-plan.md, Step 2 item 1. Filed because Step 1 showed it red.

**Evidence.** The circle-chat-e2e native gate ran on the gate host's Linux lane (bashy `39610ef8`, yoke `803d6fb2`, outpost `5d51b06b`, `CIRCLE_CHAT_MODE=native`), with fixture-name evidence in the lane's `evidence-1796696963.json`. 42 of 43 cases pass, every existing case among them. `late_joiner_three_accounts_one_room` is red. The third account joined the circle (through `recipient_membership_repair`) after A and B opened the room. It can observe the room but cannot post:

    meet: owner-outsider has no seat in board <room>; invite it with `bashy meet invite <room> owner-outsider`

**Root cause, narrower than the plan predicted.** The room's roster is fixed at open, so membership in the circle does not admit a seat. A remedy does exist: a seated member can add the seat with `bashy meet invite ROOM NAME`, one seat at a time. What is missing for a team space is admission by group: a room opened for a team should admit any active member of that team's group without a per-seat invite.

**Likely fix, from the plan:** a room opened with `--group` admits active members of that group in its circle. Shared intake already reads the circle, so it would add the group check, plus a member-side `meet join` that does the same thing on demand. Related todo `36e83cb524d5`.

**Acceptance:** `late_joiner_three_accounts_one_room` turns green without a per-seat invite, for a room opened for the team's group. A member outside the group is still refused, with cause and fix. All other gate cases stay green by name.

## Owner decision and build, 2026-12-07

Owner: "invite only and open group". A room stays invite-only by default (per-seat `bashy meet invite ROOM NAME`). It can be opened to a group, and an active member of that group in the room's circle then seats itself on its first post. Built on the existing open-board mechanism (OpenInvite, selfSeat) as yoke run #49. The bashy side follows: the team-space `room` step opens the room to the team's group, and the gate case opens the room that way.
