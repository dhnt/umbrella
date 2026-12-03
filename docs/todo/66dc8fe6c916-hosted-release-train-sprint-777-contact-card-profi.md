---
id: 66dc8fe6c916
kind: task
title: 'Hosted release train: Sprint 777 contact card (profile API + niwota.info page), on hosted dev since this note. Train checklist: niwota.info DNS + app domain/ingress active; session cookie domain; live: owner sets visibility public and a card, anonymous GET niwota.info/<id> shows only the public card, hidden id and unknown id return identical 404, bashy profile show/set and contacts sync with the paired host token, PUT needs a profile:write token. Not live until the train.'
seq: 3491
status: todo
priority: p1
labels:
    - release-train
created: 2026-12-03T07:54:10.19709Z
---

Also on hosted dev (6b4ea92): POST /api/v1/peer/chat-ticket for Sprint 777 sphere chat (story 6). Train live check: two members' outposts exchange a sphere chat message; a non-member gets the same 404 as an unknown id.
