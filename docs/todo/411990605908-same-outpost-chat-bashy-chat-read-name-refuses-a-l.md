---
id: "411990605908"
kind: bug
title: 'Same-outpost chat: bashy chat read NAME refuses a local seat that bashy chat send NAME delivered to'
seq: 3740
status: done
priority: p1
labels:
    - chat
    - meet
created: 2026-12-06T03:52:34.331283Z
assignee: muse-wonder
sprint: 795
sprint_id: 5e960a5b-3a65-51be-be6f-12329464a109
sprint_title: Chat and meet between vendor assistants
closed: 2026-12-06T04:13:04.46097Z
closed_by: claude-opus5.5
---

Found by the Sprint 795 circle-chat podman gate on the gate host, 2026-12-05 ~20:00 PST, at bashy ef435b24, yoke 3324c52f, outpost 6a995ec2 (tests/circle-chat-e2e TestGate; the cell skips with a runtime guard that saw the failure). Cells git_chat_P1_A1/A2/A4: bashy chat send claude TEXT on one outpost delivers through local mail (mb), but bashy chat read claude refuses the local seat, so the reader cannot read the conversation with chat read. Expected: chat read of a local seat shows the local mail thread between the two seats (same outpost chat has long worked through mb/inbox; chat read should present it).
