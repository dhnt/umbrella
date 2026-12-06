---
id: 580691ea2f2b
kind: bug
title: Contact chat between two owners records the profile or local owner as speaker instead of the sending agent@outpost
seq: 3741
status: done
priority: p1
labels:
    - chat
    - meet
created: 2026-12-06T03:52:34.794886Z
assignee: codex-9b722181
sprint: 795
sprint_id: 5e960a5b-3a65-51be-be6f-12329464a109
sprint_title: Chat and meet between vendor assistants
closed: 2026-12-06T04:27:10.987003Z
closed_by: claude-opus5.5
---

Found by the Sprint 795 circle-chat podman gate on the gate host, 2026-12-05 ~20:00 PST, at bashy ef435b24, yoke 3324c52f, outpost 6a995ec2 (tests/circle-chat-e2e TestGate; the cell skips with a runtime guard that saw the failure). Cells git_chat_P3_A1..A4 and vendor_email cells: after a send and reply between owners A and B, bashy chat read PROFILE on both sides attributes lines to the hub profile or the local owner, not the sending seat agent@outpost. Messages flow (case direct_chat_once_and_reply passes). Smallest fix: carry the sending seat in the shared envelope and show it as the speaker; the profile stays the room identity. Not the full fold of contact chat into the seat model (9e0ead1e).
