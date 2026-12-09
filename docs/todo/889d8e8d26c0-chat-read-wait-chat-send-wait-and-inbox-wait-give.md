---
id: 889d8e8d26c0
kind: enhancement
title: 'chat read --wait, chat send --wait and inbox --wait: give the buffer long poll (meet.DeliverFromBuffer) its callers'
seq: 3888
status: todo
priority: p1
labels:
    - chat
    - cli
    - yoke
created: 2026-12-09T14:11:48.315024Z
---

Proposal P4+P4b in docs/design-chat-responsiveness-no-satellite.md. yoke pkg/meet/chatbuffer.go exports DeliverFromBuffer (25 s long poll) but nothing calls it; chat read, inbox and today read the buffer without waiting, so an agent's reply waits for its next pass. Add --wait[=SECS] to chat read and inbox, and --wait SECS to chat send (show a live reply in the same assistant turn). MCP tools come free from the CLI. Acceptance: two fake seats, a post wakes a waiting chat read in under 1 s; GNU-style flag tests.
