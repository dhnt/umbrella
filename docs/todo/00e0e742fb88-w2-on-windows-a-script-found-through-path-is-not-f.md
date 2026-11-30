---
id: 00e0e742fb88
kind: bug
title: 'W2: on Windows, a script found through PATH is not found in a pipeline stage'
seq: 3362
status: todo
priority: p1
labels:
    - windows
created: 2026-11-30T09:46:35.49913Z
sprint: 756
sprint_id: 7890e2f6-a70b-5111-9008-9ca57a43d8eb
sprint_title: 'bashy front door: any popular MCP server, skill or tool through one toolbox'
---

Found 2026-11-30 by the Sprint 756 conductor (A1, Windows test host, candidate bashy built from 9a2415b7, toolbox T-17). With an extensionless sh script s756hi in a PATH folder: bashy -c 's756hi' prints hi, but bashy -c 's756hi | cat' says 'bashy: line 1: s756hi: command not found'. Same for the toolbox launcher. Expected: a pipeline stage resolves commands exactly as a plain command does. Task: (1) root-cause it: find the layer that resolves a plain command (bashy's own exec/lookup handler) and the one a pipeline stage uses on Windows, and why they differ; record the cause on this story. (2) If the defect is in bashy's own command layer (internal/agentos or yoke), fix it there with a regression test that runs on every OS (inject the goos/lookup), keeping non-Windows behaviour identical. (3) If the cause is inside the frozen shell interpreter (the bash engine module) or coreutils, do NOT patch it: stop, record the cause, and report on conductor.756. Owner go-ahead for a core change in bashy's own layer was delegated to the conductor for this bug only. Verify: the focused package tests on this machine (no full suites); the conductor reruns the toolbox contract on Windows. Commit in bashy, trailers Sprint: #756, Story: #<seq>, Story-ID: <id>, Agent: <binding>.
