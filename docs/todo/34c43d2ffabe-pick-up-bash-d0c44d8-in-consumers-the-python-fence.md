---
id: 34c43d2ffabe
kind: chore
title: 'Pick up bash d0c44d8 in consumers: the Python fence reads PATH the Windows way'
seq: 3589
status: done
priority: p2
created: 2026-12-04T18:47:33.507853Z
closed: 2026-12-04T19:29:48.668569Z
---

A Sprint 757 fix (story seq 3257) sat on a local branch only and was never
merged. Found during cleanup on 2026-12-04; its targeted tests passed on
macOS, and it was fast-forwarded onto the bash repository's main (d0c44d8)
and pinned in the umbrella. Left to do: bump the consumers' module pins
(`bashy mod drift`, `bashy mod sync`) and confirm on the Windows host that a
Python fence now starts with a search path.

Context found afterwards: story 44c5f51f8ae2 was already accepted in Sprint
757 on a Windows gate run at the previous interpreter pin (1e0f072d), that
is, without this commit. So the symptom was already gone by another route
and this commit is a consistency fix (the Python launch environment now
reads its keys like every other language's). Low priority; if the Windows
check shows no difference, close this.
