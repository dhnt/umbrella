---
id: a4dbd2acb0e7
kind: spike
title: 'H0: Confirm at source and settle the open points for the Shape button and the director'
seq: 3653
status: wontfix
priority: p0
labels:
    - showcase
    - shaping
created: 2026-12-05T05:38:07.189562Z
sprint: 797
sprint_id: 455dfa19-e0e1-5945-8e7b-2457d28f106d
sprint_title: Shape button, decision page and Riverside Bikes live tests (moved out of Sprint 795)
closed: 2026-12-10T16:46:37.012092Z
---

Read docs/sprint-795-master-execution-plan.md first; this story's text holds over the plan where they differ. Confirm against current code and write the findings into the plan: how shape_wish records a request today (bashy internal/agentos/mcp_site.go, yoke pkg/shape) and which behaviours must keep working (candidate for a member with the shape scope, the owner's queue for others, personal wishes with no model for a visitor with no account); where the shaping seat's configuration should live and the one verb that sets it; whether the old in-place path stays when no seat is configured, or goes; and that Riverside Bikes can be served behind the shaping layer with no change to the app (bashy examples/shaping/website template/proxy.go; kb page shaping-enable-an-existing-website). Design details are the manager's to decide under KISS and MVP; record each decision with its reason on the card. Acceptance: findings in the plan; H1 and H2 confirmed, cut or merged, with reasons. Starts only after Sprint 794's director story has landed and its gate is green.
