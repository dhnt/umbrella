---
id: 6674cc01528f
kind: spike
title: 'C0: Survey at source before any change'
seq: 3582
status: done
priority: p0
labels:
    - comms
reporter: claude-fable5.2
created: 2026-12-04T18:03:59.847351Z
assignee: claude-fable5.2
sprint: 789
sprint_id: df772eb5-2f82-5608-92a6-4361f87feaaa
sprint_title: 'bashy chat and meet: one conversation path (room first, one resolver, one inbox)'
closed: 2026-12-04T22:52:49.527214Z
closed_by: claude-fable5.2
---

Confirm against current code, and write the findings into the plan before C1 starts: where chat, meet, mb and peer-direct chat each resolve a recipient today; which stores each writes; how a steward-addressed peer-direct message reaches (or misses) bashy inbox; what Sprint 788 T3 delivered for message channels; which agent- or user-facing texts say klatch. Stories C1 to C6 are confirmed, cut or merged, with reasons. Acceptance: findings in docs/sprint-789-master-execution-plan.md. Depends on Sprint 788 T3.

## Triage, 2026-12-04

Start now; do not wait for Sprint 788. The one survey item that needs Sprint 788 T3 (what it delivered for message channels) moves to C2, which is the story that depends on it. Add to the survey: the open todo 39e36a8a770b (one @NAME addressing form through the roster), which C1 now absorbs.

## Rescope, 2026-12-04 (second)

Priority raised to p0: this story is first. Owner decisions the same day changed how a message crosses hosts: a room is a directory of messages; local members read and write it; remote members push to and pull from hub storage the parties own (a Git repository first); the hub holds no message body. Add three questions to the survey:
- Is the room store one file per message today, named by message id? If not, what is the smallest change that makes two hosts writing at once safe.
- Where does the storage pointer for a circle live, and how does a member's host learn it on today's public wire.
- What does `meet --shared` need to use hub storage in place of the session relay.

## C0 result, 2026-12-04

Done. Findings are in docs/sprint-789-master-execution-plan.md, section "C0 findings, 2026-12-04", read from yoke dff97e18, bashy 0792d641 and outpost 054f8c5. Result: C1, C2, C4, C5 and C6 confirmed (C1 and C4 smaller, C2 reshaped); C3 merged into C2. The Sprint 788 T3 item was moved to C2 at triage. One item not verified, recorded there: whether a circle card's links reach members unchanged.
