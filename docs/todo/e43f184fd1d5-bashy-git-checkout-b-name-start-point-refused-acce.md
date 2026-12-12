---
id: e43f184fd1d5
kind: bug
title: bashy git checkout -B NAME START-POINT refused ('accepts 1 arg(s), received 2'); git documents -b/-B with a start point
seq: 4192
status: todo
priority: p1
labels:
    - yoke
    - git
    - applet
created: 2026-12-12T16:11:11.277176Z
sprint: 847
sprint_id: 11c7a64d-b824-508e-9e0c-bfde8db7e5e7
sprint_title: 'Inherited test failures: bash Bash# Go-interop suite and bashy pre-existing reds, all green'
---

Found preparing the rc.52 dist sources: bashy git -C SRC checkout -q -B dist <commit> -> 'accepts 1 arg(s), received 2'. git-checkout(1) documents -b <new-branch> [<start-point>] and -B <new-branch> [<start-point>] (reset if it exists). Agents write it from what they know of git. Workaround used: checkout --detach <commit> then checkout -b dist. Fix in yoke git (native checkout): accept the optional start point for -b and -B, -B resets an existing branch; tests per form against git's documented behaviour.
