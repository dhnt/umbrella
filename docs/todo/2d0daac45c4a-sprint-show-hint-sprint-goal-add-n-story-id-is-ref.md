---
id: 2d0daac45c4a
kind: task
title: 'sprint show hint ''sprint goal add N --story ID'' is refused: goal add requires --id and --text'
seq: 3941
status: todo
created: 2026-12-10T08:50:20.783762Z
---

Seen 2026-12-10 on sprint 824. The UNCOVERED section suggests 'bashy sprint goal add 824 --story <id>'; running it exits 2 with 'sprint goal add: --id and --text are required'. Expected: either the hint names --id/--text, or goal add derives id/text from the story title when only --story is given (agent wish). Errors-say-how-to-fix rule.
