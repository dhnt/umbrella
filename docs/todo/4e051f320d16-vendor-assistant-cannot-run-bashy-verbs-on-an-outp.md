---
id: 4e051f320d16
kind: bug
title: 'Vendor assistant cannot run bashy verbs on an outpost: the outpost MCP run_tool refuses sprint (and every bashy verb) on the sync route'
seq: 3899
status: done
priority: p0
labels:
    - mcp
    - gateway
    - outpost
created: 2026-12-09T17:56:47.193247Z
assignee: claude-opus5.5-s822
sprint: 822
sprint_id: c9b5c298-aab3-5908-9b31-96f5dabe548f
sprint_title: Vendor assistants reach outpost tools (TaaS) and today push
closed: 2026-12-09T19:32:56.113576Z
closed_by: claude-opus5.5-s822
---

Found 2026-12-09 from dots through the dhnt connector, dev box on bashy main cd12913, outpost reached through its satellite (sync route). Outpost MCP audit:
- run_tool sprint (effects read, allowed) -> exit 2: `"sprint" is not a supported command ... '--list' prints what this build ships`
- run_tool --list -> denied, unknown command (the assistant followed the hint)
- list_tools, then run_tool sprint again -> exit 2

Root cause (product defect, bashy): the outpost MCP server's run_tool (internal/agentos/mcp_gateway_commands.go, Sprint 781 d56fb9b3) dispatches only the pure-Go userland registry and registered commands. bashy's own verbs (sprint, todo, inbox, kb, ...) are in neither, so every one exits 2 on the sync route. The pull route runs the same argv as a bashy verb, and atlas already narrows `sprint show|board` and `todo list|show` to read for gateway calls, so the two routes disagree. `today` hit the same wall (exit 127 in the audit until e64a7c09 registered it as a command); that fix was specific to today.

Second defect: the refusal names `--list`, a flag no MCP caller can run. Over MCP it must name the next tool call (list_tools) per errors-say-how-to-fix.

Proposed fix (bashy only, small, needs owner go because it widens what a hub call can run on an outpost): run_tool runs an atlas front-door verb the same way the pull route does (`bashy VERB ARGS` under the existing effect policy, so writes still gate), list_tools lists those verbs, and the MCP refusal points at list_tools. Test: a gateway-mode MCP test that run_tool sprint board answers 0 and a write subcommand gates.

Fixed 2026-12-09 (owner go): bashy d5147508 (run_tool runs atlas verbs as `bashy VERB ARGS` after the effect policy; list_tools lists them; unknown names point at list_tools) and yoke 596febf2 (policy refusal names list_tools); umbrella pins 335dfa8a4. Tests: TestGatewayRunToolRunsBashyVerb, TestGatewayRunToolPrivilegedVerbStillGates, TestGatewayRunToolUnknownNamesListTools; standalone and Windows builds. Installed on the dev box (bashy-dev d514750, bashy-mcp restarted). Open: the live check from dots and Duet.

Live 2026-12-09 19:05-19:06 UTC: the owner tested from dots and Duet; outpost audit shows run_tool sprint (effects read) exit 0 twice. Same session also showed run_tool bashy (command in args) and run_tool board exit 127; bashy 031f8eac makes a leading bashy run the named command and re-checks its gated effects (destroy/spend/cred/priv refused with the direct call). Acceptance g1 met for read verbs.
