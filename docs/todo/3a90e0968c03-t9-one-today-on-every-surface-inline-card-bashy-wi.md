---
id: 3a90e0968c03
kind: feature
title: 'T9 one today on every surface: inline card, bashy window and form, terminal render; kb page and Bash# skill-script'
seq: 3844
status: todo
priority: p0
created: 2026-12-08T14:51:33.692874Z
sprint: 814
sprint_id: 4cd813d7-aec9-5347-9241-20ab6163f353
sprint_title: 'today: the agentic-era starter apps (today, chat, shopping, tasks), shapeable by a person and a team'
---

See docs/sprint-814-master-execution-plan.md, Rescope and Surfaces. The same today (contract dhnt.today/v1) on every surface, with differences only where a surface lacks support. Surface chosen from the vendor catalog's cards field (internal/agentos/connect_recipes.yaml) by the MCP client name: ui://bashy/today MCP App card (pattern: mcp_room_card.go ui://bashy/room-card) where cards are supported; otherwise the full view in a bashy window on the person's machine with answers by bashy form; terminal text render (bashy today without --json) for TUIs. Generic for any shaped app with a full view, not only today. Ships: a kb page in bashy defaults (show an app to your person on any surface) and a Bash# skill-script agents run to choose and open the right surface. Tests: fake clients chatgpt, claude (cards), dots, duet (no cards), terminal; identical sections and items on each.
