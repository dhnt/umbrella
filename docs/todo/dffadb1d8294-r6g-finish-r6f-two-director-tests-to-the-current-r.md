---
id: dffadb1d8294
kind: task
title: 'R6g: finish R6f (two director tests to the current rulings) and rebase R6''s bashy half'
seq: 3655
status: todo
priority: p1
created: 2026-12-05T05:44:41.540312Z
sprint: 794
sprint_id: c6c603c6-6f3e-5660-9443-ccf80abfb72e
sprint_title: 'Riverside Bikes: shaping with three real agents from public specs, and a genie-driven workflow gate'
---

R6f (652ea67f) delivered yoke b6283c47 on branch origin/s794-r6f-info (on R6e a6549b11, R6d a9a87614, yoke ad77776c) but its own verify fails in yoke pkg/meet, introduced by R6f (both pass at a6549b11):
1. TestDirectorDecisionOutcomes/information expects 0 model calls for an information need: that is the superseded ruling. Update it to the current one: an untagged information need under the owner's delegation is answered (model_calls 1, recorded allow with the answer as reason, by the identity, on behalf of the owner, via delegate); without the delegation it is forwarded with no model call.
2. TestDirectorRefusesNonStewardBeforeModelCall expects an error for a caller without authority. Current ruling: the director never tries and fails; it forwards up with a note and makes no model call. Update the test to assert the forward, the note, and model_calls 0. Keep its name meaningful (rename if needed).
Change no other test; change no code in pkg/ask or pkg/team; change director.go only if a test shows a real defect, and say so.
3. bashy: rebase R6's bashy commits (branch origin/s794-r6e-verdict, 445c8cd4) onto bashy origin/main (the manager names the head at assignment; 001a09c2 or later), resolve conflicts at the root, and run bashy go test ./internal/agentos -run 'Director|Steward' against this yoke via the workspace go.work.
Done when yoke go test ./pkg/meet ./pkg/ask ./pkg/team passes and the bashy director/steward tests pass. Commit in yoke (on top of b6283c47) and bashy; do not push; do not touch umbrella pins or kb. Go only.
