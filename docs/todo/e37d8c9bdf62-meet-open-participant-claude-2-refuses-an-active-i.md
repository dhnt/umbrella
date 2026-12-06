---
id: e37d8c9bdf62
kind: bug
title: meet open --participant claude+2 refuses an active instance label as an unregistered agent
seq: 3742
status: done
priority: p1
labels:
    - chat
    - meet
created: 2026-12-06T03:52:35.253015Z
assignee: agy-gemini4-hydrogen
sprint: 795
sprint_id: 5e960a5b-3a65-51be-be6f-12329464a109
sprint_title: Chat and meet between vendor assistants
closed: 2026-12-06T04:13:06.88452Z
closed_by: claude-opus5.5
---

Found by the Sprint 795 circle-chat podman gate on the gate host, 2026-12-05 ~20:00 PST, at bashy ef435b24, yoke 3324c52f, outpost 6a995ec2 (tests/circle-chat-e2e TestGate; the cell skips with a runtime guard that saw the failure). Cells git_meet_P1_A4, git_meet_P2_A4, git_meet_P3_A4 (two instances of one assistant on one outpost): meet open --participant claude --participant claude+2 refuses claude+2 as unregistered, or collapses the two seats and reports duplicate seating. Director's earlier ruling (6344b942 cause 4): a seat is the agent instance (main-line labels claude, claude+2), the binding is an attribute; seated twice only for the very same instance.
