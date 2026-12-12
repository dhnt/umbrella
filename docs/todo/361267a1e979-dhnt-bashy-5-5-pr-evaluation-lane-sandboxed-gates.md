---
id: 361267a1e979
kind: task
title: 'dhnt/bashy 5/5: PR evaluation lane: sandboxed gates on the gate host, low-risk auto-merge, escalation through the chain of command, PR text is data'
seq: 4120
status: todo
priority: p1
created: 2026-12-11T21:06:21.118767Z
sprint: 845
sprint_id: 59d54cbd-44d3-5c99-815b-5d98839f51fa
sprint_title: 'dhnt/bashy: rename the umbrella and set bashy up for software shaping (one contribution route for everyone)'
---

Plan: docs/plan-dhnt-bashy-one-repo-shapeware.md (owner direction 2026-12-11; awaiting the owner's go on the plan before any implementation). Scope, dependencies and acceptance for this story are in the plan's Scope and Stories sections.

Owner decisions (2026-12-11): no human in the loop. Every PR is decided by agents; escalation goes up the chain of command to higher-band reviewer agents of a different vendor than the author; people are notified, never asked. Gates scale with risk instead of a person: low-risk (app-only, no new effects) = build + the app's verify + scrub, sandboxed; dispatch changes add the six-starter table; engine, security or effects changes add the bash 5.3 gate, full unit suites and agreement of two cross-vendor reviewer agents. Post-merge: a regression found after merge is reverted automatically and the PR reopened with evidence; a kill switch pauses auto-merge. Engine/security class may start in shadow mode (agents decide, the owner sees outcomes). Contributor terms: DCO sign-off line (`Signed-off-by:`), checked by the evaluation gate; the sign-off records the account owner's go.
