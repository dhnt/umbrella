---
id: 03038fdc0a96
kind: task
title: '803 Step 2 item 2: co-owners can approve a shaped app (an approve audience beside edit and shape); style rows family, friends and classmates are red'
seq: 3794
status: done
priority: p1
created: 2026-12-08T02:11:21.201456Z
assignee: claude-opus5.5
sprint: 803
sprint_id: 063b166d-6a9a-5f7e-b17d-82aa99782315
sprint_title: 'Team space: A/O/C for any team style'
closed: 2026-12-08T05:55:02.625942Z
closed_by: claude-opus5.5
---

Plan: docs/sprint-803-master-execution-plan.md, Step 2 item 2, filed because Step 1 showed it red.

**Evidence.** agent-bench `76f721a` (run agent-bench#1) applies each T1 style preset in the Riverside Bikes pack:
- `business` passes;
- `family`, `friends` and `classmates` stop at T1's approval check, before sharing.

**Root cause (recorded by the run, consistent with the plan's inspection).** The shape service has one owner per app. Nothing grants approval authority to an audience, and T1 has no verb to appoint co-approvers. The owner's ruling says co-owners have equal authority.

**Likely fix, from the plan:** an `approve` audience in the app's `shaped.json` beside `edit` and `shape`. It is read by the same scope check (`Scopes().AdmitsMember`) that gates `shape`, and the owner-only approve and undo path in the site MCP accepts a member admitted by it. The T1 recipe's styles then fill it.

**Acceptance:** the three red style rows turn green in the pack's style target; a non-co-owner member is still refused approve and undo, with cause and fix; existing rows stay green by name. Discuss scope with the owner before building, because it changes who can approve.

## Owner decision and build, 2026-12-07

Owner: "chain of command and member role/permission scope … or co-owner, whichever is easier". The scope is the easier route: an `approve` audience beside `edit` and `shape`, with approve including shape and shape including edit. Part 1 is yoke run #48, merged at `f196c642` and reviewed by the manager; pkg/shape and pkg/webconsole pass. Part 2 is run #50: approve-scope members approve, reject and undo through the shape service, which today admits only the activation principal. Then bashy: `shape scope set approve`, the site MCP's approve/undo gate, and team-space `style` filling the approve audience from the preset's approver.

## Built and verified, 2026-12-07 (manager)

- **yoke:** `f196c642` (the approve scope) and `cc6df5b4` (approve-scope members approve, reject and undo through the shape service; activation stays on the owner's line, and the decision log records the actor).
- **bashy:** `963ec548`. This adds `shape scope set|ls|rm approve` and opens the site MCP's shape_approve and shape_undo to approve-scope members; others are refused, and the refusal names `bashy shape scope set approve`. The team-space style maps approvers: owner → none, parents → TEAM-parents, everyone → the shape audience. The manager's review fix kept the classmates teacher out of approve.
- **Tests:** pkg/shape (TestApproveScopeDecisionsOnOwnerLine), pkg/webconsole and team-space pass.
- **Style rows:** the agent-bench style rows were re-run with the real verbs (bashy ea28aa4c, temporary homes). All four complete, and `shape scope ls` shows the expected groups; README updated in agent-bench `0a4801b`.
