---
id: 22f16958ce40
kind: task
title: 'R6e: the director decides only by a parsed verdict, as its configured identity; anything else goes up'
seq: 3646
status: done
priority: p1
created: 2026-12-05T05:08:41.815908Z
assignee: codex-gpt6-astra
sprint: 794
sprint_id: c6c603c6-6f3e-5660-9443-ccf80abfb72e
sprint_title: 'Riverside Bikes: shaping with three real agents from public specs, and a genie-driven workflow gate'
closed: 2026-12-05T05:35:38.85871Z
closed_by: claude-opus5.5
---

Follow-up to R6d (f3e08b0d), whose delivery is on branches s794-r6d-chain (yoke 754ca0be, bashy 5c484dd2). Read R6's story and R6d's. R6d is not accepted for two defects in the director's answer path (yoke pkg/meet/director.go): every answer is recorded as allow with the model's text as the reason, and the decision's acting identity is not set explicitly.

Base: yoke origin/main (includes af79a6a5); bring R6d's yoke commit onto it. bashy: s794-r6d-chain rebased onto bashy origin/main. Build the pair with the workspace go.work and the provisioned go. Do not change pkg/ask or pkg/team (Sprint 791's area); ask.ForwardNeed from R6d stays as is unless Sprint 791 objects.

1. Verdict, fail closed. The model's answer is structured: allow or deny plus a reason (for example one JSON object). Only a parsed allow can reach ask.VerdictAllow; only a parsed deny reaches VerdictDeny. An answer that is missing, empty, unparseable, neither allow nor deny, or hedged is not a decision: the director decides nothing and forwards the need up the chain unchanged, with the model's text attached as a note. Tests: allow, deny, unparseable, empty; and a test that no other path reaches an allow.
2. Identity. The director decides as its configured agent identity (a field of the director configuration, set with the director verb), on behalf of the seat's owner (Decision.OnBehalfOf). With no identity configured it refuses to decide and forwards up. Tests for both.
3. Information requests. ask.Decision records only allow or deny, so an answer to a question cannot be recorded as anything but an approval. Until Sprint 791 adds an answer form, the director decides only decision needs and forwards information needs up unchanged, making no model call for them. Test it.
4. model_calls counts each model call; forwarding without a call adds none.

Existing tests pass unmodified. Commit in yoke (a branch off main) and bashy; do not push; do not touch umbrella pins or kb. Go only.
