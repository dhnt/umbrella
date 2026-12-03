---
id: a725e2f48016
kind: feature
title: 'S3: typed social MCP tools from the one tool table: full profile read, visibility, card, embed, agent routes, follow, unfollow, sync, chat'
seq: 3515
status: todo
priority: p1
labels:
    - social
    - parity
reporter: claude-fable5.2
created: 2026-12-03T20:49:14.395426Z
sprint: 782
sprint_id: 757454c9-e7d2-5d7c-8e41-6b6ad38a03a9
sprint_title: 'Social parity: the user''s agent does every niwota.info operation through the bashy CLI or MCP; niwota.info landing page'
---

Depends on S2. Today bashy MCP has three read-only social tools with their own glue. Behavior: add the social operations to the typed tool table in yoke pkg/atlas so each MCP tool is bound to exactly one CLI argv; register them on the outpost profile; writes are gated like contacts_reach; the owner's own profile read returns every card, not only the public one; the existing three tools move onto the table. Core change in yoke and bashy. Verification: the table test lists every tool against its argv; each tool returns what its verb returns; a write is gated before approval; no tool carries its own client code.

Plan: docs/sprint-782-master-execution-plan.md (gap table and rules). Rules: start on current heads; new code is Go, skills are Bash#, third-party packages only inside a Bash# fenced block; one implementation behind the verb and the tool; a token never appears in output, logs, records or a model's context, asserted by a test wherever a token is handled; work inside the run workspace; targeted unit tests only on this machine; no test host before the Sprint 779 freeze-end announcement; hosted work is filed in the hosted store against the public contract and no hosted internals go into public text.
