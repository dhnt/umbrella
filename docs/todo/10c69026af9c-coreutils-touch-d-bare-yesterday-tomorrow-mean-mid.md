---
id: 10c69026af9c
kind: bug
title: 'coreutils touch -d: bare ''yesterday''/''tomorrow'' mean midnight; GNU keeps the time of day'
seq: 3764
status: todo
priority: p2
labels:
    - coreutils
reporter: claude-opus5.5
created: 2026-12-06T16:06:36.778042Z
---

Found 2026-12-06 while fixing todo 2728cbc1 (date -d relative items). GNU parse-datetime treats 'yesterday'/'tomorrow' as '-1 day'/'+1 day' keeping the time of day (date -d yesterday prints yesterday at the current time; touch -d uses the same parser). bashy touch sets them to 00:00:00, and cmds/touch/touch_test.go:443-444 asserts that. Pre-existing deviation, left unchanged by the 2728cbc1 fix: the shared parser cmds/internal/reldate follows GNU, and touch keeps its midnight rule in parseDate. Fix: confirm against real GNU touch in a sandbox, drop the midnight rule in touch.go, update the two test rows. touch -d relative items are a GNU extension; POSIX touch -d accepts only the ISO date_time form, so POSIX is unaffected.
