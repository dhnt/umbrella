---
id: 52e95666dc2e
kind: task
title: 'R2g: the gate''s question case follows the answering switch (off by default: forwarded; on in the test seat: answered)'
seq: 3673
status: done
priority: p1
created: 2026-12-05T08:45:07.760419Z
assignee: codex-gpt6-astra
sprint: 794
sprint_id: c6c603c6-6f3e-5660-9443-ccf80abfb72e
sprint_title: 'Riverside Bikes: shaping with three real agents from public specs, and a genie-driven workflow gate'
closed: 2026-12-05T11:20:00.63692Z
closed_by: claude-opus5.5
---

Found on the seated container gate (manager, 2026-12-05) at bashy s794-land 894d6445 / yoke s794-land d3c3531b: build ... steward_live, dispatch_zero_model PASS in the container; harness_question FAILS with model_calls question=0. Root cause: a fixture written before R6i. R6i made the director's answering a separate switch, OFF by default; with it off the director correctly forwards the harness's question up the chain with no model call. The gate (question_test.go) never sets the switch and still expects an answer.
Fix in the gate only, testing both settings:
1. harness_question (default, answering OFF, the shipped state): the harness's question is forwarded up the chain unchanged with a note; 0 model calls; the harness is not resumed with an answer.
2. harness_question_answering_on: in the contractor seat only, the fixture turns answering on with the shipped director verb ('bashy director --answering' as the seat's person), keeps the owner's delegation to the director identity, and asserts the existing expectations: answered on the controlled model, recorded by the director identity on behalf of the owner via delegate, model_calls 1, harness continues.
The product default stays OFF; no product change; approval_test.go untouched; native subset still passes; both cases are seated (container target).
Base: bashy origin/s794-land (894d6445) with yoke origin/s794-land (d3c3531b), umbrella workspace. Commit on top of 894d6445; do not push; do not touch umbrella pins or kb. Go only. The container run is the manager's before acceptance.

## Director, 2026-12-05: details

- Default OFF is the landing condition: forwarded unchanged, zero model calls,
  nothing recorded as an answer; the harness continues on its own reading or
  stops as its seat instruction says. Assert the OFF state by READING the
  director setting (bashy director --json), not by assuming it.
- Answering ON, contractor test seat only, set with the shipped verb, on the
  controlled model: keep it (the only end-to-end cover of that path). A failure
  for a product reason in the answering path is classified and recorded on
  follow-up f282dd7a and does not block the landing (answering ships off); a
  fixture reason is fixed.
- Evidence lists the two cases under separate names, and the gate's summary
  line states which state the product ships in (answering off).
