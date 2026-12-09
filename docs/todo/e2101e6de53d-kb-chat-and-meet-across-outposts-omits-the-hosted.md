---
id: e2101e6de53d
kind: doc
title: 'kb chat-and-meet-across-outposts omits the hosted chat buffer: says delivery waits for the next inbox pass via Git'
seq: 3867
status: todo
priority: p2
labels:
    - kb
    - chat
    - meet
created: 2026-12-09T04:17:05.103232Z
---

2026-12-08: the page says sends push to the circle Git repo and the recipient sees it on the next bashy inbox pass. The code (yoke pkg/meet/chatbuffer.go; hub side per the public wire contract docs/chat-delivery-buffer-wire.md) posts to the hub buffer first when a hub credential exists (managed key-value table with expiry, 8 KiB/post, 120/min/circle, deleted on last ack, 7-day expiry) and receivers long-poll /wait (25s, no timer), so delivery is immediate; the forwarder archives into the circle repo; Git-direct is the fallback without a hub credential. An agent reading the page concluded live chat needs polling. Fix the page (and its MCP equivalents section).

2026-12-09 correction (docs/design-chat-responsiveness-no-satellite.md): only the room card long-polls /wait; CLI and outpost intake (chat read, inbox, today) read the buffer without waiting on each pass, because meet.DeliverFromBuffer has no callers. When fixing the page, say delivery to the hub is immediate and an agent sees it on its next read, and point to the room card for live talk.
