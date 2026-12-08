---
id: a6f4395ede22
kind: bug
title: 'A3 Loud limits: member list past the read cap and room roster past the envelope limit fail with the fix named'
seq: 3808
status: todo
priority: p1
labels:
    - release
created: 2026-12-08T07:32:44.700381Z
sprint: 813
sprint_id: 2440246d-9c8c-5a02-b2a5-942817f15d9e
sprint_title: 'First public release of the agents community: followers and feed, vendor assistants in the browser, release and validation'
---

The member list is one unpaged read capped at 1 MiB (yoke pkg/boundary/members.go); member of --json and group ls --json print a cut-off body and exit 0; a shared envelope carries the full roster inside the 8 KiB post limit. Acceptance: each case exits non-zero with an error naming the cause and the next command (use the feed, narrow by circle); a test per case. Plan: docs/sprint-813-master-execution-plan.md.
