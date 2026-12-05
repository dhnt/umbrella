---
id: f3e08b0d6b9f
kind: task
title: 'R6d: the director''s chain link without changing anyone else''s delegation'
seq: 3644
status: done
priority: p1
created: 2026-12-05T04:53:32.397476Z
assignee: codex-gpt5.6-sol
sprint: 794
sprint_id: c6c603c6-6f3e-5660-9443-ccf80abfb72e
sprint_title: 'Riverside Bikes: shaping with three real agents from public specs, and a genie-driven workflow gate'
closed: 2026-12-05T05:35:30.340556Z
closed_by: claude-opus5.5
---

Rework of R6c (d90bc988); read R6's story (55f6ace1ef7e) and R6c's. R6c's delivery is on branches s794-r6c-chain (yoke 60ad8874, bashy 5a3133fe). It was NOT accepted: to make the director's default narrow it changed what every delegation covers, in Sprint 791's authorisation code (yoke pkg/ask/need.go Delegation.covers and pkg/team/route.go Link.covers).

Base: yoke origin/main (bc8bf0b0: R6 + R6b + Sprint 791 K1 to K5). Bring R6c's director work onto it: cherry-pick or redo 60ad8874's pkg/meet/director.go and director_test.go and ask.CanDecideNeed. bashy: start from origin/s794-r6c-chain (5a3133fe) rebased onto bashy origin/main (f43f2611). Build the pair with the workspace go.work and the provisioned go.

Do:
1. Revert both global changes: Delegation.covers in pkg/ask/need.go and Link.covers in pkg/team/route.go are exactly as on yoke main. Keep ask.CanDecideNeed.
2. Enforce the narrow default inside the director only: it answers only needs with no risk tag (information requests and plain decisions) within its delegation, and forwards everything else unchanged up the chain.
3. Use K3 to K5: give the harness team.BlockingQuestionLine with its task (by referencing the constant), and use NeedSpec.At if the director raises a request on a harness's behalf. team.CallerChainInfo where the caller's chain is needed; --from ROLE where a role must be named.
4. Model calls: answering uses genie on the director's configured model and increments model_calls; dispatch and forwarding make none.

Tests (the existing approval, steward and team tests must pass UNMODIFIED; restore any you touch):
- an ordinary seat's delegation that covered an untagged or ordinary-tagged need before still covers it (pins the old behaviour);
- the director answers an untagged need within its delegation (model_calls 1) and forwards a tagged need unchanged (model_calls 0);
- a non-steward caller is refused by K2's rule.

Commit in yoke (a branch off main) and bashy; do not push; do not touch umbrella pins or kb. Go only.
