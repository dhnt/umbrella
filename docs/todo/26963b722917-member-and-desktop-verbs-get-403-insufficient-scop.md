---
id: 26963b722917
kind: bug
title: member and desktop verbs get 403 insufficient_scope from a pair-once outpost token
seq: 3929
status: done
priority: p1
labels:
    - gateway
    - hub
    - scopes
created: 2026-12-10T04:36:34.114688Z
assignee: claude-opus5.5-s832
sprint: 832
sprint_id: 4225137f-3c67-57cd-a679-1699688b4076
sprint_title: Fix all known bugs and cut bashy/outpost rc.50 + cloudbox train (no features)
closed: 2026-12-10T18:56:44.724562Z
closed_by: claude-opus5.5-s832
---

Found 2026-12-09 (Sprint 822, todo fe554cb1 e2e): on the dev box, which is paired the default pair-once way, 'bashy member ls' exits 1 and 'bashy desktop journey next' (journey next) exits 3 with 'cloudbox: insufficient_scope (HTTP 403)'. Same exit gated and ungated, so not the gateway gate. Same class as eae7633d (today push): a pair-once host token holds only the host scope, and these hub routes require other scopes. With fe554cb1 a vendor assistant can now reach member and desktop reads through run_tool, so they fail for every default-paired outpost. Fix where the cause lives (hosted): decide which owner-content routes admit the host scope for the owner's own account, as 6af2b537 did for content write; then the CLI error names the fix. Repro: bashy member ls; bashy journey next.
