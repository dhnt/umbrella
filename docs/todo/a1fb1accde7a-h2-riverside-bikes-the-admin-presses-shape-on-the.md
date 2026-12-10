---
id: a1fb1accde7a
kind: feature
title: 'H2: Riverside Bikes: the admin presses Shape on the shop page'
seq: 3654
status: wontfix
priority: p1
labels:
    - showcase
    - shaping
created: 2026-12-05T05:38:09.015539Z
sprint: 797
sprint_id: 455dfa19-e0e1-5945-8e7b-2457d28f106d
sprint_title: Shape button, decision page and Riverside Bikes live tests (moved out of Sprint 795)
closed: 2026-12-10T16:46:35.968438Z
---

Read docs/sprint-795-master-execution-plan.md first; this story's text holds over the plan where they differ. Show and test the Shape button on the poster child. Serve the Riverside Bikes reference app behind the shaping layer, so its pages carry the Shape panel with no change to the app. The signed-in admin sends the price request from the panel on the shop page; the contractor seat's director starts the harness; the change is verified and previewed; the owner approves; the live page shows the new prices. Add this as one case in the generic starter gate (bashy tests/starter-gate-e2e, starter data only, nothing named for Riverside Bikes in the gate's code), with the stand-in harness and genie on the controlled model, and add 'request made from the page' as a second request path in the real lane's seats data so a real run can use it. Publish one real run made this way beside the chat-request runs, with its time from button press to live page, to the standard the owner set for the public repository: honest, complete, nothing unfinished. Acceptance: the gate case passes on Windows, macOS and Linux with no account and nothing waiting for a person; one real run with the request made from the page is published; every failure met is classified on this story. Depends on H1 and on Sprint 794 stories R2 and R4.

## Owner direction, 2026-12-05

This story's case changes: the customer starts it, four persons (customer, admin, owner, contractor), and the change is Saturday opening as in the demo video, not the price change. Read "Owner direction, 2026-12-05" in docs/sprint-795-master-execution-plan.md; it holds over the text above. H0 decides the base version (Saturday closed) and the new contract before this story starts.

Later the same day: no real run in this story. Acceptance is the end-to-end test in sandboxes with fake accounts only (plan section "end-to-end tests only, keep it simple").
