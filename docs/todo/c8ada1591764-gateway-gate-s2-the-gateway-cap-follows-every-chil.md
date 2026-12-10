---
id: c8ada1591764
kind: feature
title: 'Gateway gate S2: the gateway cap follows every child process (environment-carried, checked at each bashy start, narrow only)'
seq: 3904
status: done
priority: p0
labels:
    - security
    - gateway
    - mcp
created: 2026-12-09T19:31:06.184492Z
assignee: claude-opus5.5-s822
sprint: 822
sprint_id: c9b5c298-aab3-5908-9b31-96f5dabe548f
sprint_title: Vendor assistants reach outpost tools (TaaS) and today push
closed: 2026-12-10T03:04:25.816799Z
closed_by: claude-opus5.5-s822
---

S2 of 87d3f426: the gateway cap follows every child process.

The cap is held in the process context only (advice.CapFrom), and coreutils starts child processes with exec (tool/exec.go StartCommand, used by xargs, find -exec, timeout, nice, env, make ...), so a child runs uncapped. Precedent for an environment-carried guard checked at process start: cmd/bashy/app_boundary.go (BASHY_APP_BOUNDARY, yoke/pkg/boundary.FromEnv).

Build:
1. When a gateway cap is in context, the shell exports it to every child environment (one variable, e.g. BASHY_GATEWAY_CAP, plus the caller reference); children inherit it because commands already pass their environment on.
2. Every bashy entry point (cmd/bashy main for bashy, bashy VERB, bashy -c, and every userland name the multicall image answers to) reads it at start, installs it in context, and checks its own command's effects before running; a set but malformed value refuses to run (126), never runs unconfined.
3. Narrow only: a child's cap is the intersection of what it inherited and anything it is given; it can never widen. Inside a capped shell the variable is read-only and cannot be unset or exported differently.
4. Use the same group table as S1 (it lands in parallel; agree the type in one small shared file, or read the YAML through one function both use).
Acceptance tests: with the cap set (deny destroy), each of these is refused and the file survives: xargs rm, find . -delete, timeout 5 rm, sh -c 'rm X', bashy -c 'rm X', env rm X (env itself is never-group), nice rm X; unset/export of the variable inside a capped shell is refused; a child started with a wider value in its environment still runs under the parent's cap (test via a capped shell launching bashy with a crafted env); with no cap set nothing changes (existing tests pass).
Parent story 87d3f426 (read it: owner decisions 2026-12-09) and docs/gating-model.md, docs/design-agent-identity-chain-taas.md section 5. Constraints: change bashy only (yoke only if unavoidable, say so first); never change the sh, coreutils or bashsharp pins; the person's own terminal and local MCP stdio behave exactly as before (gateway mode = `bashy mcp serve --outpost` only); every refusal names the cause and the fix (a tool call or command the agent can run); targeted go tests only (go test -run ... ./internal/agentos), no full suites, no containers or podman on this machine; do not merge or push to main (the conductor merges after the rc.49 tag).
