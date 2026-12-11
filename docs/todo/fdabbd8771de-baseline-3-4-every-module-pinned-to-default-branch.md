---
id: fdabbd8771de
kind: task
title: 'Baseline 3/4: every module pinned to default-branch heads, gated on the gate host'
seq: 4123
status: todo
priority: p1
created: 2026-12-11T22:08:08.553947Z
sprint: 843
sprint_id: 1c79827b-6c99-56d9-9c66-a376aa9ae68e
sprint_title: Clean baseline and code freeze before the dhnt/bashy rename
---

In progress: producer-first cascade on baseline/freeze branches (coreutils e019dbe0 -> yoke 9b40b751 -> bashsharp 468e7995, outpost cce335ba, ycode 36424c47 -> bashy), bash 4c21dd25 (two Bash# fence commits) now pinned everywhere; mains fast-forward only after the gates: six-starter table, bash 5.3 gate both modes, per-repo unit suites compared with the previous pins (coreutils: no new failure, 11 env failures all present at d00c23ef).
