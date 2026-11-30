---
id: 37a7e97b0ffd
kind: spike
title: 'N5: opt-in, local-only usage data for training (design)'
seq: 904
status: todo
priority: p3
labels:
    - bashy
    - nanopipe
created: 2026-11-30T04:15:55.579193Z
sprint: 760
sprint_id: b09d9004-eb2f-5410-919c-cf9321f48aa9
sprint_title: 'bashy x nanopipe: fast local decisions, run-anywhere GPU jobs, a local domain model'
---

After N3. Design an opt-in local export of labelled outcomes bashy already sees (hint followed, guard override, sandbox pass/fail, conform verdict, final todo triage): schema, scrubbing (no paths, hosts, names, secrets), nothing sent by default, every row readable before sharing. Output: design note + schema.
Spec: docs/sprint-760-master-execution-plan.md (Sprint 760, backlog: owner review before start). Rules: bashy is all you need; new verbs are default Bash# custom commands, never core Go; every guard keeps an explicit, logged override; start every story on current heads (CLAUDE.md); root cause before any fix. Commit trailers Sprint: #760, Story: #<seq>, Story-ID: <id>, Agent: <your agent name>. Public repo: no host names, addresses, home paths, personal names, account ids or credentials.

Owner, 2026-11-29: OTel traces are the primary training source. "otel is the best training data for the locally running agent, the feedback loop not possible to the commercially trained models. their data is generic, bashy is local/specific." The schema must make traces trainable. A decision span records the question, the options, the choice, the confidence and the model or rule that decided. The outcome links back to it by trace id (success, failure, the user's correction or override). Check first what the OTel plumbing (Sprints 590 and 611) delivers today.
