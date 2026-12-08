---
id: 5e2b60e90d5b
kind: feature
title: 'T10 Tailor dhnt to the vendor agentic tool: same facts, the tool''s own section first'
seq: 3845
status: wontfix
priority: p1
labels:
    - surface
    - vendor-assistants
created: 2026-12-08T16:58:12.148332Z
sprint: 815
sprint_id: 6184884d-a548-5c8f-9c46-6adae9b18e17
sprint_title: 'today, wave 2: chat by intent, shopping, tasks on today'
closed: 2026-12-08T17:58:40.76168Z
---

Owner, 2026-12-08: dhnt/bashy is for agents, so personalization is by the type of agent, the vendor agentic tool and its surface (desktop, browser, mobile, CLI/TUI), the way a website gives a phone a mobile page. Design (to review with the owner before starting):

Signals, strongest first; identify the tool, never the person:
1. MCP initialize: the client's declared capabilities. An MCP Apps client advertises the UI extension; that answers "can show the inline view" directly, ahead of the catalog guess today_surface makes now.
2. MCP initialize clientInfo name/version, and the OAuth client name at the dhnt gateway (catalog launch.clients), matched to a connect_recipes.yaml entry and surface.
3. HTTP User-Agent and Accept on dhnt.io and niwota.info (e.g. Claude Code's Claude-User UA, ChatGPT and Codex fetchers), matched to the same catalog.

What changes:
- MCP (bashy local server and the dhnt gateway): today, next_steps and kb_show of use-dhnt-from-your-vendor-assistant return the matched tool's section first; today picks inline or text from capability, then catalog.
- Sites: the agent block (index.md, agents.txt, skill.md) opens with "You appear to be <tool> on <surface>: your section", with a link to the full page; Vary: User-Agent.

Rules: tailoring only, never gating (same facts for everyone; unknown or wrong guess gets the full page, which stays one source: the catalog plus the kb page). No per-person data. Acceptance: fake clients per vendor (MCP clientInfo + capabilities, HTTP UA) each get their section first; an unknown client gets the full page unchanged.

Context: Sprint 814 shipped the full page (bashy f99f43bb, e2904387) and the site pointers (cloudbox 98174766); this story only reorders what is already there.

MCP root cause (dev box, native Go, in-memory MCP sessions at Bashy 748e8bed): TestTodaySurfaceCatalog passes. The new TestTodayCardFixtureOrder capability cases report inline for ChatGPT with empty capabilities and text for Duet and an unknown client with the UI extension. Every case lacks client metadata. The source history narrows this feature gap to fc9a985d, which introduced Today with a handler that read only InitializeParams.ClientInfo and returned the render mode alone. That selection survived the surface changes through 748e8bed. Fix the handler to read the SDK's initialize capabilities before selecting the mode and retain the catalog match as result metadata.


Closed as superseded 2026-12-08 (manager): owner rule "the bashy CLI is the base requirement and MCP comes free with it; MCP should not be implemented separately". The MCP tailoring built here (bashy 483c5384, 4c523635) lived in hand-written today MCP tools, which the T9 rework removes: the today view now rides the generic command tool (yoke 7a23fddc/0b4b2749), and the host decides whether it renders the view. Per-tool guidance stays in the kb page use-dhnt-from-your-vendor-assistant. Website User-Agent tailoring moves to Sprint 816 (todo filed).
