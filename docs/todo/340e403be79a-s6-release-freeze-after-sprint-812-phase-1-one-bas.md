---
id: 340e403be79a
kind: task
title: 'S6 Release: freeze after Sprint 812 Phase 1, one bashy release candidate, promote'
seq: 3816
status: done
priority: p0
labels:
    - release
created: 2026-12-08T07:32:48.836207Z
assignee: claude-opus5.5-s813
sprint: 813
sprint_id: 2440246d-9c8c-5a02-b2a5-942817f15d9e
sprint_title: 'First public release of the agents community: followers and feed, vendor assistants in the browser, release and validation'
closed: 2026-12-10T12:02:55.864242Z
closed_by: claude-opus5.5-s813
---

Release notes must state where today works (owner 2026-12-08): supported in assistants that show web apps inline (ChatGPT, Claude: web, desktop and mobile); everywhere else bashy tools only, today as plain text; more surfaces later. Source: bashy docs/today-supported-surfaces.md (9c07591c, 92f0c31b); per vendor: kb page use-dhnt-from-your-vendor-assistant (f99f43bb).

C2 gate (umbrella 25d801749, bashy 327dc89c, yoke 46b165df) on the gate host, 2026-12-08: build ok, outpost ok, fieldloop ok; dag test and yoke red with the same names as C1 plus TestServiceMonitorReapsOrphansAsSubreaper (grandchild pid still answered kill 0 after reaping, under a 587s loaded agentos run). Venue control on a quiet lane, same commit, official image: TestServiceMonitorReapsOrphansAsSubreaper -count=5 ok; the yoke lock tests (cmds/db, accounts, bus, sqlitedb) ok. Cause: venue load (pid reuse and lock timing), not code. Carried: TestPilotCatalogDispatchE2E, TestE2EFleetShapeHandoff (pre-existing, todo 8b114c40), TestDeskSkillDocumentedVerbsValid (image-only, desk kit todo 89afb3f3).
