---
id: db0e72528f13
kind: feature
title: 'D1: who to ask - route each question to the cheapest source that surely has the answer (self, peers, research, chain of command)'
seq: 3367
status: todo
priority: p2
labels:
    - bashy
    - genie
created: 2026-11-30T17:13:19.302267Z
sprint: 762
sprint_id: a440cdaf-aa82-59dc-900c-6d9f27a5821c
sprint_title: 'Agent self-decision-making and autonomy: agents decide what they can, work inside owner-set limits, and bring people only what is theirs'
---

Owner, 2026-11-30: choosing who to ask is itself a decision bashy should make, for agents as well as people; bashy is built for agents and most questions travel between agents. Before asking, an agent checks in order: (1) itself - its own bashy tools and records (kb search, ledgers, todo and sprint history, quota and price state, the code); (2) peers - live agents on the same sprint, the same host (outpost) or the same satellite; (3) research - web, GitHub, papers, vendor docs; (4) up the chain only for authority or when experts disagree - sprint manager, host steward, the account's personal assistant, then the person. Each question to a person must pass the asking rule (they surely can answer, only they have the answer, plain terms, self-contained); a question to an agent is structured and carries its context. When every option delivers the result and they differ only in cost, the agent decides without asking. The fixed order is only the default for a novice agent (a new hire, cold start). Owner, 2026-11-30: every agent learns, and routing becomes dynamic and relevant to the time and place of the decision - which peers are live now, what this host can reach, quota and price state now, which sources answered this kind of question well before. So: (a) every routing decision is recorded as a decision event (D2): the question kind, the candidate sources, the one chosen, the cost (time, tokens, dollars) and the outcome (answered, correct, overruled); (b) the router is pluggable - the rule order is the fallback, and a learned ranker trained by nanopipe (Sprint 759 typed decisions, Sprint 760 N3/N6/N7, gated and reversible) can take over per host; (c) the asking-rule check on questions to people stays authoritative whatever the ranker says. Does not wait for nanopipe: ship the default rules and the recording first. Output: design note + one MVP (a Bash# custom command, e.g. bashy ask-route, that returns the chosen source and the reason, and refuses to send a person a question that fails the asking rule, with a logged override). Rules: bashy is all you need; new verbs are default Bash# custom commands, never core Go; every guard keeps an explicit, logged override; start on current heads; root cause before any fix. Commit trailers Sprint: #762, Story: #<seq>, Story-ID: <id>, Agent: <your agent name>. Public repo: no host names, addresses, home paths, personal names, account ids or credentials.

MVP, 2026-11-30 (owner: descope). (1) The order is the one of the shared contract (docs/agentic-constructs.md section 5): a recorded rule, the local model, an agent, then a person. In MVP the command checks recorded rules (D3) and the kb first, then names the sprint manager or the person; the local model is an empty slot that Sprint 760 N3 fills. (2) The asking-rule check on questions to a person, with its logged override, is in MVP. (3) Each routing choice is a D2 record. (4) Not in MVP: research as a source, live-peer discovery across hosts, the learned ranker, and routing that changes with time and place. Output: a short design note and the one Bash# custom command.
