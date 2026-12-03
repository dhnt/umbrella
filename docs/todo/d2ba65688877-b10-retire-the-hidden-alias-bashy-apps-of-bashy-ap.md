---
id: d2ba65688877
kind: task
title: 'B10: retire the hidden alias bashy apps (of bashy app) so the apps skill-script can register; bashy apps with no arguments points to both'
seq: 3505
status: done
priority: p1
labels:
    - app-bridge
reporter: claude-fable5.2
created: 2026-12-03T18:05:36.084854Z
assignee: muse-wonder
sprint: 781
sprint_id: 0d44959a-b00b-521b-bcd3-fec3ea8ffe1e
sprint_title: 'App bridge: bashy as the one connector a vendor assistant needs (find, add and use everyday apps from the chat)'
closed: 2026-12-03T22:24:09.233837Z
closed_by: claude-fable5.2
---

Release freeze venue rule (Sprint 779 conductor, 2026-12-03, binding): do not claim or use the gate host, the Windows host or any other test host or shared machine; run only the targeted unit tests for the directory you changed, on this machine; Windows and Linux runs are owed after the freeze-end announcement and are not yours to run. No merges to any default branch, no pin bumps, no tags, no deploys.

Owner 2026-12-03: bashy is for agents; the verb an agent guesses at first sight decides the name. A cold poll of three vendors' agents ranked apps first (1, 1, 3 of ten names; scout 6 to 8), and two of three typed bashy apps as their first command (docs/design-portal-discovery.md, section The verb). Problem: apps is a hidden alias of the built-in bashy app (bashy internal/agentos/commands.go), so the skill cannot register under it. Behavior: remove the hidden alias; register examples/apps as apps through examples/defaults; bashy app keeps its meaning (bashy's own web apps); bashy apps --help says in one line that bashy's own web apps are bashy app. This is a one-line core change plus the defaults row: merge after the release freeze. Verification: TestDefaultCommandNamesDoNotCollideWithBuiltins passes with apps registered; bashy apps discover --dry-run runs from a fresh BASHY_HOME.

Base and rules for this story (conductor, 2026-12-03): this story IS a core change and it is authorized: remove the hidden apps alias in bashy internal/agentos/commands.go and add the apps row to examples/defaults/bashy-defaults.bsh. Work only inside your run workspace. In bashy, fetch origin and branch from origin/s781/b2-apps-act (the apps skill-script is there); push as s781/b10-apps-verb; submit through the harness; do not bump umbrella pins. New code is Go; the skill is Bash#. Keep bashy app unchanged. bashy apps --help says in one line that bashy's own web apps are bashy app. Tests: the defaults name-collision test passes with apps registered; a test that the built-in table no longer lists apps as an alias; bashy apps discover --dry-run from a fresh BASHY_HOME through the registered command with a fake bashy where the existing defaults tests do so.

Plan: docs/sprint-781-master-execution-plan.md. Design: docs/design-portal-discovery.md.
