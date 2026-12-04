---
id: 5808faf09fca
kind: test
title: 'C6: End to end with fakes on three systems'
seq: 3587
status: todo
priority: p1
labels:
    - comms
reporter: claude-fable5.2
created: 2026-12-04T18:04:06.982013Z
sprint: 789
sprint_id: df772eb5-2f82-5608-92a6-4361f87feaaa
sprint_title: 'bashy chat and meet: one conversation path (room first, one resolver, one inbox)'
---

With a fake hub and two sandbox owners on Windows, macOS and Linux: owner A's agent sends with bashy chat; owner B's steward reads it once in bashy inbox and replies; a non-member is refused; a retry is not a second message; a non-owner asking for a launcher operation is refused. Also the cross-host checks left open on todo 48526f24b3f2: mail to name@host, and a shared-room post seen on the second host. Minutes, no live account. Depends on C1 to C4. Host: the gate host.

## Triage, 2026-12-04

Split with Sprint 788 T8 so nothing is asserted twice. T8 owns access: non-member refused, member read and change, launcher operation refused, using the room tool as its example. This story owns delivery: recorded once in the room, read once in the inbox, reply, retry not a second message, and the cross-host checks from todo 48526f24b3f2. Run with the Sprint 788 gate switch on, after T8.

## Rescope, 2026-12-04 (second)

Owner decisions the same day change the fixture, not what is asserted. The two sandbox owners share one throwaway local Git repository as hub storage; no fake relay is needed for chat and no live account is used. Add one case: with no hub storage configured, a cross-outpost send is refused with one next step and nothing is sent. Depends on C1 to C4 and on Sprint 788 T8.

Owner note, 2026-12-04: assert the loud failures and their repair. An invalid recipient and missing hub storage each exit non-zero with their cause code and nothing sent; the fake user's agent runs the named skill-script and the same send then succeeds.
