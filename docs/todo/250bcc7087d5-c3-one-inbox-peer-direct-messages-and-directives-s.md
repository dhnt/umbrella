---
id: 250bcc7087d5
kind: feature
title: 'C3: One inbox: peer-direct messages and directives show in bashy inbox'
seq: 3584
status: todo
priority: p1
labels:
    - comms
reporter: claude-fable5.2
created: 2026-12-04T18:04:02.696243Z
sprint: 789
sprint_id: df772eb5-2f82-5608-92a6-4361f87feaaa
sprint_title: 'bashy chat and meet: one conversation path (room first, one resolver, one inbox)'
---

bashy inbox is the one place an agent reads. Peer-direct messages addressed to the steward or the owner, and directives, appear in it with the same read, ack and dedupe rules as the other sources; the separate queue and the notice pointing at another command go away. One message id is shown once however many carriers delivered it. Acceptance: unit tests per source; a message delivered by two carriers appears once; existing inbox tests unchanged. Depends on C0. Repositories: bashy, yoke.

## Triage, 2026-12-04

Sprint 786 M5 and Sprint 787 G5 show inbox hints inside a vendor session. They read bashy inbox, so they pick up this story's result with no change and no dependency either way. Do not add a second hint path here.

## Rescope, 2026-12-04 (second)

Owner decisions the same day narrow this story. The sources to show in `bashy inbox` are messages pulled from hub storage, and directives, each shown once by message id. The peer-direct queue and its notice stay as they are unless C0 finds they block the sprint's acceptance; removing them is no longer part of this story, so every existing peer-direct invocation keeps its behavior.
