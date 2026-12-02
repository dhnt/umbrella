---
id: c9df4bce4ecf
kind: task
title: 'K9c (hosted): outposts too old for pairing get an explicit ''too old, upgrade'' error instead of 404; hosts/next_steps flag outdated outposts'
seq: 3450
status: todo
priority: p0
created: 2026-12-02T08:45:03.482774Z
sprint: 770
sprint_id: 197a5dd2-41c4-5e21-a619-fb8dc8667075
sprint_title: 'Easy onboarding P0: free first agent and one kb everywhere (ai.dhnt.io/kb = bashy kb = GitHub = local)'
---

## Acceptance (tests must pass; parent K9 f2140f6c)

Hosted repo (private cloudbox), off `origin/dev`:
1. Pairing/code-exchange requests from outposts too old for the current flow (incl. the old endpoint the
   field case hit, which returned a bare 404) get an explicit error body: "outpost vX is too old for
   pairing; upgrade with: <one-liner per OS>" with a stable code; test against the old request shape.
2. Hosts report their outpost version; the gateway `hosts` tool and `next_steps` flag a host behind the
   current release with the upgrade step and kb slug `outpost-install-check-fix-upgrade`. Tests in
   handlers. Hub tests on the gate host (Node 22).
