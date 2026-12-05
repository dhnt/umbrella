---
id: 703ea996bde3
kind: task
title: 'R2h: the gate proves the genie approval rests on the owner''s delegation (approval negative restored; director-delegation negative isolated)'
seq: 3674
status: done
priority: p1
created: 2026-12-05T09:27:16.789734Z
assignee: codex-gpt6-astra
sprint: 794
sprint_id: c6c603c6-6f3e-5660-9443-ccf80abfb72e
sprint_title: 'Riverside Bikes: shaping with three real agents from public specs, and a genie-driven workflow gate'
closed: 2026-12-05T11:20:03.293045Z
closed_by: claude-opus5.5
---

Container run at bashy s794-land 6ba551c8 / yoke d3c3531b (manager, 2026-12-05): main workflow PASS (all landing cases incl. approval_by_genie with its record by=owner-genie via=delegate on_behalf_of=owner-c; answering OFF, 0 model calls for the question); start-cap FAIL at dispatch_zero_model; no-approval FAIL at after_change; no-delegation unexpectedly PASSED, so the launcher stopped before no-identity and the answering-on workflow.
Root cause: R2g retargeted 'no-delegation' to the contractor seat's delegation to its director (answering path); the manager's isolation (8f9a97e3) moved harness_question_answering_on out of the main and negative workflows, so that mutation has nothing to fail. It also dropped R2c's approval-delegation negative, so the gate no longer proves that genie's approval for the owner rests on the owner's explicit delegation (the name owner-genie is also the contractor seat's director identity, so the record alone cannot show it).
Fix (gate only; approval_test.go's approval steps unchanged; any new mutation is a separate branch):
1. Negative 'no-owner-delegation' (main-workflow mutation): the owner (seat c, as the person, no agent identity) does NOT grant (or revokes) the approval delegation to the owner's genie before approval_by_genie; genie's attempt is refused with the cause and fix, nothing is approved, and the gate FAILS at approval_by_genie and nowhere earlier. TestNegatives requires exactly that case.
2. The director-delegation negative (today's 'no-delegation') runs inside the isolated answering-on container workflow and must fail at harness_question_answering_on; it is reported with answering-on (opt-in), not in the landing verdict. Rename it 'answering-no-delegation'.
3. Evidence records, for approval_by_genie, the delegation it matched: who granted it (person), to whom (agent name), kinds, sprints (from 'bashy approve delegate --json' or the approval record), so a reader sees it is the owner's delegation to the owner's genie.
Base: bashy origin/s794-land (6ba551c8) with yoke origin/s794-land (d3c3531b), umbrella workspace. Native subset must still pass. The container run is the manager's before acceptance. Commit on top of 6ba551c8; do not push; do not touch umbrella pins or kb. Go only.

## Director, 2026-12-05: two additions

4. The container launcher runs EVERY workflow regardless of earlier results and
   reports all of them; a negative that passes unexpectedly is reported as a
   failure of the gate under its own name; the overall verdict is computed at
   the end. (Within one workflow, stopping at the first failing stage is fine.)
5. For item 3, the matched delegation in the evidence must come from what the
   decision path actually used: the product's decision record, its stored
   record, or the command's output. The gate must NOT reconstruct it from the
   fixture's own knowledge. If it is available nowhere, the evidence says so
   (a small product gap to note, not to fix tonight).
