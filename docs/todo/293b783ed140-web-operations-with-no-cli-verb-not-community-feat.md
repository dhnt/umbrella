---
id: 293b783ed140
kind: bug
title: 'Web operations with no CLI verb (not community features): abuse report form, usage view, audit list and clear, host alias, ring, fleet upgrade, model pull, refresh token scopes, connected assistants list and revoke'
seq: 3831
status: todo
priority: p1
labels:
    - parity
created: 2026-12-08T08:05:47.356028Z
---

Found by the 2026-12-08 parity sweep for Sprint 813. Each is a web operation with neither a CLI verb nor an MCP tool, which breaks the UI to CLI/MCP parity rule. Not community features, so not on Sprint 813. Also found: settings forms that submit to no route (usage settings, profile name and email, credits, account, notifications) are dead controls to remove or wire. bashy docs/ui-cli-parity.md has no rows for any of these, and no MCP column.
