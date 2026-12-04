---
id: 98fefbcfba07
kind: test
title: 'R2: Test the pairing journey before any connector step'
seq: 3545
status: done
priority: p0
reporter: claude-fable5.2
created: 2026-12-04T08:33:07.914494Z
assignee: muse-wonder
sprint: 785
sprint_id: c28c2650-f1ea-5c18-8b60-c1b6d8d2d70e
sprint_title: 'Agent-tool bridge method: any vendor surface, Claude as second default'
closed: 2026-12-04T09:11:09.347867Z
closed_by: claude-fable5.2
---

Plan: docs/sprint-785-master-execution-plan.md. Repository: bashy only; the hosted service is out of scope (public wire contract only). Assumption under test: the person has paired an outpost with cloudbox before adding the connector.

First read what exists: the first-contact guide examples/vendor-gateway/plugin/skills/bashy-apps/SKILL.md, the gateway tools in internal/agentos/mcp_gateway*.go (next_steps, hosts, apps_host_list), their tests, and Sprint 783 branch origin/s783/o2-genie (the Genie fixture suite). Coordinate, do not duplicate: if that branch already covers a case below, cite it and skip it.

Do:
1. Tests with a fake gateway and no network for three account states: a paired online host (hosts lists it and next_steps leads to apps), no paired host (the answer names exactly one next step: install bashy and pair, with the command, and no tool pretends to work), and a paired host that is offline (the answer says so and names how to bring it back; nothing is queued silently).
2. If the current answers for the last two states are missing or vague, fix them in the smallest place: the guide text or the tool's result text. Report any gap that needs a hosted change instead of working around it.
3. A kb page 'pair first, then connect your assistant' covering install, pair, connect and the three states; it passes the kb lint.

Acceptance: the three-state test passes with GOWORK=off go test on the touched packages; kb lint passes; a short note lists what Sprint 783 O2 already covered.
