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

What the plumbing delivers today (read-only check, 2026-11-30): the local OTel collector has not run since about 2026-11-22 (todo a67c0b9385bb), so spans survive only in a spool of about 5 hours, almost all of them plain command runs; no decision spans exist. Approval requests are deleted once answered, so only the command and its exit code remain (the question, options and reason are lost). A switch to another model after a usage limit is not an event: the limit signal and the reaction sit in separate stores with no link. Guard allow, deny and override are not recorded. Closest to training-grade today: the review and promotion ledger, the per-run capability ledger, work-queue items and forced claim take-overs (about 2,000 labelled outcomes). The schema should cover these four gaps first: keep approval questions with their answers, emit a usage-limit switch event, emit guard decisions, and link outcomes and later reversals back to the decision.

Owner-approved amendment, 2026-11-30 (form s764-c3-amendments, applied as written). Shared contract (Sprint 764 C3; docs/agentic-constructs.md sections 5 and 8). (1) The decision span also carries the version of the model or rule that decided. (2) The recorded decisions of a run are enough to replay it: the same questions get the recorded answers and no model is called, so a script that uses a decision can be tested. (3) A person's answer is kept twice: as the answer, offered back as a rule (Sprint 762 D3), and as a labelled training row. This includes each bar the owner sets and each conflict settled up the chain of command (owner, 2026-11-30: "this decision will be train data for nanopipe").

MVP, 2026-11-30 (owner: keep only what Sprint 762 needs). (1) The record itself is Sprint 762 D2's: D2 keeps approval questions with their answers and emits the usage-limit and guard events. This story does not define a second schema. It adds only what training needs on top of D2's record: the version of the model or rule, enough to replay a run, and a person's answer kept as a labelled row. (2) Output: those additions handed to D2, and the opt-in export of scrubbed rows that N7 trains on. (3) Not in MVP: sandbox, conform and todo-triage outcomes, and any sharing off the machine. Order: with or after Sprint 762 D2, not after N3.
