---
id: 67f3a029c6b2
kind: feature
title: 'D3: answers become rules - offer each answer a person gives back as a rule so it is not asked twice'
seq: 3369
status: todo
priority: p2
labels:
    - bashy
created: 2026-11-30T17:14:09.868238Z
sprint: 762
sprint_id: a440cdaf-aa82-59dc-900c-6d9f27a5821c
sprint_title: 'Agent self-decision-making and autonomy: agents decide what they can, work inside owner-set limits, and bring people only what is theirs'
---

Fleet records show most owner corrections were on technical choices; once a ruling was written down (kb page, memory rule, budget file, guard), agents applied it alone. Today that write-down is manual. Deliver: after a person answers a question (approval, ask, sprint ruling), bashy proposes where the answer belongs (kb rule, budget or cap, guard with logged override, scope test, naming glossary) and drafts it for the person to accept with one action; accepted rules are found by the D1 route before anyone is asked again. Acceptance: a fake-run test where the same question is asked twice and the second is answered from the recorded rule without reaching the person. Spec: docs/sprint-762-agent-self-decision-making.md (Sprint 762, backlog: owner review before start). Rules: bashy is all you need; new verbs are default Bash# custom commands, never core Go; every guard keeps an explicit, logged override; start every story on current heads (CLAUDE.md); root cause before any fix. Commit trailers Sprint: #762, Story: #<seq>, Story-ID: <id>, Agent: <your agent name>. Public repo: no host names, addresses, home paths, personal names, account ids or credentials.

MVP, 2026-11-30 (owner: descope). One destination, not five: an accepted answer becomes a kb rule that the D1 route finds. Budget or cap files, guards, scope tests and the naming glossary are not in MVP. The answer is also kept as a labelled row in the D2 record (owner, 2026-11-30: a person's answer is training data). Acceptance unchanged: the same question asked twice reaches the person once.
