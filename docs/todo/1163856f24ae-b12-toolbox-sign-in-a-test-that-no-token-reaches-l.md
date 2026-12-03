---
id: 1163856f24ae
kind: test
title: 'B12: toolbox sign-in: a test that no token reaches logs, command output or records'
seq: 3507
status: done
priority: p2
labels:
    - app-bridge
reporter: claude-fable5.2
created: 2026-12-03T19:28:52.195263Z
assignee: claude-opus5
sprint: 781
sprint_id: 0d44959a-b00b-521b-bcd3-fec3ea8ffe1e
sprint_title: 'App bridge: bashy as the one connector a vendor assistant needs (find, add and use everyday apps from the chat)'
closed: 2026-12-03T20:11:53.535219Z
closed_by: claude-fable5.2
---

Residual of B3. The sign-in tests assert storage, refresh and revoke but not absence. Add a test that captures stdout, stderr, the audit record and the toolbox record across sign-in, call, refresh and rm, and fails if any access or refresh token value appears.

Plan: docs/sprint-781-master-execution-plan.md. Design: docs/design-portal-discovery.md. Languages (owner rule): new code is Go, skills are Bash#, third-party packages only inside a Bash# fenced block. Work inside your run workspace only; branch from the current bashy default branch; push your branch; targeted unit tests only; no gate host or other test host until the release freeze ends.
