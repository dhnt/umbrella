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

Widened 2026-11-30 (owner discussion on agent self-decision-making). The inventory covers every kind of decision the fleet meets, not only the five above. Categories found in the fleet's own records: authority (approval routing, spending caps, credentials and identity, permission growth, off-limits targets, seat and lease, agent level, guard override, shared-resource take-over); conventions (tool choice, core vs custom command, dependency policy, shared-checkout hygiene, attribution, naming, honesty of claims); knowledge (check the source first, ask a peer, research, keep what was learned, independent review); engineering judgment (venue, cause before fix, scope, planning depth, splitting work, approach, how much testing, cost of checking, accepting work, generic vs one-off fix); risk, time and services (undo and damage, release go and timing, time box, quiet hours, priority, stopping work, which worker or vendor, usage-limit ladder, peer collisions, draft vs final, waiting vs acting). For each: the question, who decides, and the rule or source that lets an agent decide alone.
Design rules to apply: (1) asking rule: a question goes to a person only if they surely can answer it, only they have the answer, it is in their own plain terms, and it stands on its own (no internal names they have not seen); (2) routes rule: when every option delivers the result and they differ only in time, tokens or dollars, the agent picks the cheapest itself; (3) every answer a person gives is offered back as a rule (kb page, budget file, guard, scope test) so it is not asked twice. Question routing, the asking-rule check, decision events and answers-become-rules are tracked in Sprint 762 (agent self-decision-making); this spike consumes its decision inventory (762 D4).
