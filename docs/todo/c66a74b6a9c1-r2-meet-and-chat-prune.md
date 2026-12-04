---
id: c66a74b6a9c1
kind: feature
title: 'R2: meet and chat prune'
seq: 3616
status: todo
priority: p2
created: 2026-12-04T22:54:56.575155Z
sprint: 793
sprint_id: 7dd26da5-18d7-58ca-b5fe-bcdf301c763e
sprint_title: 'Message retention: keep forever, prune by date and fields'
---

bashy meet prune (one directory per meeting: date, room/title, participants) and bashy chat prune (session output), same filters and guard as R1. Acceptance (fixtures): filtered meetings and chat outputs listed then removed; a meeting with an open (unended) session is kept. Depends on R1's filter vocabulary. See docs/design-message-retention-prune.md.
