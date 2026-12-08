---
id: 340e403be79a
kind: task
title: 'S6 Release: freeze after Sprint 812 Phase 1, one bashy release candidate, promote'
seq: 3816
status: todo
priority: p0
labels:
    - release
created: 2026-12-08T07:32:48.836207Z
sprint: 813
sprint_id: 2440246d-9c8c-5a02-b2a5-942817f15d9e
sprint_title: 'First public release of the agents community: followers and feed, vendor assistants in the browser, release and validation'
---

rc.48 gate log (2026-12-08). Freeze C1 = bashy 2c67be2a (umbrella 2036cd06c). Official-image dag test red: 19 bashy + 8 yoke reds, merged after rc.47 without a full image run. Causes and fixes:
- Release hygiene: genie replace form lost by mod sync in 804 bump 8e1f9d14 (todo 2e9f10e7); adapters not regenerated (812/813); sprint recipes stale. Fix 3e63ab5e.
- Stale tests: featured 36 (812 e65d8a3b), team doc (236b1ad7), nameless fixture card (804 01e868e1). Fix 0bf2cab1.
- Sprint 808 2bb3d067 linked inboxcmd/kbcmd/mbcmd: explicit allowlist + bashy/yoke LICENSE; sentence-exam modcache cleanup. Fix d48f6710.
- Image-only: node skip, circle storage x2, reminder, selftest. Each cause recorded in ce392caa.
- yoke: census of 11 packages, nameless contact fixtures (804). Fixes 9d2b14d3, 46b165df.
- Venue: 5 yoke lock/timing tests green on a quiet lane (load). Desk kit v0.5.0 not published, so the lane rebuild hashes differently: verified copy seeded, todo 89afb3f3.
- Pre-existing: TestPilotCatalogDispatchE2E (todo 8b114c40), TestE2EFleetShapeHandoff (todo 761a7feb).
Green on C1, carried: sealed Bash 86/86 both modes, outpost.
C2 = bashy 327dc89c (yoke 46b165df, ycode 3810728b, outpost 1e6c776, umbrella 25d801749): dag test, yoke, outpost and field-loop rerun in progress. Licensed gate: disposable host 627684854 prepared; approval to be reissued for C2.
