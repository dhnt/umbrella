---
id: c44c3b71782b
kind: task
title: 'dhnt/bashy 4/5: propose upstream: shape push to a fork of dhnt/bashy, mapped to examples/ or optional/, mirror regenerated, DCO line, only source travels'
seq: 4119
status: done
priority: p1
created: 2026-12-11T21:06:20.719369Z
assignee: codex-gpt6.2-sol
sprint: 845
sprint_id: 59d54cbd-44d3-5c99-815b-5d98839f51fa
sprint_title: 'dhnt/bashy: rename the umbrella and set bashy up for software shaping (one contribution route for everyone)'
closed: 2026-12-12T03:39:59.736946Z
closed_by: claude-opus5.5-s845
---

Plan: docs/plan-dhnt-bashy-one-repo-shapeware.md (owner direction 2026-12-11; awaiting the owner's go on the plan before any implementation). Scope, dependencies and acceptance for this story are in the plan's Scope and Stories sections.

Design update (owner, 2026-12-11): the input is the local `bashy src` PR (`src patch export`) of any src tree with a dhnt/bashy upstream, a shipped example or one of bashy's own repos (yoke, bashy, ...), not only `examples/<app>`. The PR is built in a separate fork folder; a module-repo PR's evaluation runs the pin cascade. Private trees (story a2b006ed) are refused as a source. See docs/plan-dhnt-bashy-one-repo-shapeware.md §One mechanism.

## Closed, Sprint 845 (2026-12-11)

yoke 02353a4d (pkg/shape fork.go, fork_patch.go; src fork tier, ForkSource refusing private trees) and bashy 2834d130 (`bashy shape outgoing --to fork` / `shape push --to fork`). Gate host: pkg/shape/... and git ok (fork tests: reviewed starter becomes a PR from the fork with Signed-off-by, mirror hook, no data files, user tree gains no remote; private tree refused; personal data and unmapped paths refused); final gates green at bashy 2834d130. Owner forks: openaide/bashy, openaide/dhnt-bashy (fork tier to be recorded after the next bashy install).
