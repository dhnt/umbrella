---
id: cc1a09af059e
kind: task
title: 'R7 rc.51 release: bashy + outpost frozen, gated, QA''d and promoted'
seq: 4054
status: todo
priority: p0
labels:
    - release
created: 2026-12-11T05:29:42.551856Z
sprint: 832
sprint_id: 4225137f-3c67-57cd-a679-1699688b4076
sprint_title: Fix all known bugs and cut bashy/outpost rc.50 + cloudbox train (no features)
---

Carries the rc.50 S7 regression fixes (6ff6d72c circle-chat, 9b3d9d30 group-shaping), 0924dc0c (tool install), 26963b72 (member/journey 403), d3e96886 (shape verify 126), the subreaper/visitor test fixes and the work merged since rc.50. Candidate bashy 706ea021 (gates: official-image dag test, Bash 5.3 gate 86/86 both modes, field-loop: all PASS on the gate host 2026-12-10). Shell (bash 9b47c19e) and coreutils (d00c23ef) unchanged since rc.50: licensed POSIX evidence reused by input.
