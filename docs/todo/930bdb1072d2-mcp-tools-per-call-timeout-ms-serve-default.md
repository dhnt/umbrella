---
id: 930bdb1072d2
kind: feature
title: 'MCP tools: per-call timeout_ms + serve default'
seq: 142
status: done
priority: p1
labels:
    - mcp
created: 2026-11-11T22:01:36.093864Z
assignee: muse-wonder
sprint: 781
sprint_id: 0d44959a-b00b-521b-bcd3-fec3ea8ffe1e
sprint_title: 'App bridge: bashy as the one connector a vendor assistant needs (find, add and use everyday apps from the chat)'
closed: 2026-12-03T22:23:27.366998Z
closed_by: claude-fable5.2
---

Release freeze venue rule (Sprint 779 conductor, 2026-12-03, binding): do not claim or use the gate host, the Windows host or any other test host or shared machine; run only the targeted unit tests for the directory you changed, on this machine; Windows and Linux runs are owed after the freeze-end announcement and are not yours to run. No merges to any default branch, no pin bumps, no tags, no deploys.

Gap 1 of docs/strands-shell-gap-analysis.md. bashy/internal/agentos/mcp_session.go uses context.WithCancel only; hung shell_exec/run_tool/bashy calls block the agent. Acceptance: optional timeout_ms on each MCP exec tool and a serve-level default; expiry kills the process tree (Job Object on Windows), returns exit 124 with partial stdout/stderr, and writes an audit record; unit tests on Unix and Windows.
