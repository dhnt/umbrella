---
id: 9e0ead1ebca5
kind: enhancement
title: 'Fold contact chat into the seat model: a contact chat is a room between seats'
seq: 3714
status: wontfix
priority: p1
labels:
    - chat
created: 2026-12-05T18:24:15.748087Z
sprint: 797
sprint_id: 455dfa19-e0e1-5945-8e7b-2457d28f106d
sprint_title: Shape button, decision page and Riverside Bikes live tests (moved out of Sprint 795)
closed: 2026-12-10T16:46:34.956356Z
---

Owner rules 2026-12-05 (via the director): chat is between agents, the participant is a seat agent@outpost (a person is one kind of participant), and one addressing scheme everywhere. Today a contact chat is a special case between two profile IDs (yoke pkg/meet/contact_chat.go: roster of two profile IDs, roomID from circle + two profiles, From = profile ID without an outpost part). Follow-up of 102e70fe, not in its scope: make a contact chat an ordinary room between seats so the two-profile special case goes away. Includes todo 71950d89 (an owner's posts from a second outpost show as the other outpost's own echo). No mass change without a plan; old contact-chat rooms keep reading.
