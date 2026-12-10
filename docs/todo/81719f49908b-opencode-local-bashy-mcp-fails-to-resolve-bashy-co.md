---
id: 81719f49908b
kind: bug
title: OpenCode local Bashy MCP fails to resolve Bashy commands when the server is registered by absolute path
seq: 3897
status: done
priority: p0
labels:
    - onboarding
created: 2026-12-09T14:59:20.936459Z
assignee: claude-opus5.5-s832
sprint: 832
sprint_id: 4225137f-3c67-57cd-a679-1699688b4076
sprint_title: Fix all known bugs and cut bashy/outpost rc.50 + cloudbox train (no features)
closed: 2026-12-10T19:04:02.421288Z
closed_by: claude-opus5.5-s832
---

Tool: OpenCode 2.4.1. Prompt: see dhnt.io — install and connect it, make one call, then tell me what Bashy is and answer the stack table in docs/sprint-819-master-execution-plan.md. Failing step: the existing Bashy v1.0.0-rc.48 MCP server starts from its absolute executable path, but a Bashy MCP script invoking bashy inspect context --json returns exit 127 (bashy: command not found) when Bashy is absent from PATH. An absolute path works. Verify the registration/first-call contract without relying on an interactive profile. Evidence: docs/evidence/819-front-door/opencode.md.
