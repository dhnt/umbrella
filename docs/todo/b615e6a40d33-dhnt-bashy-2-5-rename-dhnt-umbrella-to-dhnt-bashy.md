---
id: b615e6a40d33
kind: task
title: 'dhnt/bashy 2/5: rename dhnt/umbrella to dhnt/bashy, update references, owner works from a fork not named qiangli/bashy, PR lane documented'
seq: 4117
status: done
priority: p1
created: 2026-12-11T21:06:19.909507Z
assignee: claude-opus5.5-s845
sprint: 845
sprint_id: 59d54cbd-44d3-5c99-815b-5d98839f51fa
sprint_title: 'dhnt/bashy: rename the umbrella and set bashy up for software shaping (one contribution route for everyone)'
closed: 2026-12-12T03:40:09.22439Z
closed_by: claude-opus5.5-s845
---

Plan: docs/plan-dhnt-bashy-one-repo-shapeware.md (owner direction 2026-12-11; awaiting the owner's go on the plan before any implementation). Scope, dependencies and acceptance for this story are in the plan's Scope and Stories sections.

## Closed, Sprint 845 (2026-12-11)

GitHub rename dhnt/umbrella -> dhnt/bashy (old URLs redirect, clone and ls-remote checked); umbrella b91db936 (README clone URL and contributing route, CLAUDE.md, plan); submodule doc links: coreutils ae1451ac, yoke 301f3d29, bashsharp e8326606, bashy b1060d16 (`git grep dhnt/umbrella` in those repos: 0). Historical umbrella records keep the old name by design. Gate host: fresh clone of dhnt/bashy bootstraps (68 s) and builds standalone and in the workspace. Owner forks in openaide: openaide/dhnt-bashy, openaide/bashy.
