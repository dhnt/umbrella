---
id: 2c1723214bc1
kind: feature
title: 'R1: Record what each agentic-tool surface can do, as catalog data'
seq: 3544
status: done
priority: p1
reporter: claude-fable5.2
created: 2026-12-04T08:33:06.435025Z
assignee: codex-9b722181
sprint: 785
sprint_id: c28c2650-f1ea-5c18-8b60-c1b6d8d2d70e
sprint_title: 'Agent-tool bridge method: any vendor surface, Claude as second default'
closed: 2026-12-04T09:16:01.295623Z
closed_by: claude-fable5.2
---

Plan: docs/sprint-785-master-execution-plan.md (read 'Which tools are supported' and 'Findings'). Repository: bashy. Extend the existing vendor catalog internal/agentos/connect_recipes.yaml and its loader and tests (connect_gateway.go, connect_gateway_test.go); do not add a second catalog.

Do:
1. Add a per-vendor 'surfaces' list. Each surface: id (terminal, desktop-chat, desktop-agent, web, mobile), door (local, remote or both), elicitation (form, form+url, none, unverified), cards (yes, no, unverified), push (yes, preview, no), install (how bashy is added), verified ('docs DATE' or 'live DATE') and sources (URLs). Fill it for the Anthropic and OpenAI entries from the plan's findings and the vendor's own documentation; write 'unverified' where no source says, never a guess.
2. Add a per-vendor 'not_targeted' list: tool, reason (third-party host, superseded, deprecated, closed, preview), verified date. Fill it from the plan.
3. Schema test: every surface and not_targeted row has all fields, a source and a date; unknown values are refused.
4. 'bashy connect --gateway --list' (or the nearest existing list view; add the flag if none exists) prints vendors with their surfaces; --json too.
5. Fix two stale statements: umbrella docs/client-setup-claude.md says cards render on mobile (unverified); the catalog's desktop note says desktop extensions work in the terminal agent (they do not).

Constraints: no Go branches on a vendor name; data only. Acceptance: schema test passes; GOWORK=off go test ./internal/agentos/ -run 'Connect|Recipe|Catalog' passes; the list view shows the profiles.
