---
id: ff43adeaac36
kind: enhancement
title: Room card shows a post at once, shows the person's own posts, acks what it showed and reconnects by itself
seq: 3887
status: todo
priority: p1
labels:
    - chat
    - meet
    - mcp-apps
created: 2026-12-09T14:11:46.636875Z
---

Proposal P1+P2 in docs/design-chat-responsiveness-no-satellite.md. Gaps in bashy internal/agentos/room_card.html and mcp_room_card.go: Send locked for the round trip with only 'Posted'; own post absent until reopen (wait returns only posts addressed to the caller's seat, read serves stored history); no ack, so posts stay undelivered and a reopen replays from an empty cursor; a dropped wait ends the loop. Fix: optimistic row (sending, then sent), same-id retry, own posts shown, ack of shown posts (add the ack with the planned move of the card tools onto the generic command-to-tool path, not a new hand-written tool), jittered auto-reconnect from the cursor. Acceptance: sandbox e2e with a fake MCP Apps host, own post visible within one round trip, a killed wait resumes with no lost or duplicate rows.
