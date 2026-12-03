---
id: 570099ef54db
kind: feature
title: 'B3: browser sign-in (OAuth) for toolbox-attached MCP servers; tokens in bashy secret'
seq: 3498
status: done
priority: p1
labels:
    - app-bridge
reporter: claude-fable5.2
created: 2026-12-03T17:34:35.291627Z
assignee: claude-opus5
sprint: 781
sprint_id: 0d44959a-b00b-521b-bcd3-fec3ea8ffe1e
sprint_title: 'App bridge: bashy as the one connector a vendor assistant needs (find, add and use everyday apps from the chat)'
closed: 2026-12-03T19:28:24.478623Z
closed_by: claude-fable5.2
---

Release freeze venue rule (Sprint 779 conductor, 2026-12-03, binding): do not claim or use the gate host, the Windows host or any other test host or shared machine; run only the targeted unit tests for the directory you changed, on this machine; Windows and Linux runs are owed after the freeze-end announcement and are not yours to run. No merges to any default branch, no pin bumps, no tags, no deploys.

Problem: the toolbox accepts bearer tokens only (Sprint 756 left OAuth out), so most app MCP servers cannot be attached. Behavior: one generic flow in examples/toolbox: authorization server discovery, loopback redirect in the person's own browser, tokens stored in bashy secret and refreshed on use; nothing stored at the gateway. If this needs core Go, stop and ask, and split it out. Verification: round trip against a fake authorization server in toolbox tests; refresh on expiry; no token in logs or output.

Safety bar (owner 2026-12-03, acceptance, not guidance): the section 'Safety and robustness' in docs/design-portal-discovery.md. For this story: narrowest scopes; state and PKCE on every flow; redirect only to loopback; tokens only in bashy secret; a token never appears in logs, output, records or model context; revoke on apps remove.

Plan: docs/sprint-781-master-execution-plan.md. Design: docs/design-portal-discovery.md. Rules: start on current heads; standards only, no vendor-specific or app-specific Go; glue in Bash# skill-scripts, data in YAML; stop and ask before any core Go change; consumer apps are guide-only unless terms allow more; Windows native first, same behavior on all three systems; unit tests on the branch, no full suites or builds on the dev box.
