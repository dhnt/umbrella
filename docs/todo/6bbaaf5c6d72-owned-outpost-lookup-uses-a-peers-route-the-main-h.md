---
id: 6bbaaf5c6d72
kind: bug
title: owned-outpost lookup uses a peers route the main hub does not serve
seq: 3782
status: todo
priority: p1
labels:
    - chat
created: 2026-12-06T21:14:40.094772Z
---

Found in Sprint 795. fleet.OwnedOutpost reads GET /api/v1/peers, which the main hub does not serve (404); chat recipient resolution reports 'owned peer lookup failed'. Contact chats no longer depend on it for a peer's post, but a post claiming to come from another of this account's outposts still does. Use a route the main hub serves, or serve this one.
