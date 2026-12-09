---
id: ebf0766e16fd
kind: enhancement
title: Gateway serves chat from the delivery buffer when the outpost does not answer, instead of queuing it on the pull route
seq: 3891
status: blocked
priority: p1
labels:
    - chat
    - gateway
    - hosted
created: 2026-12-09T14:11:53.189622Z
---

Proposal R1 in docs/design-chat-responsiveness-no-satellite.md. Chat posts and reads need no host, but gateway calls relayed to a sleeping laptop fall back to the pull route (docs/vendor-chat-gateway-mvp.md) and wait for it. Serve chat_send/chat_read/room tools straight from the buffer under the account seat product@<profile-id>. Hosted half ships on the release train; public wire only.

2026-12-09 owner direction: keep the original design; chat/meet serve agent collaboration through outposts as the gateway to resources (GitHub, Drive, Gmail via bashy tools). On hold; not to be built unless the owner reopens it.
