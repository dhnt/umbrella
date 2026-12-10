---
id: c0a87acb1755
kind: bug
title: bashy sed refuses the BSD/macOS in-place form sed -i '' on macOS
seq: 3865
status: done
priority: p0
labels:
    - coreutils
    - sed
    - agents-are-the-customer
created: 2026-12-09T03:33:44.1681Z
assignee: claude-opus5.5-s832
sprint: 832
sprint_id: 4225137f-3c67-57cd-a679-1699688b4076
sprint_title: Fix all known bugs and cut bashy/outpost rc.50 + cloudbox train (no features)
closed: 2026-12-10T19:05:34.890383Z
closed_by: claude-opus5.5-s832
---

2026-12-08 on macOS an agent ran sed -i '' 'EXPR' FILE (the documented BSD sed spelling, -i takes a required suffix argument); bashy sed treated '' and EXPR as operands ('open .../138s/...: no such file'). Its hint says 'GNU sed takes -i with no argument; BSD -i '' is just -i'. Expected: on macOS accept the BSD form (empty suffix argument) as the platform sed does; test per form.
