---
id: 07c6f1aecddb
kind: bug
title: 'B9: bashy site explore and attach refuse private, loopback and link-local addresses, cap redirects and size, and time out'
seq: 3504
status: todo
priority: p1
labels:
    - app-bridge
    - security
reporter: claude-fable5.2
created: 2026-12-03T17:55:32.157049Z
sprint: 781
sprint_id: 0d44959a-b00b-521b-bcd3-fec3ea8ffe1e
sprint_title: 'App bridge: bashy as the one connector a vendor assistant needs (find, add and use everyday apps from the chat)'
---

Found by Sprint 781 run #146 (B1): bashy site explore fetches a site's agent-ready description with no private-address guard, so discovery cannot delegate to it and carries its own probe instead. Behavior: site explore and site attach resolve the host and refuse private, loopback, link-local and metadata addresses, including after each redirect; cap redirects and response size; apply a time limit; report the reason. This is a core change in bashy, in its own story, to merge after the release freeze. Related: 2871d6c52994 (SSRF-safe egress). Verification: unit tests with a fake resolver and a redirecting test server for each refusal; existing site tests stay green. Then B1's discovery delegates to site explore and drops its own probe.

Plan: docs/sprint-781-master-execution-plan.md. Design: docs/design-portal-discovery.md, section Safety and robustness.
