---
id: 0b45062de0a5
kind: feature
title: 'D2: decision events - keep approval questions with their answers; record usage-limit switches and guard decisions'
seq: 3368
status: done
priority: p1
labels:
    - bashy
    - otel
created: 2026-11-30T17:14:09.599378Z
weave: 52
assignee: codex-gpt6.2-astra
sprint: 762
sprint_id: a440cdaf-aa82-59dc-900c-6d9f27a5821c
sprint_title: 'Agent self-decision-making and autonomy: agents decide what they can, work inside owner-set limits, and bring people only what is theirs'
closed: 2026-12-01T00:50:10.299462Z
closed_by: claude-opus5.5
---

Found 2026-11-30 (read-only check of local records): approval requests are deleted once answered, so only the command and its exit code remain (the question, the options and the reason are lost); a switch to another model or vendor after a usage limit is not an event (the limit signal and the reaction sit in separate stores with no link); guard allow, deny and override are not recorded at all. Deliver: one decision record (question, options, choice, reason, who decided, authority relied on, trace link) emitted at these three points, kept locally, with the outcome and any later reversal linked back. Use the schema N5 (Sprint 760, 37a7e97b0ffd) designs; if N5 has not started, define the minimal record here and hand it to N5. Acceptance: each of the three points emits a record in a fake-run test; an answered approval can be read back with its question; nothing leaves the machine. Depends on D0 for the OTel path; a local JSONL fallback is fine until D0 lands. Spec: docs/sprint-762-agent-self-decision-making.md (Sprint 762, backlog: owner review before start). Rules: bashy is all you need; new verbs are default Bash# custom commands, never core Go; every guard keeps an explicit, logged override; start every story on current heads (CLAUDE.md); root cause before any fix. Commit trailers Sprint: #762, Story: #<seq>, Story-ID: <id>, Agent: <your agent name>. Public repo: no host names, addresses, home paths, personal names, account ids or credentials.

MVP, 2026-11-30 (owner: descope). (1) Two points, not three: approval questions kept with their answers, and guard allow, deny and override. The usage-limit switch event is not in MVP. (2) Kept in a local file; the OTel path is not in MVP (D0 is off the sprint). (3) This story owns the one decision record. It includes what Sprint 760 N5 adds for training: the version of the model or rule that decided, enough to replay a run, and a person's answer kept as a labelled row. Acceptance: the two points each emit a record in a fake-run test; an answered approval can be read back with its question; nothing leaves the machine.

Conductor brief, 2026-12-01 (code inspected at bashy 48a29d8a, yoke f2b81755; plan: docs/sprint-762-master-execution-plan.md). Reuse, do not add a third store blind: (a) guard allow/deny is ALREADY written per command to the hash-chained audit log by auditHandler (bashy/internal/agentos/audit.go) when auditing is on; check auditEnabled's default and record that in Code inspected. (b) Approval decisions are ALREADY room events (yoke/pkg/ask, room.EventApproval), but the request dir holding the question and options lives only DecisionRetention = 1h (yoke/pkg/ask/approval.go:57). So the MVP is: one local JSONL decision record (under bashy's state dir) written at ask.Decide with question, options, answer, who, via, and at auditHandler for deny / allow-under-an-active-cap / override (not every command), linked to the audit record. Define all five kinds in the schema now (approval, guard, route [D1], answer [D3], level/stop [D6, D8]); wire only approval and guard. Include N5's fields: decider version (rule or model), replay inputs, labelled flag. Cross-check the schema with D5's design note (written in parallel) before submitting. Producer first: yoke commit, then bashy pin, then the umbrella gitlinks. Focused unit tests only (go test ./pkg/ask/... in yoke, ./internal/agentos/... -run <yours> in bashy); no sealed gate in this story; no builds or full suites on the dev box.

claude-opus5.5 rejected story 0b45062d: Review (conductor): one fix, then resubmit. (1) yoke pkg/ask/store.go List(): a repairApprovalRows error now aborts the whole listing, so an unwritable or corrupt decisions.jsonl breaks bashy approve list for every request. Instead: on repair error keep that request dir (skip the RemoveAll), report one line on stderr, and continue; add a test with an unwritable decisions dir showing List still returns the other requests. (2) pkg/ask/decision_record.go alreadyArchived: a malformed line must not stop the scan; skip it. (3) Export decision.KeyOf(question, options) and use it in Append, so D1's ask-route computes the same rule key. Then PUSH yourself: yoke to origin main (rebase if moved), bump bashy go.mod to it, push bashy main, bump the umbrella gitlinks in your workspace. Verify: cd yoke && go test -count=1 ./pkg/ask/... ./pkg/decision/... ; cd bashy && go test -count=1 ./internal/agentos/ -run Decision

## Code inspected

At bashy `48a29d8a`, `auditEnabled` defaults to false. An active cap is enforced even with a nil audit writer. The optional command audit already records the verdict and exit status. At yoke `f2b81755`, the room event contains the verdict and plan token. The question and options live in the request directory, which ordinary answered approvals lose after one hour.

Cross-checked with D5, sections 4.2 and 5 of `docs/autonomy-design.md`. The explicit override in D2 is redemption of the queued approval for the same session and exact argv at `@confirm` resume. A plain over-cap command still exits 126. The decision and its later execution outcome join by row ID, and the outcome carries the audit hash when auditing is enabled.

## Verification

The shared wire type and local writer are in `yoke/pkg/decision/record.go`. N5 can read `decider.version`, `replay` and `labelled` from the same JSONL rows. The local file is `decisions/decisions.jsonl` under the bashy state directory.

The yoke ask package passed. With network access denied to the test processes, the fake runs verified post-retention readback, archive retry, a linked human reversal, capped allow and deny with auditing both off and on, and an approved resume linked to its command outcome and audit hash.

Fix pass, 2026-12-01 (after the review): yoke af0d22f4 keeps approval listings available when an archive repair fails, skips malformed record lines, and exports decision.KeyOf; bashy d03f3d54 pins it. yoke go test ./pkg/ask/... ./pkg/decision/... ok; bashy go test ./internal/agentos/ -run Decision ok.
