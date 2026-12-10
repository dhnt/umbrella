---
id: 9c9a0edc4f93
kind: bug
title: 'defaults merge --upgrade fails: it calls ''bashy src upgrade bashy'' but src upgrade now needs <repo> <commit>'
seq: 3862
status: done
priority: p1
labels:
    - release
    - defaults
created: 2026-12-09T01:29:39.101935Z
assignee: claude-opus5.5-s832
sprint: 832
sprint_id: 4225137f-3c67-57cd-a679-1699688b4076
sprint_title: Fix all known bugs and cut bashy/outpost rc.50 + cloudbox train (no features)
closed: 2026-12-10T19:01:29.249427Z
closed_by: claude-opus5.5-s832
---

2026-12-08, rc.48-dev install on a Mac: the installer prints 'To take this release's defaults: bashy --bashsharp .../bashy-defaults.bsh merge --upgrade'; that fails with 'accepts 2 arg(s), received 1 / cannot upgrade the bashy source pin' (examples/defaults/bashy-defaults.bsh line ~269 calls src upgrade with one arg). Workaround: plain 'merge' after the installer refreshed the checkout. Fix: pass the release commit (the installer knows it) and a test for the upgrade path.
