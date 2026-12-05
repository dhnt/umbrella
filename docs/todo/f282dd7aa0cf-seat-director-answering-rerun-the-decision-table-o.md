---
id: f282dd7aa0cf
kind: task
title: 'Seat director answering: rerun the decision table on Sprint 791''s next heads, then one more independent read before proposing it to the owner'
seq: 3662
status: todo
priority: p2
created: 2026-12-05T07:16:50.70772Z
---

Follow-up from Sprint 794 (director's ruling 2026-12-05). The seat director lands with answering OFF. Before answering is proposed to the owner: (1) after Sprint 791's next landing (delegation binding on the steward link), rebase the director and rerun the full director decision table (yoke pkg/meet director_policy_test.go) on those heads; (2) then a read of the answering path by the reviewer of Sprint 794's first independent read (agy gemini4-carbon). Verdicts and details stay private; the card records reviewer and verdict only. Not blocking Sprint 794's landing or real run.

Also in scope (director, 2026-12-05): which identity a child process is given:
the steward's director pass (R6k) and genie's tool shell.

## Observed 2026-12-05 (Sprint 794 container gate): answering-on fails in its own container

With answering switched on in the contractor's test seat, in its own container
(its own account scope, approval_by_genie not run), the harness's question is
never answered: the steward session is fenced off its seat during the
answering path ('the seat has moved on; standing down'), so the director pass
is cancelled; 0 model calls. Classified as a product issue in the answering
path, related to Sprint 791's follow-up on seats recorded by name only. Must be
resolved before answering is proposed to the owner. Evidence: Sprint 794's
container gate evidence at bashy 595ca163 / yoke d3c3531b.

## Observed again 2026-12-05, current main (Sprint 794 lane, run 1 of the R2k rows)

Same result at bashy 4db9c154 / yoke cd65174, in both opt-in rows
(answering-on, answering-no-delegation), at harness_question_answering_on
after about 20 s. The steward log shows the running steward fenced off the
seat while the director pass runs ("heartbeat rejected: the seat has moved
on; standing down", "director inbox pass failed: signal: killed",
"stopping (fenced: the seat was taken over)"), and the harness's question
is never asked. The launcher records it as the separate opt-in verdict
("landing verdict: PASS; answering-on (opt-in) verdict: FAIL"), as at the
s794 landing, which had the same FAIL. Not bisected. Reproduce: the starter
gate's container lane, answering-on row.
