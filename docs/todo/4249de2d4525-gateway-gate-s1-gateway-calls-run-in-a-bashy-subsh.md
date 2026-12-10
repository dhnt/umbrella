---
id: 4249de2d4525
kind: feature
title: 'Gateway gate S1: gateway calls run in a bashy subshell under a group cap, with no PATH'
seq: 3903
status: done
priority: p0
labels:
    - security
    - gateway
    - mcp
created: 2026-12-09T19:31:05.600842Z
assignee: claude-opus5.5-s822
sprint: 822
sprint_id: c9b5c298-aab3-5908-9b31-96f5dabe548f
sprint_title: Vendor assistants reach outpost tools (TaaS) and today push
closed: 2026-12-10T03:04:23.290776Z
closed_by: claude-opus5.5-s822
---

S1 of 87d3f426: gateway calls run in a bashy subshell under a group cap, with no PATH.

Today internal/agentos/mcp_gateway_commands.go run_tool calls multicall.Dispatch directly for userland and mcpExecVerb (a child bashy VERB) for verbs, so the shell's ExecHandler ring (yoke/pkg/dag CapExecHandler with advice.CapFrom) never sees a gateway call.

Build:
1. A group table as data: YAML in bashy defaults (the same place other defaults ship), shapeable, default derived from atlas effects: allow = pure/read (and read-only subcommands via atlas readOnlySubcommands); audit = bashy records (todo sprint kb issue claim team people person handoff steward lexicon capability leaderboard resume director mb inbox bus messages notify); approve = file changes (write, including cp mv tee sed patch tar), outbound/spend/remote (net with write/send, spend, remote), running code or services (exec, persist); never = destroy (rm shred dd truncate unlink kill), priv (chmod chown chgrp chcon install mknod newgrp renice), cred (env printenv secret secrets login tessaro account ask). Per-name overrides in the file win over effect defaults.
2. In gateway (outpost) mode only, run_tool executes the call as an argv (never shell text) inside an in-process bashy runner with CapExecHandler outermost and a gateway cap in context, so every leaf command the shell dispatches (pipelines, subshells, functions) is checked. never: refused with exit 126 and "run it at the machine"; approve: answered gated, exactly as the existing approval path does for destroy/spend/cred/priv today (the pull route raises the approval); allow and audit: run (audit records the call).
3. No PATH under the gateway cap: only bashy's userland, bashy verbs and registered commands with declared effects resolve; any other program is refused with exit 127 naming list_tools.
Acceptance tests (mcp_gateway_test.go style, outpost gateway server): run_tool rm X refused (126, file still there); run_tool bashy rm X refused; run_tool sprint board runs; run_tool todo add runs; run_tool cp A B gated; an unregistered program on PATH refused; run_tool registered command still runs; local stdio MCP run_tool rm unchanged.
Parent story 87d3f426 (read it: owner decisions 2026-12-09) and docs/gating-model.md, docs/design-agent-identity-chain-taas.md section 5. Constraints: change bashy only (yoke only if unavoidable, say so first); never change the sh, coreutils or bashsharp pins; the person's own terminal and local MCP stdio behave exactly as before (gateway mode = `bashy mcp serve --outpost` only); every refusal names the cause and the fix (a tool call or command the agent can run); targeted go tests only (go test -run ... ./internal/agentos), no full suites, no containers or podman on this machine; do not merge or push to main (the conductor merges after the rc.49 tag).
