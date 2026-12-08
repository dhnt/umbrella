---
id: fe3533f9fe85
kind: test
title: 'T3 Team space proof: style rows in the Riverside Bikes lane and three accounts in one room'
seq: 3774
status: done
priority: p1
labels:
    - e2e
created: 2026-12-06T17:48:45.507609Z
assignee: claude-opus5.5
sprint: 803
sprint_id: 063b166d-6a9a-5f7e-b17d-82aa99782315
sprint_title: 'Team space: A/O/C for any team style'
closed: 2026-12-08T06:02:22.763361Z
closed_by: claude-opus5.5
---

Plan: docs/sprint-803-master-execution-plan.md. Behavior: add style rows beside aoc in agent-bench packs/riverside-bikes/seats.yaml with the same seats, flat roles, fake accounts, controlled model and nobody present. Extend bashy tests/circle-chat-e2e from two owners to three accounts in one room, including a member who joins late. Gate host only. A red row is a gap in generic A/O/C support: record its root cause and file it as a Step 2 story from the plan; do not patch per style. Verification: every style row and the three-account case pass with fixture-name evidence; existing rows and existing circle-chat-e2e and group-shaping-e2e cases stay green by name.

## Manager brief, 2026-12-07: two runs, then the gate host

**Run A (agent-bench):**
- Add style rows `business`, `family`, `friends` and `classmates` beside `aoc` in `packs/riverside-bikes/seats.yaml`, reusing the rehearsal bindings: controlled model, stand-in harness, nobody present.
- Flat roles per the plan's style table (`docs/sprint-803-master-execution-plan.md`): who has `edit` or `shape`, who approves, and the autonomy level. Express each as the T1 recipe's style preset (`bashy/examples/team-space`), not as new runner logic.
- If the runner must learn something to apply a style, keep it minimal and generic, and test it. If it would need a co-approver, stop that row and record it red with its root cause: that is the plan's Step 2 item 2.
- Existing rows stay byte-identical.

**Run B (bashy):**
- Extend `tests/circle-chat-e2e` from two owners to three accounts in one room, including a member who joins after the room opened.
- The plan predicts the late joiner fails: a room's roster is fixed at open, and there is no join verb. If so, record the red case with its root cause as the plan's Step 2 item 1, and do not patch it per test.
- Existing cases stay green by name; the evidence JSON records each case.

The proof runs only on the gate host's Linux lane, with fixture-name evidence; the dev box only compiles. Trailers: Sprint #803, Story-ID fe3533f9fe85.

## Gate result, 2026-12-07 (Sprint 803 manager)

- **Run A** (agent-bench `76f721a`): the style rows are in, and the pack check passes. `business` passes. `family`, `friends` and `classmates` are red at the approval step: Step 2 item 2, story `03038fdc`.
- **Run B** (bashy `7ee6fdbb` and later): the circle-chat-e2e native gate ran on the gate host's Linux lane at bashy `39610ef8`. 42 of 43 cases pass, every existing case among them. `late_joiner_three_accounts_one_room` is red: Step 2 item 1, filed as its own story with the evidence.

T3 stays open until the Step 2 stories turn these rows green. That is the plan's rule: a red row is a generic gap, fixed where it lives, never per style.

Lane note: one remote command on the gate host's Linux lane is cut at about 10 minutes, and the relay can drop a quiet command's output. A cold build plus the gate exceeded that cap; with a warm build cache, the gate finished in about 5 minutes.

## Accepted, 2026-12-07 (manager-verified)

- **Style rows:** business, family, friends and classmates all complete with the real verbs (agent-bench `0a4801b`) after Step 2 item 2 (`03038fdc`).
- **circle-chat-e2e:** native on the gate host's Linux lane, **43/43** by name with `late_joiner_three_accounts_one_room` green (evidence-1796708317.json), after Step 2 item 1 (`1047ba9f`).
- **group-shaping-e2e:** in the locked bashy-base rc.40 image, on bashy `831c3273`, yoke `4cdf61a0` and outpost `5b9a6fa`: **PASS scoped group shaping** (run-1796709459.log), so the existing cases stay green after the approve-scope change.
