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
sprint_title: 'Agent self-decision-making: agents decide what they can, ask the right party, and bring people only what is theirs'
---

Owner, 2026-11-30: choosing who to ask is itself a decision bashy should make, for agents as well as people; bashy is built for agents and most questions travel between agents. Before asking, an agent checks in order: (1) itself - its own bashy tools and records (kb search, ledgers, todo and sprint history, quota and price state, the code); (2) peers - live agents on the same sprint, the same host (outpost) or the same satellite; (3) research - web, GitHub, papers, vendor docs; (4) up the chain only for authority or when experts disagree - sprint manager, host steward, the account's personal assistant, then the person. Each question to a person must pass the asking rule (they surely can answer, only they have the answer, plain terms, self-contained); a question to an agent is structured and carries its context. When every option delivers the result and they differ only in cost, the agent decides without asking. Does not wait for nanopipe: rules and existing verbs first; N3's local decider can rank sources later. Output: design note + one MVP (a Bash# custom command, e.g. bashy ask-route, that returns the chosen source and the reason, and refuses to send a person a question that fails the asking rule, with a logged override). Rules: bashy is all you need; new verbs are default Bash# custom commands, never core Go; every guard keeps an explicit, logged override; start on current heads; root cause before any fix. Commit trailers Sprint: #762, Story: #<seq>, Story-ID: <id>, Agent: <your agent name>. Public repo: no host names, addresses, home paths, personal names, account ids or credentials.
