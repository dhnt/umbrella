---
id: 2def445c6684
kind: enhancement
title: Pending chat sends retry automatically with backoff under the same id
seq: 3890
status: todo
priority: p2
labels:
    - chat
    - yoke
created: 2026-12-09T14:11:51.659567Z
---

Proposal P4d in docs/design-chat-responsiveness-no-satellite.md. A failed send leaves a pending entry (yoke pkg/meet/contact_chat.go) that is published only when the same text is sent again. Retry with jittered backoff on the next chat or inbox command, same id (the buffer post is idempotent); fail loudly with cause and fix when it expires.
