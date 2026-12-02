---
id: 3fc5f21fac12
kind: test
title: 'Live vendor-chat acceptance: Claude, ChatGPT Work and Gemini sign in to the production gateway and drive hosts, run, delegate and approve'
seq: 377
status: done
priority: p1
labels:
    - vendor-gateway
created: 2026-11-16T04:31:50.242295Z
assignee: qiangli
sprint: 767
sprint_id: 4c0e3cf7-4b86-59d3-ae49-0c077e352ddf
sprint_title: 'Vendor agent UIs to shapeware: typed shape tools, MCP Apps preview, CIMD, skill package, live vendor acceptance'
closed: 2026-12-02T22:09:22.690425Z
closed_by: claude-opus5.5
---

Carry-over from Sprint 646 E1 (a0a72ad338de). The automated half is done: the gateway-mvp fleet scenario passed (162 checks) and production v0.18.74 answers discovery and the /mcp 401 challenge. This half needs the operator's own vendor accounts.

Steps, following docs/client-setup-claude.md, docs/client-setup-chatgpt-work.md and docs/client-setup-gemini.md:
1. Add https://ai.dhnt.io/mcp as a custom connector or app in each client.
2. Complete the OAuth consent.
3. Call hosts, run (a read verb), delegate (one worker with a valid subscription) and approve (a gated verb); resume the task from a second client.
4. Record the open live checks listed in the guides: the ChatGPT callback, Gemini DCR acceptance, and mobile reuse.

Record evidence (no tokens) and any gaps as follow-up stories.

V1 of Sprint 767 (2026-11-30). This live run is the baseline for the vendor-to-shapeware sprint and runs before V2-V5 change anything. Added check: whether an always-on vendor agent session (OpenAI dots, Claude Duet, Gemini Spark) sees and can call the connector its host account configured. Record per vendor: connector added, consent done, which tools are visible, a read call, a gated call. Any failure becomes a story with its root cause recorded. Spec: docs/sprint-767-master-execution-plan.md.

Owner ruling 2026-11-30: the owner runs V1 from their own accounts. Add one mesh check: two vendor UIs signed in as two circle members both see the same room and app (V6/V7 once delivered; before that, record what each sees through run).

Owner 2026-11-30: run V1 EARLY, with all four always-on agents too (dots, Duet, Muse, Spark), each connected as a custom connector to https://ai.dhnt.io/mcp (Muse and Gemini/Spark accept custom connectors by URL; no listing needed). Vendor access is the main risk for the final test V12 (ed458cabd7f8). Record per agent: connector added or blocked, consent, tools visible, a read call, and which ladder steps render (inline, fullscreen, embedded, open-link).

## Owner ruling 2026-12-02: automated acceptance; the live run is post-go-live

Accepted by the automated gateway fleet scenario with fake vendor clients (OAuth for three distinct clients, DCR and
CIMD paths, hosts/run/delegate/approve, install-route OAuth checks: 482/482 on 2026-12-02, rerun in the Sprint 767
consolidated verification). The live sign-in from each real vendor app (callback URLs, DCR acceptance, mobile reuse,
always-on agents) is an optional post-go-live check recorded as vendor gaps; it does not gate the sprint.
