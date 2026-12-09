---
id: 1d459ea486da
kind: question
title: 'Owner question: delivered and seen receipts and room presence for chat'
seq: 3893
status: todo
priority: p2
labels:
    - chat
    - hosted
    - owner
created: 2026-12-09T14:11:56.359518Z
---

Proposals P3 and H2 in docs/design-chat-responsiveness-no-satellite.md. Acks exist per recipient on the wire but no reader sees them. Options: ack summary on read (delivered/seen), and an optional 'active in room' heartbeat. Both add hub state; owner decides before any build.
