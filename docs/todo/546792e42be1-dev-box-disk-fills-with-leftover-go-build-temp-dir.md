---
id: 546792e42be1
kind: bug
title: Dev box disk fills with leftover go-build temp dirs from killed builds (26G on 2026-12-10)
seq: 3961
status: todo
priority: p1
labels:
    - dev-box
    - disk
created: 2026-12-10T10:43:24.282506Z
sprint: 826
sprint_id: a4189ffc-28ba-549a-bfb2-29623b8ee500
sprint_title: 'Red mains and dev box disk: yoke crossvet, kb token-lean test, stale go-build temp'
---

Second disk-full on the dev box in two days. 2026-12-10: 1.5G free; builds failed with "no space left on device" (Sprint 825 review runs, crossvet). The system temp folder held 60G; 70 `go-build*` work dirs untouched for 3+ hours (oldest the day before) took ~26G. Go deletes its work dir when a build ends, so these are left by builds that were killed (weave timeouts, test deadlines, killed shells). Removed by the Sprint 825 manager after a board announcement; 15G free afterwards. Other large items not touched: Go build cache 21G, test homes and tool caches in the temp folder.

Fix to consider (smallest first): a periodic prune of `go-build*` and known test-home prefixes older than a day in the system temp folder, run by an existing scheduled job (e.g. the one-minute today push or bashy's maintenance schedule), reported in `bashy resources`; and weave's run teardown removing the go-build dirs of the processes it kills.
