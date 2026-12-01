---
id: f2752b9549c1
kind: task
title: 'V17b: share-docs delivery routes as route rods (follow-up to V17 62ab2573, which ships only the Drive ''store'' route). Add the registered route commands share-docs calls (contract share-route-NAME in its guide), each a thin composition of existing verbs, in the ladder order of the thin-hub rule: satellite first (outpost apps add + outpost apps share to the one member, time-boxed, revoke on expiry), then lan (host serves one file to a same-LAN peer found by mDNS, time-boxed), sphere (peer-to-peer), relay last (size-capped, never stored). Notification through a room post once V6 lands (SHARE_DOCS_NOTIFY). Tests with fakes per route plus the cross-vendor e2e extended to a non-Drive source.'
seq: 3429
status: todo
priority: p1
labels:
    - share
    - composability
created: 2026-12-01T19:19:03.949105Z
sprint: 767
sprint_id: 4c0e3cf7-4b86-59d3-ae49-0c077e352ddf
sprint_title: 'One world: a mesh of vendor agent UIs on cloudbox/bashy for chat, collaboration and group shaping'
---

## MVP (conductor, owner 2026-12-01: KISS)

Only the `satellite` route: a registered command `share-route-satellite` that publishes one approved file
to one member through the owner's satellite (outpost apps add/share, time-boxed, revoked on expiry), using
the contract in examples/share-docs (branch s767-v17-share-docs). Tests with fakes. bashy main frozen until
rc.42: work on a branch off s767-v17-share-docs.
