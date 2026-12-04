---
id: 1169909eb19c
kind: bug
title: 'yoke webconsole verifydom: three tests fail on main on the gate host (TestDOMFilesAppsControl, TestDOMFilesFollowsTheConsoleTheme, TestDOMGenieReviewBar)'
seq: 3530
status: todo
priority: p2
created: 2026-12-04T00:15:45.054194Z
---

Found 2026-12-03 while verifying Sprint 784 on the gate host (Linux, Chrome 157, standalone yoke clone, GOWORK=off go test -tags verifydom ./pkg/webconsole/). Pre-existing: identical failures on yoke main 6b6bb020 and on the Sprint 784 branch. Messages: 'the Files header has no Apps control'; 'files ignored the console's dark choice' (and light; renders identically in both themes); 'Shape page card link = "", want Review in place'. Root cause not investigated; check the venue first (a standalone clone lacks the bashy sibling some tests use) before blaming the code.
