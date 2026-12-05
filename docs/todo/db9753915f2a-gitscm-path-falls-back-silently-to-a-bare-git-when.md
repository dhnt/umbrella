---
id: db9753915f2a
kind: task
title: gitscm.Path falls back silently to a bare 'git' when it cannot ensure one
seq: 3670
status: todo
priority: p3
created: 2026-12-05T08:04:49.546757Z
---

Found in Sprint 794 (2026-12-05). yoke external/gitscm/gitscm.go Path(): when Ensure() fails (on Unix: no git on PATH), Path() returns the bare name 'git', so callers run a command that cannot exist and fail later with an unrelated error. It should fail with the cause and the fix (errors-say-how-to-fix rule). Small change to working code in Sprint 789/791's area; not done in Sprint 794.
