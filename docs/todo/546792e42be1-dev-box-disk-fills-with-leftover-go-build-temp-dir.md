---
id: 546792e42be1
kind: bug
title: Dev box disk fills with leftover go-build temp dirs from killed builds (26G on 2026-12-10)
seq: 3961
status: done
priority: p1
labels:
    - dev-box
    - disk
created: 2026-12-10T10:43:24.282506Z
assignee: claude-opus5.5-s832
sprint: 832
sprint_id: 4225137f-3c67-57cd-a679-1699688b4076
sprint_title: Fix all known bugs and cut bashy/outpost rc.50 + cloudbox train (no features)
closed: 2026-12-10T18:59:50.154279Z
closed_by: claude-opus5.5-s832
---

Second disk-full on the dev box in two days. 2026-12-10: 1.5G free; builds failed with "no space left on device" (Sprint 825 review runs, crossvet). The system temp folder held 60G; 70 `go-build*` work dirs untouched for 3+ hours (oldest the day before) took ~26G. Go deletes its work dir when a build ends, so these are left by builds that were killed (weave timeouts, test deadlines, killed shells). Removed by the Sprint 825 manager after a board announcement; 15G free afterwards. Other large items not touched: Go build cache 21G, test homes and tool caches in the temp folder.

Fix to consider (smallest first): a periodic prune of `go-build*` and known test-home prefixes older than a day in the system temp folder, run by an existing scheduled job (e.g. the one-minute today push or bashy's maintenance schedule), reported in `bashy resources`; and weave's run teardown removing the go-build dirs of the processes it kills.
