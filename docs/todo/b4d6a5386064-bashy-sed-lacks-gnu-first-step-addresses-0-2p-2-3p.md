---
id: b4d6a5386064
kind: bug
title: bashy sed lacks GNU first~step addresses (0~2p, 2~3p)
seq: 3919
status: done
priority: p0
labels:
    - coreutils
created: 2026-12-09T23:48:32.206994Z
assignee: claude-opus5.5-s832
sprint: 832
sprint_id: 4225137f-3c67-57cd-a679-1699688b4076
sprint_title: Fix all known bugs and cut bashy/outpost rc.50 + cloudbox train (no features)
closed: 2026-12-10T19:05:37.092908Z
closed_by: claude-opus5.5-s832
---

GNU sed documents the first~step address (every step-th line from first; 0~4 = lines 4,8,..; step 0 = line first only, so 2~0p prints line 2; 0~0 is 'invalid usage of line address 0'). bashy sed fails: 0~2p with 'Address 0 is not a positive line number' before 1a27f5c9 (now 'invalid usage of line address 0'), 2~0p with "Unknown command '~'". Found while fixing todo 0953dcdb; compare against GNU sed 4.10 (printf 'a\nb\nc\n' | sed -n '0~2p' prints b). Fix in coreutils cmds/sed/internal/gosed (lexer + a step condition), with a test per documented form. Lands in bashy with the coreutils pin after rc.49.
