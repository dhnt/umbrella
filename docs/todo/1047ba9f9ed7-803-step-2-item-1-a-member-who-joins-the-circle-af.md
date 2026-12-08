---
id: 1047ba9f9ed7
kind: task
title: '803 Step 2 item 1: a member who joins the circle after a room opened cannot post until a seated member runs meet invite; rooms opened for a team should admit the team''s members'
seq: 3795
status: done
priority: p1
created: 2026-12-08T02:30:57.211504Z
assignee: claude-opus5.5
sprint: 803
sprint_id: 063b166d-6a9a-5f7e-b17d-82aa99782315
sprint_title: 'Team space: A/O/C for any team style'
closed: 2026-12-08T05:55:04.44055Z
closed_by: claude-opus5.5
---

Plan: docs/sprint-803-master-execution-plan.md, Step 2 item 1. Filed because Step 1 showed it red.

**Evidence.** The circle-chat-e2e native gate ran on the gate host's Linux lane (bashy `39610ef8`, yoke `803d6fb2`, outpost `5d51b06b`, `CIRCLE_CHAT_MODE=native`), with fixture-name evidence in the lane's `evidence-1796696963.json`. 42 of 43 cases pass, every existing case among them. `late_joiner_three_accounts_one_room` is red. The third account joined the circle (through `recipient_membership_repair`) after A and B opened the room. It can observe the room but cannot post:

    meet: owner-outsider has no seat in board <room>; invite it with `bashy meet invite <room> owner-outsider`

**Root cause, narrower than the plan predicted.** The room's roster is fixed at open, so membership in the circle does not admit a seat. A remedy does exist: a seated member can add the seat with `bashy meet invite ROOM NAME`, one seat at a time. What is missing for a team space is admission by group: a room opened for a team should admit any active member of that team's group without a per-seat invite.

**Likely fix, from the plan:** a room opened with `--group` admits active members of that group in its circle. Shared intake already reads the circle, so it would add the group check, plus a member-side `meet join` that does the same thing on demand. Related todo `36e83cb524d5`.

**Acceptance:** `late_joiner_three_accounts_one_room` turns green without a per-seat invite, for a room opened for the team's group. A member outside the group is still refused, with cause and fix. All other gate cases stay green by name.

## Owner decision and build, 2026-12-07

Owner: "invite only and open group". A room stays invite-only by default (per-seat `bashy meet invite ROOM NAME`). It can be opened to a group, and an active member of that group in the room's circle then seats itself on its first post. Built on the existing open-board mechanism (OpenInvite, selfSeat) as yoke run #49. The bashy side follows: the team-space `room` step opens the room to the team's group, and the gate case opens the room that way.

## Gate after the first build, 2026-12-07 (gate host Linux lane, native)

- **Run 1** (bashy ea28aa4c, evidence-1796705327.json): 42/43. The late joiner failed with `unknown flag: --group`. Cause: the bashy root go.mod was bumped, but the nested verb-adapter module `bashy/yoke` (and seven other nested modules) still pinned yoke f5bfbb00. Fixed in bashy 3d59633a (every nested module bumped).
- **Run 2** (bashy 3d59633a, yoke cc6df5b4, evidence-1796705959.json): 42/43, with `unseated_sender_refused` and every other case green by name. The late joiner is still red. The circle member outside the group was refused with the plain per-seat message, not the group-named one.

**Root cause (product defect in the run #49 design), classified and recorded before any fix:**
1. The open invite is not replicated. `SetOpenTo` records `open_to` on the organizer's copy of the room only. The Git store carries only message posts (`shared_storage.go` refuses any other kind), so the late joiner's and B's copies have no `open_to`.
2. Only the circle owner can list the owner's groups (`/api/v1/groups` is the caller's own groups). `IsGroupCircleMember` runs with the local account's credential, so on the joiner's host and on B's host it can never admit anyone. `/api/v1/members/of` tells a member which circles it belongs to, but not its groups.

**Next design (manager, 2026-12-07; owner left design to the manager):** the circle owner's host is the admission authority, since it is the only party that can check the group.
- **Organizer's posts:** a post from the room's organizer carries the room's open group, and receiving copies record it.
- **The joiner's own post:** when the room is open to a group, the joiner's post is written as pending admission instead of refused, and the output says so.
- **The owner's host:** on intake it checks the group with the owner's credential. If the joiner is in the group, it seats them and publishes an admission post, which seats them on every other copy. If not, it holds the post, with a cause and fix that name the group and `bashy meet invite ROOM NAME`.
- **Other copies (B):** they hold an unseated sender's post until the owner's admission arrives, using the existing held-and-retry path.

## Built and gated, 2026-12-07 (manager-verified)

yoke `4cdf61a0` (run #51 plus a manager fix `50d95942`: a group hold is tagged `[group-post-held]` and reported by `bashy inbox`; before that it was silent, gate evidence-1796707672.json), bashy `831c3273`.
- A room opened with `bashy meet invite ROOM --group G` announces the open group from the organizer's seat, and every copy records it.
- A circle member's post on such a room is queued, and the command says it is pending admission by the circle owner for group G.
- The circle owner's host checks the group. A member of G is seated, and an admission post seats them on every other copy. Anyone else is held with a group-named cause and fix (`bashy meet invite ROOM NAME`, or `bashy group add G EMAIL`).
- Other copies hold the post until the admission arrives.
- Rooms with no open group are unchanged.

**Gate:** circle-chat-e2e native on the gate host's Linux lane, bashy `4fcd1295` / yoke `50d95942` (the same trees as main's `831c3273` / `4cdf61a0`), outpost `da4fc523`: **43/43**, evidence-1796708317.json. `late_joiner_three_accounts_one_room` is green with no per-seat invite, the outside-group post is held at the owner's host and absent from every transcript, and `unseated_sender_refused` and the 41 other cases are green by name.

**Lesson recorded:** a yoke bump must also reach bashy's nested modules (`bashy/yoke` builds the verb adapters). The first gate run failed on `unknown flag: --group` for that reason; fixed in bashy `3d59633a`.
