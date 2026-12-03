---
id: 07c6f1aecddb
kind: bug
title: 'B9: bashy site explore and attach refuse private, loopback and link-local addresses, cap redirects and size, and time out'
seq: 3504
status: done
priority: p1
labels:
    - app-bridge
    - security
reporter: claude-fable5.2
created: 2026-12-03T17:55:32.157049Z
assignee: muse-wonder
sprint: 781
sprint_id: 0d44959a-b00b-521b-bcd3-fec3ea8ffe1e
sprint_title: 'App bridge: bashy as the one connector a vendor assistant needs (find, add and use everyday apps from the chat)'
closed: 2026-12-03T22:24:04.623498Z
closed_by: claude-fable5.2
---

Release freeze venue rule (Sprint 779 conductor, 2026-12-03, binding): do not claim or use the gate host, the Windows host or any other test host or shared machine; run only the targeted unit tests for the directory you changed, on this machine; Windows and Linux runs are owed after the freeze-end announcement and are not yours to run. No merges to any default branch, no pin bumps, no tags, no deploys.

Found by Sprint 781 run #146 (B1): bashy site explore fetches a site's agent-ready description with no private-address guard, so discovery cannot delegate to it and carries its own probe instead. Behavior: site explore and site attach resolve the host and refuse private, loopback, link-local and metadata addresses, including after each redirect; cap redirects and response size; apply a time limit; report the reason. This is a core change in bashy, in its own story, to merge after the release freeze. Related: 2871d6c52994 (SSRF-safe egress). Verification: unit tests with a fake resolver and a redirecting test server for each refusal; existing site tests stay green. Then B1's discovery delegates to site explore and drops its own probe.

## Review 1 (conductor, 2026-12-03): small rework

The guard on bashy branch s781/b9-site-guard (26ca679e) is right and its tests pass. In bashy, fetch origin and branch from origin/s781/b9-site-guard; push your result to the same branch name with a new commit on top; work only inside your run workspace; submit through the harness.

Required change. There is no way to explore or attach a site on the person's own machine or home network, which is a normal use (a local app, a LAN mirror, a satellite). Owner rule: every guard has an explicit, logged escape hatch. Add one flag to site explore and to site attach, off by default, that allows private, loopback and link-local addresses for that one call. With the flag: print one line naming what was allowed, and write an audit record. Cloud metadata addresses stay refused even with the flag. The test-only variable stays test-only. Tests: refused without the flag; allowed with it, with the printed line and the audit record asserted; metadata refused with it. New code is Go.

Plan: docs/sprint-781-master-execution-plan.md. Design: docs/design-portal-discovery.md, section Safety and robustness.
