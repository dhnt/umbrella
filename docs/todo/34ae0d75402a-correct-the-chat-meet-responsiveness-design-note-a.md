---
id: 34ae0d75402a
kind: doc
title: Correct the chat/meet responsiveness design note and todo 889d8e8d26c0 to the real pickup path (gateway sync/pull; one-minute today push intake)
seq: 3900
status: done
priority: p2
labels:
    - chat
    - docs
created: 2026-12-09T18:14:04.165361Z
assignee: claude-opus5.5-s822
sprint: 822
sprint_id: c9b5c298-aab3-5908-9b31-96f5dabe548f
sprint_title: Vendor assistants reach outpost tools (TaaS) and today push
closed: 2026-12-09T19:28:05.178662Z
closed_by: claude-opus5.5-s822
---

The 2026-12-09 survey (docs/design-chat-responsiveness-no-satellite.md) and todo 889d8e8d26c0 rest on two wrong premises, found the same day:
- `meet.DeliverFromBuffer` does have callers: every intake pass (inbox, chat read) runs it, one seat at a time.
- `inbox --wait` and `--watch` already exist.
- inbox/mb is for agents on the same outpost. Cross-outpost and cross-owner work reaches an outpost through the gateway task route: sync through the satellite tunnel to the outpost MCP, or pull through `weave conduct` (disabled by default). Chat posts are taken in by the one-minute `today push` job (Sprint 816 e78a4e636b18), whose today render runs the inbox and chat read intake.

Correct the design note (what exists, where the time goes, proposals) and 889d8e8d26c0 to that path; keep the owner direction section. Docs only.
