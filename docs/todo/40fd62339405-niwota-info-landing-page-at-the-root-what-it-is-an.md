---
id: 40fd62339405
kind: feature
title: 'niwota.info landing page at the root: what it is and how to make your card (root answers 200; unknown and hidden ids stay identical 404s)'
seq: 3510
status: todo
priority: p2
labels:
    - hosted
created: 2026-12-03T20:31:28.270713Z
sprint: 781
sprint_id: 0d44959a-b00b-521b-bcd3-fec3ea8ffe1e
sprint_title: 'App bridge: bashy as the one connector a vendor assistant needs (find, add and use everyday apps from the chat)'
---

Owner 2026-12-03: niwota.info needs a landing page at its root. Since hosted v0.18.88 (release train 2, Sprint 779) the profile origin is live: TLS is valid, and niwota.info/<id> shows only the card a profile owner set public. But the root `/` falls through to the same 404 "Profile not found" page as an unknown id. The Sprint 777 plan scoped niwota.info as the profile origin only (no landing page; posts/feed/follow/directory were dropped in the 12-02 rescope).

Scope (small):
- `GET https://niwota.info/` answers 200 with a static page: what niwota.info is (your contact card for the agentic era, one page per person, showing only what you make public), how to make your card (sign in, set visibility and a card; `bashy profile set` for agents), and the Sign in link.
- It's served by the existing hosted profile origin; no new store or data.
- It must not change the unknown-id and hidden-id 404 parity: those stay identical 404s.
- No brand names of other products in public text; follow the site's existing tone.
- A Markdown twin (Accept: text/markdown) like the other public pages, if the origin supports it.

Accept: handler-level tests (root 200 with the page; unknown and hidden ids are still identical 404s; HEAD works); one gate-host run of the profile origin tests; it ships with the next hosted release train (live check on the train, not in the sprint).
