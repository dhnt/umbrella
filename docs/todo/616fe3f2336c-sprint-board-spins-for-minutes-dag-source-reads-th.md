---
id: 616fe3f2336c
kind: bug
title: 'sprint board spins for minutes: dag source reads the whole never-pruned run journal'
seq: 3611
status: done
priority: p0
labels:
    - board
created: 2026-12-04T21:50:22.207884Z
assignee: claude-opus5.5
closed: 2026-12-04T22:28:20.469846Z
---

Symptom (dev box, 2026-12-04): the sprint board page shows its loading
spinner for a long time; /api/sprint took 22.8 s cold (1.36 MB) and every
30 s refresh re-collects.

Measured in-process per source (dev box): weave 0.49 s, sprint 0.35 s, todo
2.58 s first / 0.66 s warm (105 stores, missing ones cost nothing), fleet
0.90 s, claims 0.01 s, resources 0.02 s, dag 7.19 s.

Root cause (product defect, yoke pkg/board + pkg/dag): the dag source calls
dag.ListAllRuns, which walks every document directory of the run journal
and reads up to 5 report.json each. The journal is never pruned: 22,795
document directories, 28,753 runs, 394 MB in the user cache (most from test
runs in temp dirs, oldest from August). The board shows 25 of them.

Fix: dag.ListRecentRuns visits document directories newest first by mtime
and stops at a bound; the board reads the newest 100 runs. Collect now
names any source slower than 2 s in the board's warnings. Measured after:
full Collect 2.65 s (was ~11.5 s warm). Test: TestListRecentRunsBoundsTheWalk.

Pre-existing, not changed here: TestTodoSourceUsesRegisteredSprintStores...
fails on this host at origin/main too (reads the real personal todo root:
"2 of 6 store(s) not read: user claude-sonnet5.5; user s690-codex-manager").
Open question for the owner (policy): retention for the dag run journal.

Closed 2026-12-04: dev box on bashy 0792d64, fresh board load 1.6-1.7 s (was 10-29 s), overview 817 KB (was 1.36 MB), no slow-source warnings. Not verified: rendering in a browser (no Chrome on the dev box). Pre-existing test defect filed separately.
