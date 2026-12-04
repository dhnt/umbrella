---
id: 420b0bd79d6b
kind: feature
title: 'R3: Wire any agent to bashy in one install step'
seq: 3546
status: done
priority: p1
reporter: claude-fable5.2
created: 2026-12-04T08:33:09.270565Z
assignee: muse-wonder
sprint: 785
sprint_id: c28c2650-f1ea-5c18-8b60-c1b6d8d2d70e
sprint_title: 'Agent-tool bridge method: any vendor surface, Claude as second default'
closed: 2026-12-04T09:40:27.89014Z
closed_by: claude-fable5.2
---

Plan: docs/sprint-785-master-execution-plan.md. Repository: bashy. Extend the existing verb in internal/agentos/installagent.go and its tests (installagent_*_test.go); do not write a second installer. Today a person runs three commands: bashy install-agent AGENT (shell), --mcp (local server) and --hooks (inbox hook).

Do:
1. One step: bashy install-agent AGENT --all wires every part that agent supports (shell, local MCP server, inbox hook, and the bashy skill through the existing skill export if one exists; find it, do not write a new one) after ONE confirmation that lists what will change; --yes skips the prompt for agents; --dry-run prints the changes only.
2. --all --check reports each part as wired, missing or not supported; --all --uninstall removes exactly what --all added and restores the prior state.
3. Which parts each agent supports is a table of data, not branches on an agent name scattered through the code; reuse the table that exists if there is one.
4. Two doors: when the agent already has a remote bashy connector (for example one synced from the person's account) and the local server, --check says so in one line and names how the person can prefer the local one. Do NOT change the person's account or connector settings.
5. Out of scope here (do not build): a packaged plugin or desktop extension; the app-approval user argument (waits for Sprint 783 O1 to merge; leave one TODO line naming it).

Constraints: Windows, macOS and Linux behave the same; no hand-edited config is needed after the command. Tests use temp homes and fake agent CLIs as the existing tests do; never touch the real home. Acceptance: GOWORK=off go test ./internal/agentos/ -run InstallAgent -count=1 passes with new cases for --all install, check, dry-run and uninstall round trip.
