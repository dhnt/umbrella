---
id: c87b0bf76458
kind: enhancement
title: 'MCP: a lean default tool list (shell plus discovery); the full list stays one option away'
seq: 4023
status: done
priority: p1
labels:
    - mcp
created: 2026-12-10T20:25:19.616549Z
assignee: claude-fable5.2
sprint: 835
sprint_id: 1982f398-c952-5aa0-a90e-45c59bb55f4c
sprint_title: 'Cut agent-facing overhead: hints, MCP tool list, skill text'
closed: 2026-12-10T22:55:03.794951Z
closed_by: claude-fable5.2
---

Measured 2026-12-10 on the dev box: bashy mcp serve advertises 165 tools, about 183 KB of definitions (roughly 45,000 tokens). The six core tools (list_tools, run_tool, shell_open, shell_exec, shell_close, server_info) take about 4.5 KB, and shell_exec alone already reaches every command.

Cause (read from the code): the default profile advertises every operator-registered command (about 97 on this host, one per file in the commands config folder), 46 social tools and 8 typed tools, each with its own schema (bashy internal/agentos mcp.go default profile, mcp_registered.go). bashy install-agent always writes plain "mcp serve", so every client gets this. docs/eval-dhnt-positioning-sota-2026-12.md already names eager registration as the context-bloat anti-pattern and recommends lazy exposure.

A second gap: list_tools and run_tool only cover the yoke registry; they cannot list or run front-door verbs or registered commands, so discovery is not actually one call.

Smallest change, in order:
1. list_tools covers every command (registry, front-door verbs, registered commands): names with a one-line synopsis; one name returns its usage. run_tool runs any of them.
2. A profile value for --tools that advertises only the core tools plus the commands that declare a view (an MCP Apps view is bound to its tool definition, so those few stay listed).
3. That profile becomes what install-agent writes; --tools all remains for anyone who wants today's list. Which profile a vendor surface gets is catalog data, not code.
4. A test pins the default list's size in bytes so it cannot grow back unnoticed.

First step: verify item 2's constraint (which registered commands carry a view) and check each supported vendor surface still shows today's card with the lean list.

Guideline (owner, 2026-12-10): the UNIX philosophy. Self-contained, composable, optional; bashy enforces no form on any project. Background: docs/ref-freehand-2026-12.md.
