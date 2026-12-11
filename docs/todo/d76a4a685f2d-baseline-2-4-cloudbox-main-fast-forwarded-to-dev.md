---
id: d76a4a685f2d
kind: task
title: 'Baseline 2/4: cloudbox main fast-forwarded to dev'
seq: 4122
status: done
priority: p1
created: 2026-12-11T22:08:08.025483Z
assignee: claude-opus5.5-s843
sprint: 843
sprint_id: 1c79827b-6c99-56d9-9c66-a376aa9ae68e
sprint_title: Clean baseline and code freeze before the dhnt/bashy rename
closed: 2026-12-11T22:08:40.683103Z
closed_by: claude-opus5.5-s843
---

Done 2026-12-11: cloudbox main moved from 5e174e45 to dev bda7a114 (408 commits, fast-forward). No deploy: deploy.yml runs only on cloudbox-v* tags or manual dispatch; test.yml only on pull_request and dispatch; no run was started. Only main and dev remain.
