---
id: 9c9a0edc4f93
kind: bug
title: 'defaults merge --upgrade fails: it calls ''bashy src upgrade bashy'' but src upgrade now needs <repo> <commit>'
seq: 3862
status: todo
priority: p1
labels:
    - release
    - defaults
created: 2026-12-09T01:29:39.101935Z
sprint: 827
sprint_id: 60d118aa-c2fd-5db8-bf1b-7fd87cfe1cef
sprint_title: 'rc.50: chat read fix and the beta validation (813 S7 follow-up)'
---

2026-12-08, rc.48-dev install on a Mac: the installer prints 'To take this release's defaults: bashy --bashsharp .../bashy-defaults.bsh merge --upgrade'; that fails with 'accepts 2 arg(s), received 1 / cannot upgrade the bashy source pin' (examples/defaults/bashy-defaults.bsh line ~269 calls src upgrade with one arg). Workaround: plain 'merge' after the installer refreshed the checkout. Fix: pass the release commit (the installer knows it) and a test for the upgrade path.
