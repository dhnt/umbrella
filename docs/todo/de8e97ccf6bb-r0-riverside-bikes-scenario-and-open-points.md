---
id: de8e97ccf6bb
kind: spike
title: 'R0: Riverside Bikes scenario and open points'
seq: 3625
status: done
priority: p0
labels:
    - showcase
created: 2026-12-05T01:47:49.539822Z
assignee: claude-opus5.5
sprint: 794
sprint_id: c6c603c6-6f3e-5660-9443-ccf80abfb72e
sprint_title: 'Riverside Bikes: shaping with three real agents from public specs, and a genie-driven workflow gate'
closed: 2026-12-05T02:51:26.205051Z
closed_by: claude-opus5.5
---

Read docs/sprint-794-master-execution-plan.md first, starting with its last section, 'State and handoff'. Where an older section of the plan differs from this story, this story holds.

Purpose: settle what is still open so the other stories can start, and write the scenario everything else is built from.

Already decided by the owner on 2026-12-04, do not reopen:
- The repository is github.com/dhnt/riverside-bikes (public, MIT). Specs in `spec/`, the reference build on `main`, one branch per run under `runs/`, results in `results/`. agent-bench keeps only a thin pack pointing at its specs at a pinned commit.
- The stack of the first series is a Go server with a TypeScript frontend and a Bash# launcher. The rule that new code is Go is for bashy, not for this app.
- Two lanes: real agents (a release-train gate) and genie on a controlled model (every change).
- Seats for the real run: owner on muse, admin on the OpenAI agent, contractor on claude; the showcase video's mapping is a second row.
- Genie is each seat's director, in the chain of command, and that is the production configuration of a circle.

To do:
1. Write the Riverside Bikes scenario, fresh and public, not copied from the private storyboard: the shop, what the app does (hours and shop details; bikes for sale and for hire with prices; a service menu; a repair and tune-up booking form; a staff view of bookings with a status; staff editing of stock and prices), who asks (admin), who builds and shapes (contractor), who approves (owner), and the one visible change the admin asks for.
2. Reconcile the meaning of A: docs/shapeware-workflow-standard.md says account member; the chain-of-command plan, the showcase and the owner say admin. Make the standard say admin, with a line on what changed.
3. Bring these to the owner as go or no-go, each with the recommended answer:
   - Run host for the real lane (recommended: the dev box for this lane only, since the agents are signed in there and no credential moves).
   - Minimum band per seat (recommended: L3 for all three).
   - K, the number of runs per verdict (recommended: 3).
   - Whether a series of runs pins one specs version and one bashy version (recommended: yes).
   - Whether R6, the director, stays in this sprint or becomes its own small sprint first (recommended: stays).
4. Confirm at current source what the plan's 'What exists' section says, and correct it where the code has moved.

Acceptance: a Scenario section added to the plan; the five answers recorded on the sprint card; the workflow standard reconciled; R1 to R6 confirmed, cut or merged, with reasons.

## Owner note, 2026-12-04: a starter

Riverside Bikes is a starter app: a real, simple online shop a small business could take and shape. Settle the starter's line in the scenario and bring it to the owner. Proposed: a catalogue of bikes and parts with prices and stock; a basket and an order that is placed and then paid in the shop or on collection; the repair and tune-up booking; a staff view of orders and bookings; staff editing of stock and prices. Not in the starter: taking payment online (a payment provider, money and credentials), accounts for customers, delivery. Keep the lanes and the director free of anything that names Riverside Bikes, so the second starter (todo db0e4553e698) is data, not a second harness.

## Owner, 2026-12-04: the five points in item 3 are the manager's

The owner leaves the five points in item 3 above (run host, minimum band, K, series pinning, whether R6 stays) to the sprint manager's best judgement. Do not bring them to the owner. Decide each, record the decision and its reason on the sprint card, and revise on evidence if needed. The recommendations stand as the starting point. What still goes to the owner here: the starter's line, and later the spec review in R1.

## Admin files and the store, 2026-12-04

Owner detail, 2026-12-04 (plan, last section): the scenario starts from an email request and a price sheet already saved on the admin's outpost. Write both as fake fixture files for `spec/examples/`. Proposed flow to confirm: the admin's agent reads them locally and asks the contractor in `bashy chat` for a price import in the staff view, sending the column names and two sample rows (a message is limited to 1024 bytes; the sheet's data never goes to the contractor); the owner approves the shaped change; the admin loads the sheet through the app; the live page showing the new prices ends the headline time. Also bring to the owner the one open point there: the circle's store for the real run (recommended: a private repository, with a scrubbed copy of the conversation published into the public repository after each run).

## Request and price sheet in the repository, 2026-12-04

Owner, 2026-12-04, replacing the placement step in the note above: the email request and the price sheet are files in dhnt/riverside-bikes itself (proposed: `scenario/admin/`, marked as fake data). The admin's agent reads them from its clone and gives the contractor the sheet's path; no sample rows go in the message. The contractor can read the whole sheet, which is fine for fake data; the README says in one line that a real shop's sheet would stay on the admin's machine. The store for the conversation is still open for the owner.
