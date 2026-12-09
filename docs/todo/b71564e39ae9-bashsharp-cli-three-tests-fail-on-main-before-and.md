---
id: b71564e39ae9
kind: bug
title: 'bashsharp cli: three tests fail on main before and after the rc.49 coreutils bump (dev box)'
seq: 3879
status: todo
priority: p1
labels:
    - bashsharp
    - test
    - pre-existing
created: 2026-12-09T09:54:00.576415Z
---

2026-12-09: TestBashProcessCompletesBackgroundBuiltinOutput, TestCLIClassicOptionListingsRemainIdenticalWithExplicitBashPP and TestCLIClassicHiddenOptionStillEnablesBashPPGrammar (package github.com/bashsharp/bashsharp/cli) fail on bashsharp ecdc1aa3 (before the cascade) and on 0805da8 (after coreutils 7b202670), run with GOWORK=off on the dev box. Not a regression from the cascade. Next: reproduce on the gate host in the official image to separate venue from product, then root-cause per the umbrella rule.
