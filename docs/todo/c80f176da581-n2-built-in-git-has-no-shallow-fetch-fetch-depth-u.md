---
id: c80f176da581
kind: bug
title: 'N2: built-in git has no shallow fetch (fetch --depth: unknown flag)'
seq: 901
status: todo
priority: p2
labels:
    - bashy
    - nanopipe
created: 2026-11-30T04:15:54.751903Z
---

Seen 2026-11-29 by the nanopipe cloud runner on a fresh Linux instance (bashy rc.41): `git fetch -q --depth 1 origin <sha>` -> "unknown flag: --depth". Reproduced on the dev box under bashy. Workaround in nanopipe: git --external=true. Fix: support --depth for fetch/clone in the built-in git, or refuse with a message naming git --external=true. Regression test. Record the root cause first.
Spec: docs/sprint-760-master-execution-plan.md (Sprint 760, backlog: owner review before start). Rules: bashy is all you need; new verbs are default Bash# custom commands, never core Go; every guard keeps an explicit, logged override; start every story on current heads (CLAUDE.md); root cause before any fix. Commit trailers Sprint: #760, Story: #<seq>, Story-ID: <id>, Agent: <your agent name>. Public repo: no host names, addresses, home paths, personal names, account ids or credentials.

Taken off Sprint 760 on 2026-11-30 (owner: keep only what Sprint 762 needs). Not cancelled: it stays an open item with no sprint, and nothing in it changed. A standalone bug in the built-in git, unrelated to decisions.
