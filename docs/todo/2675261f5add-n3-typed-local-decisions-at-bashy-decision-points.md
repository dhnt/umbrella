---
id: 2675261f5add
kind: spike
title: 'N3: typed local decisions at bashy decision points (spike)'
seq: 902
status: todo
priority: p3
labels:
    - bashy
    - nanopipe
created: 2026-11-30T04:15:55.030875Z
sprint: 760
sprint_id: b09d9004-eb2f-5410-919c-cf9321f48aa9
sprint_title: 'bashy x nanopipe: fast local decisions, run-anywhere GPU jobs, a local domain model'
---

Starts after the nanopipe Sprint 759 report and an owner go. Inventory decision points (hint shown or not, destructive or not, todo kind/priority, message routing, vendor switch after 429): current rule, question type (choice/score/yes-no), label source, below-threshold behaviour. Design one route interface (bashy decide), local decider default, any provider by choice; guards stay authoritative with a logged override. Output: design note + one filed MVP story.
Spec: docs/sprint-760-master-execution-plan.md (Sprint 760, backlog: owner review before start). Rules: bashy is all you need; new verbs are default Bash# custom commands, never core Go; every guard keeps an explicit, logged override; start every story on current heads (CLAUDE.md); root cause before any fix. Commit trailers Sprint: #760, Story: #<seq>, Story-ID: <id>, Agent: <your agent name>. Public repo: no host names, addresses, home paths, personal names, account ids or credentials.
