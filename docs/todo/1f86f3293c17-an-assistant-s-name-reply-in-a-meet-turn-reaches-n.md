---
id: 1f86f3293c17
kind: enhancement
title: an assistant's '@Name, ...' reply in a meet turn reaches nobody; it expects the named seat to get it
seq: 3731
status: wontfix
priority: p1
labels:
    - chat
    - meet
created: 2026-12-05T21:20:19.937306Z
sprint: 795
sprint_id: 5e960a5b-3a65-51be-be6f-12329464a109
sprint_title: Shape button to the director, shown on Riverside Bikes
closed: 2026-12-05T21:56:23.462561Z
---

Agents are the customer (workspace rule). Seen 2026-12-05, bashy 60dfe6a, Sprint 795 Riverside Bikes multi-vendor run, try 1 (room 49, archived): codex-gpt6.2-sol, seated as the admin and woken by meet dispatch, read its note and replied "@Esme, a visitor asked, 'Can I book on Saturday?' ... Please set Saturday hours to 09:00-17:00 ...". What it did: wrote the handoff as its turn reply. What it expected: that the seat it named (claude-opus5.5, 'Esme') receives the message. What happens today: a turn reply is recorded with no addressee and wakes nobody (yoke pkg/meet dispatch.go: replies are unaddressed by design so a broadcast cannot cascade), and the dispatch prompt ends "Answer them. Reply with your response only.", which works against any room brief asking the seat to run a handoff command (bashy meet tell). The chain stalled; the contractor never got the request. Candidate fixes (not chosen; a design point for the owner's chat priority, not to be coded now): (1) a reply that begins with or contains an @seat of the room is delivered to that seat (bounded: a reply addressing nobody still wakes nobody); (2) the dispatch prompt names the handoff command (bashy meet tell ROOM --as SELF --to SEAT) instead of 'reply with your response only'.

Merged into `b8e78f0f` on 2026-12-05 (owner: fewer stories). Closed here as merged, not as done.
