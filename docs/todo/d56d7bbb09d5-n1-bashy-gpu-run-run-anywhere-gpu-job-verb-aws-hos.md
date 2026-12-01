---
id: d56d7bbb09d5
kind: feature
title: 'N1: bashy gpu run - run-anywhere GPU job verb (aws, host)'
seq: 900
status: todo
priority: p2
labels:
    - bashy
    - nanopipe
created: 2026-11-30T04:15:54.466839Z
---

Generalise nanopipe tools/cloud/pass1.bsh and tools/gpu-host/*.bsh (public, github.com/dhnt/nanopipe) into a default Bash# custom command. aws venue: one tagged instance, spend stop checked every N minutes, budget alarm before launch, instance-side deadline (shutdown = terminate), artifact sync <= 30 min, build/model caches in the private prefix, zone retry on InsufficientInstanceCapacity, --dry-run (DryRunOperation, no spend). host venue: bashy claim, run, release. The job is a script + env; the verb is job-agnostic. Tests against a fake cloud CLI on PATH. Acceptance: nanopipe pass-1 runs through the verb with no behaviour change. Depends on: nothing.
Spec: docs/sprint-760-master-execution-plan.md (Sprint 760, backlog: owner review before start). Rules: bashy is all you need; new verbs are default Bash# custom commands, never core Go; every guard keeps an explicit, logged override; start every story on current heads (CLAUDE.md); root cause before any fix. Commit trailers Sprint: #760, Story: #<seq>, Story-ID: <id>, Agent: <your agent name>. Public repo: no host names, addresses, home paths, personal names, account ids or credentials.

Taken off Sprint 760 on 2026-11-30 (owner: keep only what Sprint 762 needs). Not cancelled: it stays an open item with no sprint, and nothing in it changed. Sprint 762 does not use a GPU job verb; the first step of N7 retrains the decider without one.
