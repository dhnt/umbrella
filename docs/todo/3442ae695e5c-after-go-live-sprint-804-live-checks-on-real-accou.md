---
id: 3442ae695e5c
kind: test
title: 'After go-live: Sprint 804 live checks on real accounts (T2 member with no outpost, T3 three vendors in one room, T4 off-host assistant as product@<profile-id>, card placeholder names); findings come back as defects'
seq: 3798
status: todo
priority: p2
labels:
    - release
created: 2026-12-08T06:13:43.665077Z
---

Owner 2026-12-07: acceptance is sandbox and fake-account end-to-end; real-account and human-in-the-loop tests run only after the changes go live, and what they find is filed as defects. Sprint 804 closed T2/T3/T4 (025c8408, 45d91dc8, b024b5cf) and the card-name story (56222179) on sandbox evidence. After the next hosted release train deploys (hub dev 0bc639e with placeholder card names, plus the Sprint 801 Google redirect allowlist), run once on the owner's partner circle (the owner's own second account is its only member; touch no other circle):
- T2: the member posts and reads from a vendor assistant on its account seat with no outpost. Pass: each message once in the room, one store file per message, no buffer leftovers.
- T3: assistants from three vendors take turns in one room. Pass: each post once, history in the circle store.
- T4: an assistant with no outpost (hub connector) joins as product@<profile-id>, posts and reads once.
- Cards: an existing nameless card shows a member-xxxxxx name, and a rename sticks.
Keep metered use minimal.
