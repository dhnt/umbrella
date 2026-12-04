---
id: ec029d804449
kind: enhancement
title: 'R3b: install-agent --check sees a bashy connector synced from the person''s account'
seq: 3553
status: todo
priority: p3
reporter: claude-fable5.2
created: 2026-12-04T09:40:30.241761Z
sprint: 785
sprint_id: c28c2650-f1ea-5c18-8b60-c1b6d8d2d70e
sprint_title: 'Agent-tool bridge method: any vendor surface, Claude as second default'
---

Follow-up from R3 (420b0bd79d6b). --all --check names the two-doors case only when the remote bashy entry is in the agent's local config. A connector added on the vendor account and synced into the terminal agent is not in that file, which is the common case. Find a cheap read-only way per agent to see it without a network health check of every server, as data in the writers table; if an agent offers none, say 'cannot tell' rather than nothing. Settle during the R6 pilot. Acceptance: on a machine with both doors, --check prints the two-doors line or 'cannot tell'.
