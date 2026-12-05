---
id: 9ec0ceba9978
kind: task
title: 'R6j: director forwarding after Sprint 791''s route-field change (ForwardNeed recognises chain requests by RequestRoute)'
seq: 3660
status: done
priority: p1
created: 2026-12-05T06:48:22.687362Z
assignee: codex-gpt6-astra
sprint: 794
sprint_id: c6c603c6-6f3e-5660-9443-ccf80abfb72e
sprint_title: 'Riverside Bikes: shaping with three real agents from public specs, and a genie-driven workflow gate'
closed: 2026-12-05T06:58:03.449596Z
closed_by: claude-opus5.5
---

Base: yoke origin/s794-r6-rebased (5a145655): the director chain (R6d..R6i) rebased cleanly onto yoke main c5cf6343. On that base five director tests fail with 'did not forward': TestDirectorRequestPolicyTable, TestDirectorInformationAndDelegation, TestDirectorDecisionOutcomes, TestDirectorForwardsRiskTaggedRequestWithoutModelCall, TestDirectorStewardWithoutDelegationForwardsWithoutModelCall. All pass at the old base (ad77776c).
Root cause (manager): Sprint 791's 86a039c4 stopped storing Route="chain" (pkg/ask/need.go: 'a chain-routed request is one with a RequestRoute, and Route keeps its original meaning'). ask.ForwardNeed (pkg/ask/climb.go, added by R6d) still returns early when n.Route != RouteChain, so it now never climbs.
Fix at the root: in ForwardNeed, recognise a chain-routed request by RequestRoute != nil (as Sprint 791's code now does), not by Route. ForwardNeed must still only climb, never decide (Sprint 791's condition). Change nothing else in pkg/ask, pkg/team or pkg/principal; no director.go change unless a test proves it necessary (say so).
Done when yoke go test ./pkg/meet ./pkg/ask ./pkg/team ./pkg/principal passes with agent identity cleared from the environment (unset BASHY_AGENT, BASHY_INSTANCE, BASHY_PRINCIPAL and harness markers). Commit on top of 5a145655; do not push; do not touch umbrella pins or kb. Go only.

## Sprint 791, 2026-12-05: one addition

After ForwardNeed moves the request, call n.syncLegacyRoute(), as ClimbPending
in climb.go does, so need.route and need.delegate stay true for readers. Keep
it climb-only. Add an assertion that after a director forward the request's
route/delegate fields match what ClimbPending would have left.
