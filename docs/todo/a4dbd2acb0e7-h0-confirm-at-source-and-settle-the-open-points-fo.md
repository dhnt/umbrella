---
id: a4dbd2acb0e7
kind: spike
title: 'H0: Confirm at source and settle the open points for the Shape button and the director'
seq: 3653
status: todo
priority: p0
labels:
    - showcase
    - shaping
created: 2026-12-05T05:38:07.189562Z
sprint: 795
sprint_id: 5e960a5b-3a65-51be-be6f-12329464a109
sprint_title: Shape button to the director, shown on Riverside Bikes
---

Read docs/sprint-795-master-execution-plan.md first; this story's text holds over the plan where they differ. Confirm against current code and write the findings into the plan: how shape_wish records a request today (bashy internal/agentos/mcp_site.go, yoke pkg/shape) and which behaviours must keep working (candidate for a member with the shape scope, the owner's queue for others, personal wishes with no model for a visitor with no account); where the shaping seat's configuration should live and the one verb that sets it; whether the old in-place path stays when no seat is configured, or goes; and that Riverside Bikes can be served behind the shaping layer with no change to the app (bashy examples/shaping/website template/proxy.go; kb page shaping-enable-an-existing-website). Design details are the manager's to decide under KISS and MVP; record each decision with its reason on the card. Acceptance: findings in the plan; H1 and H2 confirmed, cut or merged, with reasons. Starts only after Sprint 794's director story has landed and its gate is green.
