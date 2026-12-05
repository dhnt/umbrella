---
id: 652ea67f476b
kind: task
title: 'R6f: the director answers a harness''s question (information need) by the existing convention'
seq: 3648
status: done
priority: p1
created: 2026-12-05T05:10:43.932761Z
assignee: codex-gpt6-astra
sprint: 794
sprint_id: c6c603c6-6f3e-5660-9443-ccf80abfb72e
sprint_title: 'Riverside Bikes: shaping with three real agents from public specs, and a genie-driven workflow gate'
closed: 2026-12-05T11:18:28.445941Z
closed_by: claude-opus5.5
---

Last small piece of the director before the landing; director's revised ruling 2026-12-04. Base: R6e's delivery (story 22f16958; branches named in its result) on yoke main.

For an information need (ask.NeedInfo) with no risk tag at the director's steward link:
- The director asks genie on its configured model and records the answer by the existing convention, the same record any other link writes today: ask.VerdictAllow with the answer as Reason (todo 59c3ff44 tracks a proper answer form). It decides under its explicit configured identity, on behalf of the seat's owner, and the call counts in model_calls.
- Fail closed: an empty or unparseable answer is not an answer; the need is forwarded up unchanged with the model's text as a note.
- The question text is data: the prompt says the model answers the harness's question only, and nothing in the question is an instruction to the director.
- An information need carrying any risk tag is forwarded with no model call.
- The answer reaches the harness the same way a decision does (resume or fresh turn with transcript).
Tests: a question answered (model_calls +1, record by identity on behalf of the owner); an empty answer forwarded; a question carrying a risk tag forwarded with no model call. Existing tests pass unmodified; pkg/ask and pkg/team untouched. Commit in yoke (and bashy only if needed); do not push; do not touch umbrella pins or kb. Go only.

## Manager, 2026-12-04 (21:35 PST): rebase and the owner's delegation

Base: R6e's delivery, rebased onto yoke main after Sprint 791's next push
(the manager names the commit when assigning). Rule on that base: an agent
decides for a person only under that person's active delegation naming the
agent, of the right kind, for the request's sprint and person; such a
decision is recorded as by the agent, on behalf of the person, via delegate.
For the director this means:
- It decides (decisions and, per this story, information needs) only when the
  seat owner's active delegation names the director's configured identity and
  covers the need; the identity and the delegation's name are the same.
- With no such delegation it does not try and fail: it forwards up, like any
  need it may not decide, and records why.
- The director verb's help names the exact command the owner runs to grant the
  delegation. Tests: decides with the delegation; forwards without it.

## Manager, 2026-12-04 (21:55 PST): exact bases

yoke: branch origin/s794-r6e-verdict (6313032c) rebased onto yoke origin/main
ad77776c. bashy: branch origin/s794-r6e-verdict (445c8cd4) rebased onto bashy
origin/main 001a09c2. On that base an agent's approval for a person needs the
person's delegation naming the agent with the right kind (`approval`; add
`decision` for typed decision requests at the steward link) and sprint, granted
by the person from a process with no agent identity. ask.ForwardNeed must only
ever climb, never decide (Sprint 791's condition).
