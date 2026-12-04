---
id: a270b978b37b
kind: feature
title: 'R3: bashy prune overview, MCP and runbook'
seq: 3617
status: todo
priority: p2
created: 2026-12-04T22:54:57.039714Z
sprint: 793
sprint_id: 7dd26da5-18d7-58ca-b5fe-bcdf301c763e
sprint_title: 'Message retention: keep forever, prune by date and fields'
---

Mount bare bashy prune (rods.NewOverviewCommand; today 'command not found') with the message nouns registered, so it lists every noun with count, size and the command that frees it; exposed as an MCP tool from the cobra schema; a kb runbook 'free disk by pruning messages' (Bash# skill-script per the languages rule). Acceptance: bashy prune --json lists mb, room, meet, chat with counts and sizes on fixtures; the MCP tool list includes it; the runbook's commands run as written. See docs/design-message-retention-prune.md.
