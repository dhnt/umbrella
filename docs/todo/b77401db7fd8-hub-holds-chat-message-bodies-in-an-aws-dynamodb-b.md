---
id: b77401db7fd8
kind: bug
title: Hub holds chat message bodies in an AWS DynamoDB buffer (up to 7 days), contrary to the owner's 12-04 rule that the hub never holds a message body
seq: 4084
status: todo
priority: p1
labels:
    - privacy
    - chat
created: 2026-12-11T08:15:51.670527Z
sprint: 839
sprint_id: 9d741984-c54d-57c4-a4ba-d666dd7e18e6
sprint_title: 'Agent store distribution across all vendors: Anthropic, OpenAI, Google, Meta, OpenCode, ZCode and the MCP Registry (public beta tracking)'
---

Found 2026-12-11 by the privacy-notice data inventory (Sprint 839): cloudbox hub/internal/chatbuffer (README, store.go:19-21) keeps message bodies up to 8 KiB in AWS DynamoDB for up to 7 days, deleted on acknowledgement; permanent history goes to the party's own GitHub repo (chatforward). Owner decision 2026-12-04 (Sprint 789 review): hub storage for conversations is the parties' own (GitHub repo or Drive) and the hub never holds a message body; a redacted in-transit copy with retention was explicitly rejected. Needs an owner decision: keep the buffer (and disclose it in the privacy notice, as drafted) or remove it. Also confirm whether the buffer is enabled in production.
