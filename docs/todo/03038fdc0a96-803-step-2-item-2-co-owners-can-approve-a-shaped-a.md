---
id: 03038fdc0a96
kind: task
title: '803 Step 2 item 2: co-owners can approve a shaped app (an approve audience beside edit and shape); style rows family, friends and classmates are red'
seq: 3794
status: todo
priority: p1
created: 2026-12-08T02:11:21.201456Z
sprint: 803
sprint_id: 063b166d-6a9a-5f7e-b17d-82aa99782315
sprint_title: 'Team space: A/O/C for any team style'
---

Plan: docs/sprint-803-master-execution-plan.md, Step 2 item 2, filed because Step 1 showed it red.

**Evidence.** agent-bench `76f721a` (run agent-bench#1) applies each T1 style preset in the Riverside Bikes pack:
- `business` passes;
- `family`, `friends` and `classmates` stop at T1's approval check, before sharing.

**Root cause (recorded by the run, consistent with the plan's inspection).** The shape service has one owner per app. Nothing grants approval authority to an audience, and T1 has no verb to appoint co-approvers. The owner's ruling says co-owners have equal authority.

**Likely fix, from the plan:** an `approve` audience in the app's `shaped.json` beside `edit` and `shape`. It is read by the same scope check (`Scopes().AdmitsMember`) that gates `shape`, and the owner-only approve and undo path in the site MCP accepts a member admitted by it. The T1 recipe's styles then fill it.

**Acceptance:** the three red style rows turn green in the pack's style target; a non-co-owner member is still refused approve and undo, with cause and fix; existing rows stay green by name. Discuss scope with the owner before building, because it changes who can approve.
