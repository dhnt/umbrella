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
