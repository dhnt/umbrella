---
id: a80b0638abe1
kind: bug
title: 'Cross-outpost seat resolution: chat send/read name@outpost and meet open --shared name@host refuse an owned or paired outpost''s seat'
seq: 3739
status: done
priority: p0
labels:
    - chat
    - meet
created: 2026-12-06T03:52:33.86843Z
assignee: codex-85af6304
sprint: 795
sprint_id: 5e960a5b-3a65-51be-be6f-12329464a109
sprint_title: Chat and meet between vendor assistants
closed: 2026-12-06T04:13:15.398706Z
closed_by: claude-opus5.5
---

Found by the Sprint 795 circle-chat podman gate on the gate host, 2026-12-05 ~20:00 PST, at bashy ef435b24, yoke 3324c52f, outpost 6a995ec2 (tests/circle-chat-e2e TestGate; the cell skips with a runtime guard that saw the failure). Cells git_chat_P2_A1..A4 (two outposts of one owner, chat): bashy chat send codex@circle-c TEXT cannot resolve the owned outpost; git_chat_P2_A1_mcp_stdio: MCP chat_read for codex@circle-c answers 'remote: no participant answers to that name on the session or owned outposts'. Case two_host_relay: after mb send name@host relayed fine, bashy meet open --board --shared --participant claude --participant codex@circle-c refused 'codex@circle-c is not a registered agent', although --shared help says invite them as <name>@<host>. Meet cells P2 pass (store rooms resolve). Likely the same seam: a resolver hook unset in the standalone chat/meet adapter (compare todo 48526f24, fixed for mb/meet send via bashy yoke/internal/commswire) or the owned-outpost lookup in the sandbox. Root cause first.
