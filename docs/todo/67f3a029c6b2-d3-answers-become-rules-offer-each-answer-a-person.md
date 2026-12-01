---
id: 67f3a029c6b2
kind: feature
title: 'D3: answers become rules - offer each answer a person gives back as a rule so it is not asked twice'
seq: 3369
status: done
priority: p2
labels:
    - bashy
created: 2026-11-30T17:14:09.868238Z
assignee: claude-fable5.1
sprint: 762
sprint_id: a440cdaf-aa82-59dc-900c-6d9f27a5821c
sprint_title: 'Agent self-decision-making and autonomy: agents decide what they can, work inside owner-set limits, and bring people only what is theirs'
closed: 2026-12-01T02:16:53.498842Z
closed_by: claude-opus5.5
---

Fleet records show most owner corrections were on technical choices; once a ruling was written down (kb page, memory rule, budget file, guard), agents applied it alone. Today that write-down is manual. Deliver: after a person answers a question (approval, ask, sprint ruling), bashy proposes where the answer belongs (kb rule, budget or cap, guard with logged override, scope test, naming glossary) and drafts it for the person to accept with one action; accepted rules are found by the D1 route before anyone is asked again. Acceptance: a fake-run test where the same question is asked twice and the second is answered from the recorded rule without reaching the person. Spec: docs/sprint-762-agent-self-decision-making.md (Sprint 762, backlog: owner review before start). Rules: bashy is all you need; new verbs are default Bash# custom commands, never core Go; every guard keeps an explicit, logged override; start every story on current heads (CLAUDE.md); root cause before any fix. Commit trailers Sprint: #762, Story: #<seq>, Story-ID: <id>, Agent: <your agent name>. Public repo: no host names, addresses, home paths, personal names, account ids or credentials.

MVP, 2026-11-30 (owner: descope). One destination, not five: an accepted answer becomes a kb rule that the D1 route finds. Budget or cap files, guards, scope tests and the naming glossary are not in MVP. The answer is also kept as a labelled row in the D2 record (owner, 2026-11-30: a person's answer is training data). Acceptance unchanged: the same question asked twice reaches the person once.

Conductor brief, wave 2, 2026-12-01 (plan: docs/sprint-762-master-execution-plan.md). Read docs/autonomy-design.md (D5, merged) first; its section 5 is the decision-record schema and D2 (merged: yoke af0d22f4, bashy d03f3d54) implements it in yoke/pkg/decision (decision.Append, decision.KeyOf), file decisions/decisions.jsonl under the bashy home. Write your rows only through that package. Producer first and PUSH it yourself: commit in yoke/bashy, rebase on origin default, push to origin main, then bump the consumer pin (bashy go.mod for yoke; umbrella gitlinks) and commit those in the umbrella workspace; the conductor's merge fails on an unpushed submodule commit. Focused unit tests only on your own packages; no full suites, no sealed gate (wave 4 runs it once). Commit trailers Sprint: #762, Story: #<seq>, Story-ID: <id>, Agent: <your agent name>.

D3 (after D1 merged): when a person answers (approval decided through the queue, or an `answer` given to ask-route), bashy drafts a kb rule at D1's location (rule_key = the question key) and the person accepts it with one action (e.g. `bashy ask-route accept-rule <key>` or `bashy kb validate`). The answer is also an `answer` row with labelled=true. Acceptance: fake-run test: the same question asked twice reaches the person once; the second is answered from the rule (route row choice=rule).
