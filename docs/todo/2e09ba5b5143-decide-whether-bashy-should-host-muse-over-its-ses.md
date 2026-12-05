---
id: 2e09ba5b5143
kind: spike
title: Decide whether bashy should host Muse over its session protocol or by starting its CLI
seq: 3592
status: todo
priority: p3
created: 2026-12-04T18:58:47.219574Z
---

Moved out of Sprint 786 story M7 at the 2026-12-04 triage. The sprint's
direction is the vendor's tool as the UI with bashy behind it. This question
is the other direction (bashy hosting the vendor's agent), so it does not
belong to that sprint's acceptance. Muse 1.4.3 offers a session host over
stdio with an exported schema; today bashy starts the CLI. Decide only when
a use needs it; record the answer as a kb page.

## A use arrived, 2026-12-04

Sprint 794 (Riverside Bikes) has bashy's director start Muse, and two other vendors' agents, as workers in a seat. That is the first use that needs this answer. For that sprint: start the command line, as bashy does today, and resume a session through the agent's own resume when the director has an answer for it (story R6, 55f6ace1ef7e). Hosting over the session protocol stays undecided; revisit it if R6 finds that a blocked agent cannot be resumed reliably from its command line.

