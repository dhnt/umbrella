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

Owner-approved amendment, 2026-11-30 (form s764-c3-amendments, applied as written). Shared contract (Sprint 764 C3; docs/agentic-constructs.md sections 5 and 8). The design this spike writes follows these rules. (1) Typed result: a choice question returns an enum member, a yes/no question a boolean, a score an ordered level. (2) Exit status: yes is 0, no is 1, unsure is 6 (the existing yield status), so `if bashy decide ...; then` works in plain Bash. (3) Unsure follows the one who-to-ask order of Sprint 762 D1: a recorded rule, the local model, an agent, then a person. A decision point defines no fallback of its own; the "below-threshold behaviour" column of the inventory records only where a point needs something stricter. (4) The bar for acting without asking is set by the owner for the run, with the other limits; a decision point may only make it stricter. Each bar the owner sets is recorded as a training row (N5). (5) The route is open to scripts, not only to bashy's own decision points. (6) A decision chooses among actions inside the envelope and never widens it. Sequencing: starts after nanopipe Sprint 759 D3 (the evaluation report), which gives the measured accuracy.

MVP, 2026-11-30 (owner: keep only what Sprint 762 needs). This story supplies the "local model" step of Sprint 762 D1's who-to-ask order. (1) The decision inventory is not redone here: it is Sprint 762 D4's page, and this spike reads it. The widened list above is input to D4, not work for this story. (2) Output: the design of the one route (`bashy decide`) to the shared contract above, and one filed MVP story for a single decision point, chosen from D4's page as the one with the most recorded outcomes. (3) Not in MVP: every other decision point, and any provider other than the local decider.
Decision inventory (Sprint 762 D4): bashy/kb/defaults/pages/should-i-ask-or-decide-alone-who-decides-each-question-an-agen.md — read it with `bashy kb search "should I ask"`.
