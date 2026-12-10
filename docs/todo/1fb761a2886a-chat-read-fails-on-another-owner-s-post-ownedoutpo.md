---
id: 1fb761a2886a
kind: bug
title: 'chat read fails on another owner''s post: OwnedOutpost needs GET /api/v1/peers, which the master hub does not serve (regression since rc.47)'
seq: 3981
status: done
priority: p0
labels:
    - chat
    - release
    - rc49
created: 2026-12-10T15:43:08.796463Z
assignee: claude-opus5.5-s832
sprint: 832
sprint_id: 4225137f-3c67-57cd-a679-1699688b4076
sprint_title: Fix all known bugs and cut bashy/outpost rc.50 + cloudbox train (no features)
closed: 2026-12-10T18:59:27.107914Z
closed_by: claude-opus5.5-s832
---

Found by Sprint 813 S7 starter-gate on rc.49 (92fb232f) on the gate host, 2026-12-10: TestGate/admin_asks_contractor 'expected owner b's bashy chat read to succeed: ... chat: could not check outpost ownership for post <id>: fleet: GET /api/v1/peers: 404 not_found: no route'. Same error in a live 'bashy inbox' on the dev box against the master hub (v0.18.103). Root cause: yoke 17bac82c (2026-12-05, meet: check contact chat seat ownership) makes pkg/meet/contact_chat.go call fleet.OwnedOutpost for a non-buffered post whose seat is not this host; OwnedOutpost (pkg/fleet/owned_outposts.go) lists GET /api/v1/peers on the paired master. The master-mode hub does not register the peer-discovery routes (only standalone/satellite roles do), so it answers 404 and chat read fails; the starter-gate fake control plane does not serve the route either (circle-chat's fake does). Classification: product defect, cross-service contract. Not in rc.47 (12-03); ships in rc.48-dev and rc.49. Fix in yoke (owned outposts from a route the master serves, or treat a master that has no peer board correctly) with a test against a master-mode fake; then the next rc.
