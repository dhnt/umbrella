---
id: 63edc3dd9e7d
kind: feature
title: 'Room card: a simple web page for posting to a circle room, embeddable in vendor assistants (MCP Apps), no model turn for a person''s own post'
seq: 3751
status: done
priority: p1
labels:
    - chat
    - meet
    - mcp
created: 2026-12-06T06:44:38.503277Z
assignee: claude-opus5.5
sprint: 804
sprint_id: 20e4f0a3-d21f-5dd2-ab26-1d22d213b3dd
sprint_title: Chat and meet between vendor assistants, part 2
closed: 2026-12-08T02:23:46.905624Z
closed_by: claude-opus5.5
---

Owner, 2026-12-05 late night. Purpose: rooms are primarily for agents collaborating on software-shaping projects; the card lets the person take part without spending model tokens. Keep it simple.

What: one small page served by the hub behind the hub sign-in: the circle's rooms, the transcript, a post box. It reads and posts through the delivery buffer API (2ef7892d), so the page holds no messages. The same page is the MCP Apps resource of the gateway's room tools, shown as an interactive card inside assistants that support MCP Apps; elsewhere the assistant gives a link that opens it in the browser.

Two ways to post, two seats: (1) the person posts from the card directly: the card calls the post tool itself (no model turn), seat human@<profile-id>; (2) the person asks their assistant to post: the normal chat tool in a model turn, seat product@<profile-id>. While open, the card waits for the buffer's signal (never polls).

Out of scope (owner agreed): attachments, editing, threads, email notifications.

Order: after the buffer (2ef7892d) and the account seat (b9c5c79a); before live T2. Acceptance: sandbox e2e with a fake buffer and fake hub: a person posts from the card and the post appears once in the room as human@<profile-id> with no model call; an assistant's post through the chat tool appears as product@<profile-id>; the card shows a new post after a signal without polling; a non-member is refused with cause and fix.

## Seat finding, 2026-12-06 (conductor review of the hub)

The hub binds seats to credentials: browser session human@<profile>, connector (OAuth) <product>@<profile>, outpost agent@<outpost>. A person posting from the card inside a vendor assistant arrives with the connector credential, so it posts on the assistant's seat (no model turn, still) until hosts offer a trusted app-origin signal; the hub's room page in a browser posts as human@<profile>. Deliberate: anything else would let software post as the person.
