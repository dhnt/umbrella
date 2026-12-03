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
sprint: 779
sprint_id: 0d57f46c-8e6a-5398-85a0-2ca1fdb75012
sprint_title: 'Share apps part 2a: production check of members who reach built-ins only through another app''s grant (release prerequisite)'
---

Also on hosted dev (6b4ea92): POST /api/v1/peer/chat-ticket for Sprint 777 sphere chat (story 6). Train live check: two members' outposts exchange a sphere chat message; a non-member gets the same 404 as an unknown id.

## Added to Sprint 779 (2026-12-03)

Release-train story for Sprint 777 (contact card + sphere chat). Hosted dev 6b4ea92 carries the
profile API, the niwota.info page and the chat ticket; public side is pinned at umbrella 4065710c0
(yoke b576479a, bashy bef9a273, outpost 4456ba1). Gate-host e2e passed 10/10 in 152 s.

Acceptance:
1. niwota.info DNS and the app domain/ingress are active; the session cookie domain is set.
2. The live checklist in the title passes (public card only, identical 404 for hidden and unknown
   ids, bashy profile/contacts with the paired host token, PUT needs profile:write).
3. Two members' outposts exchange a sphere chat message; a non-member gets the same 404 as an
   unknown id.
4. The owner's live check passes: Muse <-> dots through the contact card. Then Sprint 777 closes.
Owner: sprint manager with the owner, at the release train; no worker.
