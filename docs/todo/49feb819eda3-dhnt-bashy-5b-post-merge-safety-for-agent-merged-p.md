---
id: 49feb819eda3
kind: feature
title: 'dhnt/bashy 5b: post-merge safety for agent-merged PRs: auto-revert on a regression, reopen with evidence; kill switch pauses auto-merge'
seq: 4134
status: done
priority: p1
labels:
    - sdlc
    - shapeware
created: 2026-12-12T02:31:35.944039Z
assignee: muse-wonder
sprint: 845
sprint_id: 59d54cbd-44d3-5c99-815b-5d98839f51fa
sprint_title: 'dhnt/bashy: rename the umbrella and set bashy up for software shaping (one contribution route for everyone)'
closed: 2026-12-12T02:37:49.689054Z
closed_by: claude-opus5.5-s845
---

Split from 361267a1 (Sprint 845) so two workers run in parallel. Owner decision 2026-12-11: no human in the loop; the safety net replaces a person. After an agent merges a PR (sdlc PR intake, 361267a1), the post-merge gate set for its risk class runs on the merged main; a red that the pre-merge run on the same inputs did not show is treated as caused by the merge: revert commit on main (never a force-push), the PR reopened or a new one filed with the failing evidence, the author's agent notified. Kill switch: one documented flag in the repo's sdlc config (or the sdlc state) that pauses auto-merge; sdlc reports it on every run and names how to clear it. Errors name cause and fix. Acceptance on the gate host with a fake GitHub: a merged PR that breaks a gate is reverted and reopened with evidence; with the switch set, a green PR is evaluated but not merged and the report says why.
