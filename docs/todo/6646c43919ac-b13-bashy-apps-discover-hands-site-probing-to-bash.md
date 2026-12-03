---
id: 6646c43919ac
kind: task
title: 'B13: bashy apps discover hands site probing to bashy site explore and drops its own probe'
seq: 3508
status: done
priority: p2
labels:
    - app-bridge
reporter: claude-fable5.2
created: 2026-12-03T19:28:52.530314Z
assignee: muse-wonder
sprint: 781
sprint_id: 0d44959a-b00b-521b-bcd3-fec3ea8ffe1e
sprint_title: 'App bridge: bashy as the one connector a vendor assistant needs (find, add and use everyday apps from the chat)'
closed: 2026-12-03T22:30:42.715215Z
closed_by: claude-fable5.2
---

Depends on B9 (site fetch guard) being merged. B1 carries its own bounded HTTPS probe because site explore had no private-address guard. After B9: call bashy site explore for the agent-ready description, treat its output as untrusted data as now, delete the duplicate transport code from examples/apps, keep every transport assertion that still applies at the door. Verification: the apps tests pass with a fake site explore; no direct HTTP client remains in the engine for site probing.

Plan: docs/sprint-781-master-execution-plan.md. Design: docs/design-portal-discovery.md. Languages (owner rule): new code is Go, skills are Bash#, third-party packages only inside a Bash# fenced block. Work inside your run workspace only; branch from the current bashy default branch; push your branch; targeted unit tests only; no gate host or other test host until the release freeze ends.
