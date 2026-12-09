---
id: e8116b249e04
kind: bug
title: 'yoke: concurrent intake passes (inbox --json and chat read --json) can miss each other''s filed posts'
seq: 3878
status: todo
priority: p1
labels:
    - yoke
    - chat
    - meet
    - race
created: 2026-12-09T08:22:44.211833Z
---

2026-12-09, found in Sprint 816 review: two bashy processes running an intake pass over the hub chat buffer at once (today runs inbox and chat read in parallel) - the pass that acknowledges a post first files it, the other can read the transcript before it is filed, so a fresh chat message is missing from one view. today now orders its chat read after its inbox pass (bashy, merge of run #101); the source fix is an intake lock (or read-after-file) in yoke pkg/meet DeliverSharedStorage / deliverFromBuffer so any concurrent reader sees filed posts.
