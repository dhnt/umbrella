---
id: d0c3bb084f5b
kind: spike
title: 'D5: autonomy design - levels, envelope and safe stop mapped onto the shipped guard, confirm, approval and autopilot mechanisms'
seq: 3371
status: done
priority: p1
labels:
    - bashy
    - autopilot
created: 2026-11-30T17:40:55.558289Z
weave: 53
assignee: claude-fable5.2
sprint: 762
sprint_id: a440cdaf-aa82-59dc-900c-6d9f27a5821c
sprint_title: 'Agent self-decision-making and autonomy: agents decide what they can, work inside owner-set limits, and bring people only what is theirs'
closed: 2026-12-01T00:37:30.33303Z
resolution: fixed
closed_by: claude-fable5.2-a
---

Owner, 2026-11-30: add autonomy / autopilot as a builtin for bashy, the Bash session and Bash#, and apply it to software shaping. Write the design note from the spec section: three levels (observe, approve, auto), the envelope (effect cap, working tree, budget, done-check), the safe stop, escalation through the who-to-ask route, and the records. For each, name the shipped mechanism it reuses (effect atoms, @guard, @confirm, --what-if, exit 6 yield, the approval queue, agent permission modes, weave autopilot, shape verify/approve/undo) and the exact code point; list only what is truly new. Read the primary texts of the sources listed in the spec before relying on a detail. Settle the four open decisions in the spec with the owner in plain words (level names; whether auto may include destroy, spend, cred, priv; the bare builtin name; whether the shell engine must change, which needs an explicit go under the frozen-baseline policy). Output: design note + confirmed or corrected D6-D9. No product code. Spec: docs/sprint-762-agent-self-decision-making.md, section "Autonomy and autopilot" (Sprint 762, backlog: owner review before start). Rules: bashy is all you need; reuse the shipped mechanisms, no second effect list and no policy engine; an agent never raises its own level; every guard keeps an explicit, logged override; no change to Bash or POSIX behaviour when no level is set; start every story on current heads (CLAUDE.md); root cause before any fix; inspect the current code and record "Code inspected" here before changing anything. Commit trailers Sprint: #762, Story: #<seq>, Story-ID: <id>, Agent: <your agent name>. Public repo: no host names, addresses, home paths, personal names, account ids or credentials.

Owner decisions, 2026-11-30 (spec, section Decisions): names observe/approve/auto; high-impact atoms and unknown commands always wait for a person in the MVP; bare autopilot builtin only where agentic extensions are on, else only bashy autopilot; no shell-engine change without an explicit go. The open decisions are settled: apply them, and confirm the builtin gating in the code.

Owner-approved amendment, 2026-11-30 (form s764-c3-amendments, applied as written). Shared contract (Sprint 764 C3). The design note this story writes is the home of the contract the agentic constructs share (docs/agentic-constructs.md section 5): the type mapping, exit status 0, 1 and 6, one unsure rule, guards win, the skill signature, the skill resolution order, record and replay, and rollback. It states the rule: a decision chooses among actions inside the envelope and never widens it. It applies the owner's rulings of 2026-11-30 (same document, section 8): the interpreter itself never calls a model; every run ends when its done-check passes or its time or budget runs out, and long-lived work is started again by a schedule or trigger; two goals that disagree are settled by whoever is above both; agency is nested, and the level outside holds the budget.

MVP, 2026-11-30 (owner: descope). The note confirms or corrects D6 and D8 only. D7 (the decorator) and D9 (shaping) are off the sprint; the note says in one paragraph each how they would follow, and no more.

Conductor brief, 2026-12-01 (plan: docs/sprint-762-master-execution-plan.md). Code points to name in the note: auditHandler + advice.Cap/WithCap (bashy/internal/agentos/audit.go, decorators.go guardDecorator) for the envelope; confirmHandler, impactOf, emitConfirmYield, raiseConfirmApproval (bashy/internal/agentos/confirm.go) for high-impact operations and exit 6; ask.Raise / Decide / DecisionRetention (yoke/pkg/ask/approval.go) for the queue; weave autopilot (yoke/pkg/weave/weave_autopilot.go) for D8's later queue handoff. The note also states the decision-record schema for all five kinds (approval, guard, route, answer, level/stop) that D2 implements in parallel: agree it with D2 before either is submitted. Write it at docs/autonomy-design.md (index it in docs/INDEX.md and docs/README.md). Docs only, no product code.

Code inspected, 2026-12-01 (bashy 48a29d8a6d76, yoke f2b81755997d, sh 7a7a1b0f39fc read only, bashsharp 4e6f132f11c1, coreutils 96e079612fa5; pins in sync): wireExec and observingExecMiddlewares (bashy/internal/agentos/agentos.go); auditHandler, effectsForCtx (audit.go); Cap, WithCap, Exceeded (yoke/pkg/policy/advice/cap.go); guardDecorator (decorators.go); confirmHandler, impactOf, declaredEffects, askHumanToConfirm, raiseConfirmApproval, emitConfirmYield, resumeAnswer (confirm.go); Raise, Decide, Resolve, DecisionRetention (yoke/pkg/ask/approval.go); ApprovalHandler (yoke/pkg/acp/approval.go); dryRunHandler, dryRunOpenHandler (dryrun.go); timeoutDecorator (decorators_std.go); weave_autopilot.go; shape Verify, Approve, HostUndo; the preamble (PreambleFor, registerDefaultFuncs) and the engine builtin list (sh/interp/builtin.go). Result, 2026-12-01: docs/autonomy-design.md. No engine change is needed. Builtin gating confirmed with one condition (the preamble is applied under --posix too), so only bashy autopilot ships. D6 confirmed with five corrections and D8 with four (sections 9 and 10 of the note). Sources read in the primary texts; three spec summaries corrected (section 13). The decision-record schema was agreed with the D2 agent on 2026-12-01 (writer in yoke/pkg/decision; level and stop as two values of the fifth family; the guard override row is written on the @confirm resume).
